"""Deterministic format scorer for set C (documents with formatting). PROTOCOL sections 3, 5, 11.

For one (source, output) pair it reports counts and booleans for: HTML and Markdown tag preservation
(same tags, same order, attributes untouched), placeholders, URLs, code spans, numbers, and
protected entities. No model, no NER, no randomness.

Definitions (the protocol names the checks but not their exact reading; these readings are the ones the
code implements, and the study owner must confirm them):

* Tags. HTML tags are parsed with a regular expression (names lower-cased, void elements such as
  ``br`` counted as self-closing). Markdown tokens are headings (by level), bullet and ordered list
  markers, block quotes, horizontal rules, strong, emphasis, strike, link and image brackets.
  ``tags_multiset_ok`` is multiset equality of (kind, name): a missing or an added tag fails.
  ``tags_well_formed`` is a nesting check on the output's HTML tags (void elements ignored, end tags of
  optional-close elements such as ``p`` and ``li`` may be left out); a source whose own tags are not
  well formed is refused with ``ValueError``. ``tags_order_ok`` is equality of the whole token
  sequence; it is reported and does not gate (a translation may reorder inline tags).
  ``attributes`` compares each HTML tag's attributes as a set of (name, value) pairs: attribute
  order, whitespace and quote style are ignored; any changed, added or removed name or value counts,
  but ONLY for the compared attributes ``class``, ``colspan``, ``rowspan`` and any ``href`` whose
  value does not start with ``#`` (``COMPARED_ATTRIBUTES``, ``_is_compared``). Every other attribute
  (``id``, fragment links, ``width``, ``valign``, ``src``, and the translatable ``alt``, ``title``,
  ``aria-label``, ``placeholder``) is ignored, because the official translations of the same act
  change them (decision of 2026-11-23, PROTOCOL section 5: the ids and anchors of EUR-Lex files name the
  language, and column widths differ between languages).
  A tag that is missing altogether is counted under ``tags`` and not again under ``attributes``.
* Placeholders: ``{name}``, ``{{name}}``, ``{0}``, ``${VAR}``, ``$VAR``, ``%s``, ``%d``, ``%1$s``,
  ``%(name)s`` and the printf flags and widths. Exact multiset: a missing, changed or invented one fails.
* URLs: ``http://`` and ``https://`` up to whitespace, with trailing ``.,;:!?)]}`` removed. Exact multiset.
* Code spans: backtick spans, fenced blocks, and the inner text of HTML ``code`` and ``pre``. Exact multiset.
* Numbers: digit runs joined by ``.``, ``,`` and ``'``. Without a convention table the tokens must match
  exactly and a space does not join digits. ``canonicalize_numbers=True`` declares that the caller
  wants the canonical comparison and makes ``score_item`` refuse (``ValueError``) when no table is
  passed, so a forgotten table cannot turn into a silent exact match. The claim-level entry point is
  ``score_item_protocol``: it takes the language pair of the item and always uses the table of
  ``number_conventions`` for that pair; it has no parameter for the table. With a table, each number is
  parsed under the source convention (source side) or the target convention (output side) to a
  canonical value first; the decimal mark is strict per language. A plain space, U+00A0 and U+202F are
  accepted as a group separator for EVERY language, on the source side and on the output side, in
  addition to the language's own group character (decision of 2026-11-23, because the Official
  Journal writes ``EUR 1 000 000`` in English). A space counts as a group separator only in the
  pattern of one to three digits followed by one or more groups of exactly three digits: ``12 345`` is
  the number 12345, ``1 2345`` is the two numbers 1 and 2345, ``2020 100`` is two numbers.
  Known ambiguity: ``12 345`` written as two separate numbers (a count followed by a number, "in room
  12 345 people came") is read as one number, on both sides alike. A token that is not well formed
  under its convention (for example ``1.2.3``) is compared as written. Every source number must appear
  in the output, counted per occurrence; extra output numbers are counted in ``n_extra`` and do not
  fail the check. Text inside code spans, tags, URLs, placeholders, HTML entities and ordered-list
  markers is not scanned for numbers.
* Four rules found by validating the gate on human reference translations (PROTOCOL section 5, 2026-11-24).
  Each is narrow; a changed digit still fails.
  (1) Tags: an output ``<span class="oj-super">`` whose text is one to three letters (the ordinal mark of
  ``n.o``, ``nr.``) is allowed beyond the source's own such spans; the surplus ones are unwrapped
  before the tag, attribute and order checks (``_drop_extra_super_spans``). Four letters, a digit, another
  class or any other tag still counts as an extra tag.
  (2) Numbers: a numeric date (``12.11.2008``, ``2008-11-12``, ``2008. 11. 12.``, spaces optional) is read as
  its integer components (zero padding ignored) and the components are compared as a multiset. A swapped
  day and month passes: only the components count. ``1.2.3`` and ``2024-2028`` are not dates.
  (3) Numbers, with a convention table: one dot or comma followed by exactly three digits, no leading zero
  before the mark (``2.346``), matches either reading (``2.346``, ``2,346``, ``2 346`` or ``2346``).
  (4) Numbers: the digits of an article reference ``N(M)`` (digits, an opening parenthesis, digits, a closing
  parenthesis, no space) are not checked, on either side; ``6 (1)`` is two numbers.
* Protected entities: each string supplied with the item must occur in the output at least as often as
  in the source, case-sensitive, no Unicode normalisation. A string that is empty or absent from the
  source is a defect of the item and raises ``ValueError`` naming the item.
* Copy-the-source: ``copied_source`` is equality of source and output after stripping outer whitespace.

``gate`` is the C5a gate of PROTOCOL section 5 ("Set C scoring definitions"): tag multiset preserved,
tags well formed, attributes unchanged (the compared ones only, see above), placeholders, URLs, code
spans, numbers and listed protected entities preserved. Order does not gate. ``all_preserved`` is the
gate plus order, as a stricter view.

``strip_non_prose`` returns the text with code spans, tags, entities, URLs, Markdown markers,
placeholders and numbers removed; it is the input of the language-ID check.

A check whose source side has nothing to check (``n_source == 0``) passes trivially. ``aggregate``
reports each rate over the items where the check applies, with that count beside it.

Known limits: a bare ``a<b and c>d`` in prose parses as a tag; relative Markdown link targets are not
compared (absolute URLs are); ``www.`` addresses and e-mail addresses are not URLs here.
"""

from __future__ import annotations

import re
from collections import Counter
from collections.abc import Callable, Iterable, Sequence
from dataclasses import dataclass

# ------------------------------------------------------------------ public types


@dataclass(frozen=True)
class NumberConvention:
    """How one language writes numbers: decimal mark, group separator, digit characters (0 to 9)."""

    decimal: str
    group: str
    digits: str = "0123456789"


@dataclass(frozen=True)
class NumberConventions:
    """Convention of the source text and of the target text for one item."""

    source: NumberConvention
    target: NumberConvention


@dataclass(frozen=True)
class MultisetCheck:
    """Source items missing from the output (per occurrence) and output items not in the source."""

    n_source: int
    n_missing: int
    n_extra: int
    exact: bool = True  # True: extra items in the output also fail the check (tags, placeholders, URLs, code)

    @property
    def preserved(self) -> bool:
        return self.n_missing == 0 and (self.n_extra == 0 or not self.exact)


@dataclass(frozen=True)
class FormatResult:
    item_id: str
    tags: MultisetCheck
    tags_multiset_ok: bool  # same tags, none missing, none added
    tags_well_formed: bool  # the output's HTML tags nest properly
    tags_order_ok: bool  # same token sequence; reported, does not gate
    attributes: MultisetCheck
    placeholders: MultisetCheck
    urls: MultisetCheck
    code_spans: MultisetCheck
    numbers: MultisetCheck
    protected: MultisetCheck
    copied_source: bool
    gate: bool  # the C5a gate of PROTOCOL section 5; see the module docstring (order does not gate)

    @property
    def all_preserved(self) -> bool:
        """The gate plus tag order. Stricter than the gate; not the gate."""
        return (
            self.tags.preserved
            and self.tags_well_formed
            and self.tags_order_ok
            and self.attributes.preserved
            and self.placeholders.preserved
            and self.urls.preserved
            and self.code_spans.preserved
            and self.numbers.preserved
            and self.protected.preserved
        )


@dataclass(frozen=True)
class CheckRate:
    n_applicable: int
    n_passed: int

    @property
    def rate(self) -> float | None:
        return self.n_passed / self.n_applicable if self.n_applicable else None


@dataclass(frozen=True)
class FormatAggregate:
    set_name: str
    n_items: int
    tags: CheckRate
    tags_well_formed: CheckRate
    tag_order: CheckRate
    attributes: CheckRate
    placeholders: CheckRate
    urls: CheckRate
    code_spans: CheckRate
    numbers: CheckRate
    protected: CheckRate
    all_preserved_rate: float
    gate_rate: float
    copied_rate: float


# ------------------------------------------------------------------ masking helpers


def _mask(text: str, spans: Iterable[tuple[int, int]]) -> str:
    """Replace each span by spaces, keeping newlines and the length, so offsets stay valid."""
    chars = list(text)
    for start, end in spans:
        for i in range(start, end):
            if chars[i] != "\n":
                chars[i] = " "
    return "".join(chars)


# ------------------------------------------------------------------ code spans

_FENCE = re.compile(r"^[ \t]*(`{3,}|~{3,})[^\n]*\n.*?^[ \t]*\1[ \t]*$", re.MULTILINE | re.DOTALL)
_INLINE_CODE = re.compile(r"(?<!`)(`+)(?!`)(.+?)(?<!`)\1(?!`)", re.DOTALL)
_HTML_CODE = re.compile(r"<(code|pre)\b[^>]*>(.*?)</\1\s*>", re.IGNORECASE | re.DOTALL)


def _find_code(text: str) -> tuple[list[str], list[tuple[int, int]]]:
    """Code span contents and the character ranges to hide from the other scanners."""
    contents: list[str] = []
    spans: list[tuple[int, int]] = []
    for m in _FENCE.finditer(text):
        contents.append(m.group(0))
        spans.append((m.start(), m.end()))
    rest = _mask(text, spans)
    for m in _INLINE_CODE.finditer(rest):
        contents.append(m.group(2))
        spans.append((m.start(), m.end()))
    rest = _mask(text, spans)
    for m in _HTML_CODE.finditer(rest):
        contents.append(m.group(2))
        spans.append((m.start(2), m.end(2)))
    return contents, spans


# ------------------------------------------------------------------ HTML tags

_VOID = frozenset(
    {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "wbr"}
)
#: The only attributes the gate compares (besides ``href`` values that do not start with ``#``).
COMPARED_ATTRIBUTES = frozenset({"class", "colspan", "rowspan"})
_OPTIONAL_CLOSE = frozenset(
    {"p", "li", "dt", "dd", "tr", "td", "th", "thead", "tbody", "tfoot", "option", "optgroup", "colgroup"}
)
_TAG = re.compile(r"<(/?)([A-Za-z][A-Za-z0-9:-]*)((?:[^>\"']|\"[^\"]*\"|'[^']*')*)>")
_ATTR = re.compile(r"""([^\s=/>"']+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'>]+)))?""")


@dataclass(frozen=True)
class _Token:
    kind: str  # open, close, self, md
    name: str
    attrs: tuple[tuple[str, str | None], ...] = ()
    start: int = 0
    end: int = 0

    @property
    def key(self) -> tuple[str, str]:
        return (self.kind, self.name)


def _is_compared(name: str, value: str | None) -> bool:
    """True for the attributes the gate compares: ``class``, ``colspan``, ``rowspan`` and an ``href`` that
    is not a fragment link (its value does not start with ``#``)."""
    return name in COMPARED_ATTRIBUTES or (name == "href" and not (value or "").startswith("#"))


def _html_tokens(text: str) -> list[_Token]:
    out: list[_Token] = []
    for m in _TAG.finditer(text):
        name = m.group(2).lower()
        body = m.group(3)
        if m.group(1):
            kind = "close"
        elif name in _VOID or body.rstrip().endswith("/"):
            kind = "self"
        else:
            kind = "open"
        attrs: list[tuple[str, str | None]] = []
        for a in _ATTR.finditer(body.rstrip().removesuffix("/")):
            value = next((g for g in a.groups()[1:] if g is not None), None)
            if _is_compared(a.group(1).lower(), value):
                attrs.append((a.group(1).lower(), value))
        out.append(
            _Token(kind, name, tuple(sorted(attrs, key=lambda p: (p[0], p[1] or ""))), m.start(), m.end())
        )
    return out


def _well_formed(tokens: Sequence[_Token]) -> bool:
    """HTML tags nest properly. Void elements are ignored; end tags of optional-close elements
    (``p``, ``li``, ``td`` and so on) may be left out. Markdown tokens are not looked at."""
    stack: list[str] = []
    for t in tokens:
        if t.kind == "open":
            stack.append(t.name)
        elif t.kind == "close":
            if t.name not in stack:
                return False
            while stack[-1] != t.name:
                if stack.pop() not in _OPTIONAL_CLOSE:
                    return False
            stack.pop()
    return all(name in _OPTIONAL_CLOSE for name in stack)


# ------------------------------------------------------------------ URLs, entities, placeholders

_URL = re.compile(r"https?://[^\s<>\"'`]+", re.IGNORECASE)
_URL_TRAIL = ".,;:!?)]}"
_ENTITY = re.compile(r"&(?:#\d+|#[xX][0-9A-Fa-f]+|[A-Za-z][A-Za-z0-9]*);")
_PLACEHOLDER = re.compile(
    r"\{\{\s*[\w.\-]*\s*\}\}"
    r"|\$\{[A-Za-z_]\w*\}"
    r"|\{[\w.\-]*\}"
    r"|(?<![\w%])%\([A-Za-z_]\w*\)[#0\-+]*\d*(?:\.\d+)?[sdifrxXeEgGc]"
    r"|(?<![\w%])%(?:\d+\$)?[#0\-+]*\d*(?:\.\d+)?[sdifrxXeEgGc]"
    r"|\$[A-Za-z_]\w*"
)


def _find_urls(text: str) -> list[tuple[str, int, int]]:
    found: list[tuple[str, int, int]] = []
    for m in _URL.finditer(text):
        url = m.group(0).rstrip(_URL_TRAIL)
        found.append((url, m.start(), m.start() + len(url)))
    return found


# ------------------------------------------------------------------ Markdown tokens

_HR = re.compile(r"^[ \t]{0,3}([-*_])(?:[ \t]*\1){2,}[ \t]*$")
_HEADING = re.compile(r"^[ \t]{0,3}(#{1,6})[ \t]")
_QUOTE = re.compile(r"^[ \t]{0,3}(?:>[ \t]?)+")
_BULLET = re.compile(r"^[ \t]*[-*+][ \t]+")
_ORDERED = re.compile(r"^[ \t]*\d+[.)][ \t]+")
_INLINE = re.compile(r"!\[|\[(?=[^\]\n]*\]\()|\]\(|\*\*|__|~~|\*|_")


def _md_tokens(text: str) -> tuple[list[_Token], list[tuple[int, int]]]:
    """Markdown tokens and the ranges of ordered-list markers (their digits are not numbers)."""
    tokens: list[_Token] = []
    ol_spans: list[tuple[int, int]] = []
    pos = 0
    for line in text.split("\n"):
        base = pos
        pos += len(line) + 1
        if _HR.match(line):
            tokens.append(_Token("md", "hr", start=base, end=base + len(line)))
            continue
        offset = 0
        if (q := _QUOTE.match(line)) is not None:
            for i, ch in enumerate(q.group(0)):
                if ch == ">":
                    tokens.append(_Token("md", "quote", start=base + i, end=base + i + 1))
            offset = q.end()
        rest = line[offset:]
        if (h := _HEADING.match(rest)) is not None:
            tokens.append(
                _Token("md", f"h{len(h.group(1))}", start=base + offset, end=base + offset + h.end())
            )
            offset += h.end()
        elif (b := _BULLET.match(rest)) is not None:
            tokens.append(_Token("md", "bullet", start=base + offset, end=base + offset + b.end()))
            offset += b.end()
        elif (o := _ORDERED.match(rest)) is not None:
            tokens.append(_Token("md", "ol", start=base + offset, end=base + offset + o.end()))
            ol_spans.append((base + offset, base + offset + o.end()))
            offset += o.end()
        for m in _INLINE.finditer(line, offset):
            tok = m.group(0)
            prev = line[m.start() - 1] if m.start() > 0 else " "
            nxt = line[m.end()] if m.end() < len(line) else " "
            if tok in ("**", "__", "~~", "*", "_"):
                if prev.isspace() and nxt.isspace():
                    continue
                if tok[0] == "_" and prev.isalnum() and nxt.isalnum():
                    continue
            name = {
                "![": "image",
                "[": "link",
                "](": "link-sep",
                "**": "strong",
                "__": "strong",
                "~~": "strike",
                "*": "em",
                "_": "em",
            }[tok]
            tokens.append(_Token("md", name, start=base + m.start(), end=base + m.end()))
    return tokens, ol_spans


# ------------------------------------------------------------------ analysis of one text


@dataclass(frozen=True)
class _Analysis:
    tokens: tuple[_Token, ...]
    urls: Counter[str]
    code: Counter[str]
    placeholders: Counter[str]
    number_tokens: tuple[str, ...]


def _number_pattern(space_group: bool) -> re.Pattern[str]:
    generic = r"\d+(?:[.,'\u2019]\d+)*"
    if not space_group:
        return re.compile(rf"(?<!\d){generic}")
    spaced = r"\d{1,3}(?:[ \u00a0\u202f]\d{3})+(?:[.,]\d+)?(?!\d)"
    return re.compile(rf"(?<!\d)(?:{spaced}|{generic})")


_SPACES = " \u00a0\u202f"

# Rule 4 (PROTOCOL section 5): the numbers of an article reference ``6(1)`` are not checked.
_ARTICLE_REFERENCE = re.compile(r"(?<![\d.,])\d+\(\d+\)")
# Rule 2: numeric dates ``12.11.2008``, ``2008-11-12`` and ``2008. 11. 12.`` (spaces optional) are compared
# as the multiset of their integer components. A swapped day and month passes: only the components count.
_NUMERIC_DATE = re.compile(
    r"(?<![\d.\-])(?:(\d{1,2})\.(\d{1,2})\.(\d{4})(?!\d|\.\d)"
    r"|(\d{4})-(\d{1,2})-(\d{1,2})(?![\d\-])"
    r"|(\d{4})\.[ \u00a0\u202f]*(\d{1,2})\.[ \u00a0\u202f]*(\d{1,2})(?!\d)\.?)"
)
# Rule 3: one separator and exactly three digits, no leading zero: ``2.346`` is a decimal or a grouped
# integer.
_AMBIGUOUS_NUMBER = re.compile(r"([1-9]\d{0,2})[.,](\d{3})")
# Rule 1: an extra output span ``oj-super`` of one to three letters (the ordinal mark of n.o) is not an
# extra tag. Only the class attribute, exactly ``oj-super``; the tag name is case-insensitive.
_SUPER_LETTERS = re.compile(r"<(?i:span)\s+class\s*=\s*[\"']oj-super[\"']\s*>([^\W\d_]{1,3})</(?i:span)\s*>")


def _date_components(m: re.Match[str]) -> tuple[str, ...]:
    """The integer components of a numeric date match, without zero padding."""
    return tuple(str(int(g)) for g in m.groups() if g is not None)


def _drop_extra_super_spans(source: str, output: str) -> str:
    """Rule 1: remove the wrappers of the output's surplus ``oj-super`` letter spans (those beyond the
    source's own), keeping their text, so that they count neither as extra tags nor in the tag order."""
    surplus = len(_SUPER_LETTERS.findall(output)) - len(_SUPER_LETTERS.findall(source))
    if surplus <= 0:
        return output
    left = surplus

    def unwrap(m: re.Match[str]) -> str:
        nonlocal left
        if left == 0:
            return m.group(0)
        left -= 1
        return m.group(1)

    return _SUPER_LETTERS.sub(unwrap, output)


@dataclass(frozen=True)
class _Layers:
    """The text seen through successive masks: m3 has no code, tags, entities or URLs."""

    code: list[str]
    html: list[_Token]
    md: list[_Token]
    ol_spans: list[tuple[int, int]]
    urls: list[tuple[str, int, int]]
    placeholders: list[tuple[str, int, int]]
    m3: str


def _layers(text: str) -> _Layers:
    code, code_spans = _find_code(text)
    m1 = _mask(text, code_spans)
    html = _html_tokens(m1)
    m2 = _mask(m1, [(t.start, t.end) for t in html] + [(m.start(), m.end()) for m in _ENTITY.finditer(m1)])
    urls = _find_urls(m1)  # includes URLs inside tag attributes
    m3 = _mask(m2, [(s, e) for _, s, e in _find_urls(m2)])
    md, ol_spans = _md_tokens(m3)
    placeholders = [(m.group(0), m.start(), m.end()) for m in _PLACEHOLDER.finditer(m3)]
    return _Layers(code, html, md, ol_spans, urls, placeholders, m3)


def _analyse(text: str, space_group: bool) -> _Analysis:
    lay = _layers(text)
    tokens = sorted(lay.html + lay.md, key=lambda t: (t.start, t.end))
    m4 = _mask(lay.m3, [(s, e) for _, s, e in lay.placeholders] + lay.ol_spans)
    m4 = _mask(m4, [m.span() for m in _ARTICLE_REFERENCE.finditer(m4)])  # rule 4
    dates = [_date_components(m) for m in _NUMERIC_DATE.finditer(m4)]  # rule 2
    m4 = _mask(m4, [m.span() for m in _NUMERIC_DATE.finditer(m4)])
    numbers = tuple(c for parts in dates for c in parts) + tuple(
        m.group(0) for m in _number_pattern(space_group).finditer(m4)
    )
    return _Analysis(
        tokens=tuple(tokens),
        urls=Counter(u for u, _, _ in lay.urls),
        code=Counter(lay.code),
        placeholders=Counter(p for p, _, _ in lay.placeholders),
        number_tokens=numbers,
    )


def strip_non_prose(text: str) -> str:
    """Prose only: code spans, HTML tags and entities, URLs, Markdown markers (and link targets),
    placeholders and numbers are removed; whitespace runs collapse to one space. Same tokenizers as
    the scorer, so what the scorer checks is exactly what is removed here."""
    lay = _layers(text)
    spans: list[tuple[int, int]] = []
    for t in lay.md:
        end = t.end
        if t.name == "link-sep":  # drop a relative link target up to its closing parenthesis
            eol = lay.m3.find("\n", t.end)
            close = lay.m3.find(")", t.end, len(lay.m3) if eol == -1 else eol)
            end = close + 1 if close != -1 else end
        spans.append((t.start, end))
    spans += [(s, e) for _, s, e in lay.placeholders]
    m4 = _mask(lay.m3, spans)
    m5 = _mask(m4, [(m.start(), m.end()) for m in _number_pattern(False).finditer(m4)])
    return " ".join(m5.split())


# ------------------------------------------------------------------ numbers


def _canonical(token: str, conv: NumberConvention | None) -> str:
    """Canonical value of a number token under a convention, or the token itself if it is not well formed.

    Well formed: plain digits, or digits grouped by threes with the group separator or a space (a space
    groups for every language), optionally followed by the decimal mark and digits. Anything else
    (``1.2.3``, a separator of another convention) is compared as written.
    """
    if conv is None:
        return token
    s = token.translate({ord(d): ord("0123456789"[i]) for i, d in enumerate(conv.digits)})
    amb = _AMBIGUOUS_NUMBER.fullmatch(s)
    if amb is not None:  # rule 3: 2.346 is 2.346 or 2346, whichever the language writes
        return amb.group(1) + amb.group(2)
    groups = {conv.group, *_SPACES}  # the language's own group character, and a space in every language
    if conv.group == "'":
        groups.add("\u2019")
    g = "[" + re.escape("".join(sorted(groups))) + "]"
    m = re.fullmatch(rf"(\d{{1,3}}(?:{g}\d{{3}})+|\d+)(?:{re.escape(conv.decimal)}(\d+))?", s)
    if m is None:
        return "raw:" + token  # never equal to a well-formed value
    whole = re.sub(g, "", m.group(1))
    return whole if m.group(2) is None else f"{whole}.{m.group(2)}"


def _multiset[K](src: Counter[K], out: Counter[K], *, exact: bool = True) -> MultisetCheck:
    return MultisetCheck(
        n_source=sum(src.values()),
        n_missing=sum((src - out).values()),
        n_extra=sum((out - src).values()),
        exact=exact,
    )


# ------------------------------------------------------------------ scoring


def copied_source(source: str, output: str) -> bool:
    """True when the output equals the source after stripping outer whitespace."""
    return source.strip() == output.strip()


def copy_rate(pairs: Sequence[tuple[str, str]]) -> float:
    """Share of (source, output) items whose output is a copy of the source."""
    if not pairs:
        raise ValueError("copy_rate: empty list of pairs")
    return sum(copied_source(s, o) for s, o in pairs) / len(pairs)


def _attribute_mismatches(src: Sequence[_Token], out: Sequence[_Token]) -> tuple[int, int]:
    """(n source tags, n source tags whose attributes were altered). Dropped tags are not counted."""
    by_key_src: dict[tuple[str, str], list[tuple[tuple[str, str | None], ...]]] = {}
    by_key_out: dict[tuple[str, str], list[tuple[tuple[str, str | None], ...]]] = {}
    for t in src:
        by_key_src.setdefault(t.key, []).append(t.attrs)
    for t in out:
        by_key_out.setdefault(t.key, []).append(t.attrs)
    altered = 0
    for key, attrs in by_key_src.items():
        got = by_key_out.get(key, [])
        missing = sum((Counter(attrs) - Counter(got)).values())
        dropped = max(0, len(attrs) - len(got))
        altered += max(0, missing - dropped)
    return len(src), altered


def score_item(
    item_id: str,
    source: str,
    output: str,
    *,
    protect: Sequence[str] = (),
    number_conventions: NumberConventions | None = None,
    canonicalize_numbers: bool = False,
) -> FormatResult:
    """Score one output against its source.

    Raises ValueError for a defective protect list, and when ``canonicalize_numbers`` is True without a
    ``number_conventions`` table.
    """
    if canonicalize_numbers and number_conventions is None:
        raise ValueError(
            f"item {item_id}: number canonicalization requested but no number convention table was passed"
        )
    for entity in protect:
        if not entity:
            raise ValueError(f"item {item_id}: empty protected string")
        if entity not in source:
            raise ValueError(f"item {item_id}: protected string {entity!r} does not occur in the source")
    space_group = number_conventions is not None  # a space groups digits for every language
    a = _analyse(source, space_group)
    b = _analyse(_drop_extra_super_spans(source, output), space_group)
    if not _well_formed([t for t in a.tokens if t.kind != "md"]):
        raise ValueError(f"item {item_id}: source HTML tags are not well formed")

    src_html = [t for t in a.tokens if t.kind != "md"]
    out_html = [t for t in b.tokens if t.kind != "md"]
    tags = _multiset(Counter(t.key for t in a.tokens), Counter(t.key for t in b.tokens))
    order = [t.key for t in a.tokens] == [t.key for t in b.tokens]
    well_formed = _well_formed(out_html)
    n_attr, n_altered = _attribute_mismatches(src_html, out_html)
    attributes = MultisetCheck(n_source=n_attr, n_missing=n_altered, n_extra=n_altered)

    src_conv = number_conventions.source if number_conventions else None
    out_conv = number_conventions.target if number_conventions else None
    numbers = _multiset(
        Counter(_canonical(t, src_conv) for t in a.number_tokens),
        Counter(_canonical(t, out_conv) for t in b.number_tokens),
        exact=False,
    )

    protected = MultisetCheck(
        n_source=sum(source.count(e) for e in protect),
        n_missing=sum(max(0, source.count(e) - output.count(e)) for e in protect),
        n_extra=0,
        exact=False,
    )
    placeholders = _multiset(a.placeholders, b.placeholders)
    urls = _multiset(a.urls, b.urls)
    code_spans = _multiset(a.code, b.code)
    gate = (
        tags.preserved
        and well_formed
        and placeholders.preserved
        and urls.preserved
        and code_spans.preserved
        and numbers.preserved
        and protected.preserved
        and attributes.preserved
    )
    return FormatResult(
        item_id=item_id,
        tags=tags,
        tags_multiset_ok=tags.preserved,
        tags_well_formed=well_formed,
        tags_order_ok=order,
        attributes=attributes,
        placeholders=placeholders,
        urls=urls,
        code_spans=code_spans,
        numbers=numbers,
        protected=protected,
        copied_source=copied_source(source, output),
        gate=gate,
    )


def score_item_protocol(
    item_id: str,
    source: str,
    output: str,
    *,
    source_language: str,
    target_language: str,
    protect: Sequence[str] = (),
) -> FormatResult:
    """The claim-level scorer: ``score_item`` with numbers canonicalized through the language table.

    The convention table is the one of ``number_conventions`` for the item's (source, target) pair; there
    is no parameter to pass another one. Raises ValueError, naming the item, for a language not in the table.
    """
    # Imported here: number_conventions imports the convention types from this module.
    from olala_translate.eval.number_conventions import conventions_for_pair

    try:
        conventions = conventions_for_pair(source_language, target_language)
    except ValueError as exc:
        raise ValueError(f"item {item_id}: {exc}") from exc
    return score_item(
        item_id,
        source,
        output,
        protect=protect,
        number_conventions=conventions,
        canonicalize_numbers=True,
    )


# ------------------------------------------------------------------ aggregate


def _rate(applicable: list[bool], passed: list[bool]) -> CheckRate:
    return CheckRate(
        n_applicable=sum(applicable),
        n_passed=sum(p for a, p in zip(applicable, passed, strict=True) if a),
    )


def aggregate(set_name: str, results: Sequence[FormatResult]) -> FormatAggregate:
    """Rates per check over the items where the check applies, plus overall and copy rates."""
    if not results:
        raise ValueError(f"aggregate({set_name}): empty list of results")

    def rate(select: Callable[[FormatResult], MultisetCheck]) -> CheckRate:
        return _rate([select(r).n_source > 0 for r in results], [select(r).preserved for r in results])

    return FormatAggregate(
        set_name=set_name,
        n_items=len(results),
        tags=rate(lambda r: r.tags),
        tags_well_formed=_rate([r.tags.n_source > 0 for r in results], [r.tags_well_formed for r in results]),
        tag_order=_rate([r.tags.n_source > 0 for r in results], [r.tags_order_ok for r in results]),
        attributes=rate(lambda r: r.attributes),
        placeholders=rate(lambda r: r.placeholders),
        urls=rate(lambda r: r.urls),
        code_spans=rate(lambda r: r.code_spans),
        numbers=rate(lambda r: r.numbers),
        protected=rate(lambda r: r.protected),
        all_preserved_rate=sum(r.all_preserved for r in results) / len(results),
        gate_rate=sum(r.gate for r in results) / len(results),
        copied_rate=sum(r.copied_source for r in results) / len(results),
    )
