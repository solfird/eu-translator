"""Number-convention table of the 24 EU languages (PROTOCOL section 5, "Set C scoring definitions").

For each language: the decimal mark and the group (thousands) separator of its usual written form
for a plain number such as 1,234,567.25 in English. The format scorer parses every source number under
the source language's convention and every output number under the target language's convention, then
compares the values (``format_checks``). The table must be committed before set C construction.

Where a language groups with a space, the entry records which space its typography prefers: the no-break
space (U+00A0) for most, the narrow no-break space (U+202F) for French. The scorer accepts a plain space,
U+00A0 and U+202F as a group separator for EVERY language on both sides, in addition to the language's own
group character (decision of 2026-11-23; ``format_checks`` documents the pattern and its known ambiguity), so
the choice of space never decides a verdict. The decimal mark stays strict per language. A number of four
digits may be written without a group separator in every language; the scorer accepts that form too.

Sources: written from general knowledge of each language's usual written conventions, then
compared once, language by language, with the CLDR locale data that ships with Node's ICU
(``Intl.NumberFormat``; locale ``pt-PT`` for ``pt``). The comparison matched all 24 entries; it
shows what CLDR holds, not what a native writer of legal text uses.

Choices that the protocol does not fix:

* One convention per language: the variety used in the EU institutions' own texts. Regional varieties
  (de-CH, fr-CH, pt-BR, es-MX, en-IN and so on) are not covered. Portuguese is European Portuguese.
* A table entry has one own group separator, besides the space accepted everywhere. A writer who uses
  another habitual form (for example a dot in Polish, which groups with a space) is scored as a mismatch.

NEEDS NATIVE REVIEW. The entries below were not confirmed by a native writer and the author of
this table is not certain of them. Each has a real second habit in written use (a space is accepted
anyway, see above):

* ``es``: Spanish. CLDR gives the dot for groups; the RAE recommends a (thin) space (accepted); the
  dot is often not used for four-digit numbers.
* ``ga``: Irish. CLDR gives English-style separators; usage in Irish-language official text not checked.
* ``hr``: Croatian. CLDR gives the dot; a space is also common (accepted).
* ``mt``: Maltese. CLDR gives English-style separators; usage in Maltese official text not checked.
* ``pt``: Portuguese. European Portuguese (space) is taken; Brazilian Portuguese uses a dot.
* ``ro``: Romanian. CLDR gives the dot; a space is also common (accepted).
* ``sl``: Slovene. CLDR gives the dot; a space is also common (accepted).

Decided 2026-11-23: the Official Journal of the EU, the source of sets B and C, writes grouped numbers with
a space in the English text (``EUR 1 000 000``); the space rule above covers it, so a correct translation to
``1.000.000`` or ``1 000 000`` passes.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from types import MappingProxyType

from olala_translate.eval.format_checks import NumberConvention, NumberConventions

NBSP = chr(0x00A0)  # no-break space
NNBSP = chr(0x202F)  # narrow no-break space


@dataclass(frozen=True)
class LanguageNumberConvention:
    """One row of the table: decimal mark, group separator, and whether a native review is still open."""

    decimal: str
    group: str
    needs_native_review: bool = False


def _row(decimal: str, group: str, *, review: bool = False) -> LanguageNumberConvention:
    return LanguageNumberConvention(decimal=decimal, group=group, needs_native_review=review)


NUMBER_CONVENTION_TABLE: Mapping[str, LanguageNumberConvention] = MappingProxyType(
    {
        "bg": _row(",", NBSP),
        "cs": _row(",", NBSP),
        "da": _row(",", "."),
        "de": _row(",", "."),
        "el": _row(",", "."),
        "en": _row(".", ","),
        "es": _row(",", ".", review=True),
        "et": _row(",", NBSP),
        "fi": _row(",", NBSP),
        "fr": _row(",", NNBSP),
        "ga": _row(".", ",", review=True),
        "hr": _row(",", ".", review=True),
        "hu": _row(",", NBSP),
        "it": _row(",", "."),
        "lt": _row(",", NBSP),
        "lv": _row(",", NBSP),
        "mt": _row(".", ",", review=True),
        "nl": _row(",", "."),
        "pl": _row(",", NBSP),
        "pt": _row(",", NBSP, review=True),
        "ro": _row(",", ".", review=True),
        "sk": _row(",", NBSP),
        "sl": _row(",", ".", review=True),
        "sv": _row(",", NBSP),
    }
)

EU_LANGUAGES: tuple[str, ...] = tuple(sorted(NUMBER_CONVENTION_TABLE))
NEEDS_NATIVE_REVIEW: frozenset[str] = frozenset(
    code for code, row in NUMBER_CONVENTION_TABLE.items() if row.needs_native_review
)


def convention_for(language: str) -> NumberConvention:
    """The number convention of one language (lower-case two-letter code). Raises ValueError if unknown."""
    row = NUMBER_CONVENTION_TABLE.get(language)
    if row is None:
        raise ValueError(f"unknown language {language!r}: no number convention in the table of the 24")
    return NumberConvention(decimal=row.decimal, group=row.group)


def conventions_for_pair(source_language: str, target_language: str) -> NumberConventions:
    """The ``NumberConventions`` that ``format_checks.score_item`` expects for one direction.

    The source side is parsed under ``source_language`` and the output side under ``target_language``.
    """
    return NumberConventions(source=convention_for(source_language), target=convention_for(target_language))
