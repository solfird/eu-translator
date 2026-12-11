"""Known-answer tests for the set C format scorer. Hand-written short strings, no downloads."""

from __future__ import annotations

import inspect
from collections.abc import Sequence

import pytest

from olala_translate.eval.format_checks import (
    FormatResult,
    NumberConvention,
    NumberConventions,
    aggregate,
    copied_source,
    copy_rate,
    score_item,
    score_item_protocol,
    strip_non_prose,
)

RICH_SOURCE = (
    '<p>Visit <a href="https://example.com/docs?id=7" title="Docs">our docs</a> for {name}.</p>\n'
    "Use `pip install foo` and keep 3 items, 1,234.5 EUR. Contact Acme Corp."
)
RICH_OUTPUT = (
    '<p>Visitez <a href="https://example.com/docs?id=7" title="Docs">nos docs</a> pour {name}.</p>\n'
    "Utilisez `pip install foo` et gardez 3 articles, 1,234.5 EUR. Contactez Acme Corp."
)
PROTECT = ("Acme Corp",)


def score(
    source: str,
    output: str,
    *,
    protect: Sequence[str] = (),
    number_conventions: NumberConventions | None = None,
) -> FormatResult:
    return score_item("it1", source, output, protect=protect, number_conventions=number_conventions)


# ---------------------------------------------------------------- unchanged output passes


def test_unchanged_translation_passes_every_check() -> None:
    r = score(RICH_SOURCE, RICH_OUTPUT, protect=PROTECT)
    assert r.tags.preserved and r.tags_order_ok and r.attributes.preserved
    assert r.placeholders.preserved and r.urls.preserved and r.code_spans.preserved
    assert r.numbers.preserved and r.protected.preserved
    assert r.all_preserved
    assert not r.copied_source


def test_counts_are_reported() -> None:
    r = score(RICH_SOURCE, RICH_OUTPUT, protect=PROTECT)
    assert r.tags.n_source == 4  # <p>, <a>, </a>, </p>
    assert r.placeholders.n_source == 1
    assert r.urls.n_source == 1
    assert r.code_spans.n_source == 1
    assert r.numbers.n_source == 2  # 3 and 1,234.5 (the digit inside the tag attribute is not a number)
    assert r.protected.n_source == 1


# ---------------------------------------------------------------- tags


def test_dropped_html_tag_is_detected() -> None:
    r = score("<b>Hello</b> world", "Bonjour</b> monde")
    assert not r.tags.preserved
    assert r.tags.n_missing == 1
    assert not r.tags_order_ok
    assert not r.all_preserved


def test_added_html_tag_is_detected() -> None:
    r = score("Hello <b>world</b>", "Bonjour <b><i>monde</i></b>")
    assert not r.tags.preserved
    assert r.tags.n_extra == 2


def test_reordered_tags_keep_the_multiset_but_fail_the_order() -> None:
    r = score("<b>one</b> <i>two</i>", "<i>deux</i> <b>un</b>")
    assert r.tags.preserved
    assert not r.tags_order_ok
    assert not r.all_preserved


def test_nesting_change_fails_the_order() -> None:
    r = score("<b><i>x</i></b>", "<i><b>x</b></i>")
    assert r.tags.preserved
    assert not r.tags_order_ok


def test_altered_attribute_is_detected_and_tag_names_still_match() -> None:
    r = score(
        '<a href="https://e.com/x" class="nav">Home</a>',
        '<a href="https://e.com/x" class="menu">Accueil</a>',
    )
    assert r.tags.preserved and r.tags_order_ok
    assert not r.attributes.preserved
    assert r.attributes.n_missing == 1
    assert not r.all_preserved


def test_added_attribute_is_detected() -> None:
    r = score("<b>x</b>", '<b class="y">x</b>')
    assert not r.attributes.preserved


def test_dropped_tag_does_not_also_count_as_altered_attribute() -> None:
    r = score('<a class="u">a</a> <a class="v">b</a>', '<a class="u">a</a> b')
    assert not r.tags.preserved
    assert r.attributes.preserved


def test_attribute_order_whitespace_and_quote_style_are_not_alterations() -> None:
    r = score('<a href="u" class="t">x</a>', "<a  class='t'   href='u' >y</a>")
    assert r.tags.preserved and r.tags_order_ok and r.attributes.preserved


def test_tag_name_case_and_void_element_spelling_are_normalised() -> None:
    assert score("a<br>b", "a<BR/>b").tags.preserved
    assert score("a<br>b", "a<br />b").tags_order_ok


def test_greater_than_inside_quoted_attribute_does_not_end_the_tag() -> None:
    r = score('<span data-x="a>b">t</span>', '<span data-x="a>b">u</span>')
    assert r.tags.n_source == 2
    assert r.all_preserved


def test_no_tags_is_not_applicable() -> None:
    r = score("plain text", "texte simple")
    assert r.tags.n_source == 0 and r.tags.preserved and r.tags_order_ok


def test_dropped_markdown_emphasis_is_detected() -> None:
    r = score("This is **very** important", "Ceci est très important")
    assert not r.tags.preserved
    assert r.tags.n_missing == 2


def test_dropped_markdown_heading_and_list_markers_are_detected() -> None:
    src = "# Title\n\n- one\n- two\n1. first"
    assert score(src, "# Titre\n\n- un\n- deux\n1. premier").all_preserved
    assert not score(src, "Titre\n\n- un\n- deux\n1. premier").tags.preserved
    assert not score(src, "# Titre\n\n- un\ndeux\n1. premier").tags.preserved


def test_markdown_heading_level_change_is_detected() -> None:
    assert not score("## Title", "# Titre").tags.preserved


def test_markdown_link_syntax_dropped_is_detected() -> None:
    r = score("See [the docs](https://example.com/d).", "Voir la doc https://example.com/d.")
    assert not r.tags.preserved
    assert r.urls.preserved


def test_markdown_not_confused_by_snake_case_and_spaced_asterisk() -> None:
    r = score("call my_func_name and compute 2 * 3", "appelez my_func_name et calculez 2 * 3")
    assert r.tags.n_source == 0


def test_markdown_order_change_is_detected() -> None:
    r = score("**a** and *b*", "*b* et **a**")
    assert r.tags.preserved
    assert not r.tags_order_ok


# ---------------------------------------------------------------- translatable attributes


@pytest.mark.parametrize("attr", ["alt", "title", "aria-label", "placeholder"])
def test_translatable_attribute_may_change_without_failing_the_attribute_check(attr: str) -> None:
    r = score(f'<img src="a.png" {attr}="Welcome">', f'<img src="a.png" {attr}="Bienvenue">')
    assert r.attributes.preserved and r.attributes.n_source == 1


def test_translatable_attribute_name_is_matched_case_insensitively() -> None:
    assert score('<img src="a.png" ALT="Cat">', '<img src="a.png" alt="Chat">').attributes.preserved


def test_translatable_attribute_may_be_dropped_or_added() -> None:
    assert score('<img src="a.png" alt="Cat">', '<img src="a.png">').attributes.preserved
    assert score('<img src="a.png">', '<img src="a.png" alt="Chat">').attributes.preserved


@pytest.mark.parametrize("attr", ["href", "class", "colspan", "rowspan"])
def test_compared_attributes_still_count(attr: str) -> None:
    r = score(f'<a {attr}="one">x</a>', f'<a {attr}="two">x</a>')
    assert not r.attributes.preserved


@pytest.mark.parametrize(
    "attr", ["id", "src", "width", "valign", "style", "data-x", "alt-text", "titles", "name", "border"]
)
def test_every_other_attribute_is_ignored(attr: str) -> None:
    r = score(f'<a {attr}="one">x</a>', f'<a {attr}="two">x</a>')
    assert r.attributes.preserved and r.gate
    assert score(f'<a {attr}="one">x</a>', "<a>x</a>").attributes.preserved
    assert score("<a>x</a>", f'<a {attr}="two">x</a>').attributes.preserved


def test_a_compared_attribute_stays_checked_next_to_an_ignored_one_on_the_same_tag() -> None:
    r = score('<td class="a" width="4%">x</td>', '<td class="b" width="5%">x</td>')
    assert not r.attributes.preserved and r.attributes.n_missing == 1
    assert score('<td class="a" width="4%">x</td>', '<td class="a" width="5%">x</td>').attributes.preserved


def test_attribute_names_are_matched_case_insensitively() -> None:
    assert not score('<td CLASS="a">x</td>', '<td class="b">x</td>').attributes.preserved
    assert score('<a ID="a" HREF="#n1">x</a>', '<a id="b" href="#n2">x</a>').attributes.preserved
    assert not score(
        '<a HREF="https://e.com/a">x</a>', '<a href="https://e.com/b">x</a>'
    ).attributes.preserved


def test_attribute_without_a_value_is_handled() -> None:
    assert score("<a href>x</a>", "<a href>y</a>").attributes.preserved
    assert not score("<a href>x</a>", "<a>y</a>").attributes.preserved


def test_attribute_names_are_lower_cased_when_stored_and_when_tested() -> None:
    assert score('<td CLASS="a">x</td>', '<td class="a">x</td>').attributes.preserved
    assert not score('<td CLASS="a">x</td>', '<td CLASS="b">x</td>').attributes.preserved
    assert score('<td CLASS="a" ID="1">x</td>', '<td class="a" id="2">x</td>').attributes.preserved


# ---------------------------------------------------------------- the href rule: fragment links are ignored

FR_SOURCE = (
    '<p class="oj-normal">Having regard to Regulation (EU) No 910/2014 <a id="ntc1-L_2026EN.000101-E0001" '
    'href="#ntr1-L_2026EN.000101-E0001">(<span class="oj-super oj-note-tag">1</span>)</a>, and '
    '<a href="https://data.europa.eu/eli/reg/2014/910/oj">the text</a>.</p>'
)
FR_REFERENCE = (
    '<p class="oj-normal">vu le règlement (UE) no 910/2014 <a id="ntc1-L_2026FR.000101-E0001" '
    'href="#ntr1-L_2026FR.000101-E0001">(<span class="oj-super oj-note-tag">1</span>)</a>, et '
    '<a href="https://data.europa.eu/eli/reg/2014/910/oj">le texte</a>.</p>'
)
DE_TABLE_SOURCE = (
    '<table width="100%" class="oj-table"><col width="43%"/><col width="57%"/><tbody>'
    '<tr class="oj-table"><td valign="top" class="oj-table" colspan="2">'
    '<p class="oj-tbl-hdr">Reference</p></td></tr>'
    '<tr class="oj-table"><td valign="top" class="oj-table"><p class="oj-tbl-txt">Area</p></td>'
    '<td valign="top" class="oj-table"><p class="oj-tbl-txt">Date</p></td></tr></tbody></table>'
)
DE_TABLE_REFERENCE = (
    '<table width="100%" class="oj-table"><col width="30%"/><col width="70%"/><tbody>'
    '<tr class="oj-table"><td valign="middle" class="oj-table" colspan="2">'
    '<p class="oj-tbl-hdr">Referenz</p></td></tr>'
    '<tr class="oj-table"><td valign="middle" class="oj-table"><p class="oj-tbl-txt">Gebiet</p></td>'
    '<td valign="middle" class="oj-table"><p class="oj-tbl-txt">Datum</p></td></tr></tbody></table>'
)


def proto(source: str, output: str, target: str) -> FormatResult:
    return score_item_protocol("it1", source, output, source_language="en", target_language=target)


def test_human_french_translation_with_other_ids_and_anchors_passes_the_gate() -> None:
    r = proto(FR_SOURCE, FR_REFERENCE, "fr")
    assert r.attributes.preserved and r.gate


def test_human_german_translation_with_other_widths_and_alignment_passes_the_gate() -> None:
    r = proto(DE_TABLE_SOURCE, DE_TABLE_REFERENCE, "de")
    assert r.attributes.preserved and r.gate


def test_changed_class_or_colspan_in_the_human_samples_fails_the_gate() -> None:
    assert not proto(FR_SOURCE, FR_REFERENCE.replace('class="oj-normal"', 'class="oj-note"'), "fr").gate
    assert not proto(DE_TABLE_SOURCE, DE_TABLE_REFERENCE.replace('colspan="2"', 'colspan="3"'), "de").gate
    assert not proto(DE_TABLE_SOURCE, DE_TABLE_REFERENCE.replace('colspan="2"', 'rowspan="2"'), "de").gate


def test_changed_external_href_in_the_human_sample_fails_the_gate() -> None:
    bad = FR_REFERENCE.replace("reg/2014/910/oj", "reg/2014/911/oj")
    r = proto(FR_SOURCE, bad, "fr")
    assert not r.attributes.preserved and not r.gate


def test_fragment_href_may_change_but_not_become_external_or_the_reverse() -> None:
    assert score('<a href="#n1">x</a>', '<a href="#n2">x</a>').attributes.preserved
    assert score('<a href="#n1">x</a>', "<a>x</a>").attributes.preserved
    assert not score('<a href="#n1">x</a>', '<a href="https://e.com/a">x</a>').attributes.preserved
    assert not score('<a href="https://e.com/a">x</a>', '<a href="#n1">x</a>').attributes.preserved
    assert not score('<a href="mailto:a@e.com">x</a>', '<a href="mailto:b@e.com">x</a>').attributes.preserved
    assert not score('<a href="rel/page.html">x</a>', '<a href="rel/other.html">x</a>').attributes.preserved
    assert not score('<a href="#n1">x</a>', '<a href="">x</a>').attributes.preserved


# ---------------------------------------------------------------- tag well-formedness, order, multiset, gate


def test_tag_checks_are_exposed_separately_for_a_clean_translation() -> None:
    r = score("<b>one</b> <i>two</i>", "<b>un</b> <i>deux</i>")
    assert (r.tags_multiset_ok, r.tags_well_formed, r.tags_order_ok) == (True, True, True)
    assert r.gate


def test_legitimate_reordering_fails_order_only_and_does_not_gate() -> None:
    r = score("<b>one</b> <i>two</i>", "<i>deux</i> <b>un</b>")
    assert r.tags_multiset_ok and r.tags_well_formed
    assert not r.tags_order_ok
    assert r.gate


def test_crossed_tags_are_not_well_formed_and_do_gate() -> None:
    r = score("<b><i>x</i></b>", "<b><i>x</b></i>")
    assert r.tags_multiset_ok
    assert not r.tags_well_formed
    assert not r.tags_order_ok
    assert not r.gate


def test_unclosed_and_stray_closing_tags_are_not_well_formed() -> None:
    assert not score("<b>x</b>", "<b>x").tags_well_formed
    assert not score("<b>x</b>", "x</b>").tags_well_formed
    assert not score("<b>x</b>", "</b>x<b>").tags_well_formed


def test_missing_and_added_tags_fail_the_multiset_and_the_gate() -> None:
    dropped = score("<b>x</b> y", "x</b> y")
    assert not dropped.tags_multiset_ok and not dropped.gate
    added = score("<b>x</b>", "<b><i>x</i></b>")
    assert not added.tags_multiset_ok and added.tags_well_formed and not added.gate


def test_optional_close_elements_and_void_elements_are_well_formed() -> None:
    src = "<ul><li>a<li>b</ul><p>t<br>u<img src='a.png'>"
    r = score(src, src)
    assert r.tags_well_formed and r.gate


def test_a_closing_tag_may_close_an_optional_close_element_left_open_inside_it() -> None:
    assert score("<ul><li>a</ul>", "<ul><li>b</ul>").tags_well_formed
    assert not score("<ul><li>a</ul>", "<ul><b>b</ul></b>").tags_well_formed


def test_text_without_tags_is_well_formed() -> None:
    r = score("plain", "simple")
    assert r.tags_well_formed and r.tags_multiset_ok and r.tags_order_ok


def test_markdown_tokens_do_not_enter_the_well_formedness_check() -> None:
    assert score("**a** and *b*", "*b* et **a**").tags_well_formed


def test_source_that_is_not_well_formed_is_refused_naming_the_item() -> None:
    with pytest.raises(ValueError, match=r"it1.*well formed"):
        score("<b>x", "<b>x")


def test_each_gate_component_fails_the_gate_alone() -> None:
    base = '<a href="https://e.com/x">{n}</a> see https://e.com/t `c` 5 Acme'
    assert score(base, base, protect=("Acme",)).gate
    cases = {
        "tag": base.replace("</a>", ""),
        "placeholder": base.replace("{n}", "{m}"),
        "url": base.replace("/t", "/u"),
        "code": base.replace("`c`", "`d`"),
        "number": base.replace(" 5 ", " 6 "),
        "protected": base.replace("Acme", "Acmé"),
        "attribute": base.replace("<a ", '<a class="z" '),
    }
    for label, out in cases.items():
        assert not score(base, out, protect=("Acme",)).gate, label


def test_gate_ignores_order() -> None:
    r = score('<b class="a">x</b> <i>y</i>', '<i>y</i> <b class="a">x</b>')
    assert not r.tags_order_ok
    assert r.gate


@pytest.mark.parametrize("attr", ["class", "colspan", "rowspan", "href"])
def test_changed_compared_attribute_fails_the_gate(attr: str) -> None:
    r = score(f'<a {attr}="one">x</a>', f'<a {attr}="two">x</a>')
    assert not r.attributes.preserved
    assert not r.gate


@pytest.mark.parametrize("attr", ["alt", "title", "aria-label", "placeholder"])
def test_changed_translatable_attribute_passes_the_gate(attr: str) -> None:
    r = score(f'<img src="a.png" {attr}="Cat">', f'<img src="a.png" {attr}="Chat">')
    assert r.gate


def test_added_or_dropped_compared_attribute_fails_the_gate() -> None:
    assert not score("<b>x</b>", '<b class="y">x</b>').gate
    assert not score('<b class="y">x</b>', "<b>x</b>").gate


def test_changed_class_fails_and_changed_alt_passes_in_the_same_item() -> None:
    src = '<img class="logo" alt="Cat"> <span class="s" id="1">t</span>'
    assert score(src, '<img class="logo" alt="Chat"> <span class="s" id="2">t</span>').gate
    assert not score(src, '<img class="icon" alt="Chat"> <span class="s" id="1">t</span>').gate
    assert not score(src, '<img class="logo" alt="Chat"> <span class="t" id="1">t</span>').gate


def test_gate_is_stricter_than_nothing_for_empty_output() -> None:
    assert not score("<b>x</b>", "").gate


# ---------------------------------------------------------------- placeholders


@pytest.mark.parametrize(
    "placeholder",
    [
        "{name}",
        "{{name}}",
        "{{ name }}",
        "{0}",
        "%s",
        "%d",
        "%(name)s",
        "%1$s",
        "%05.2f",
        "$VAR",
        "${VAR}",
        "$user_name",
    ],
)
def test_each_placeholder_pattern_is_found_and_lost_is_detected(placeholder: str) -> None:
    src = f"Hello {placeholder} bye"
    ok = score(src, f"Bonjour {placeholder} salut")
    assert ok.placeholders.n_source == 1 and ok.placeholders.preserved
    lost = score(src, "Bonjour salut")
    assert not lost.placeholders.preserved and lost.placeholders.n_missing == 1


def test_translated_placeholder_name_is_detected() -> None:
    r = score("Dear {name},", "Cher {nom},")
    assert not r.placeholders.preserved
    assert r.placeholders.n_missing == 1 and r.placeholders.n_extra == 1


def test_repeated_placeholder_needs_every_occurrence() -> None:
    r = score("{x} and {x}", "{x} et")
    assert r.placeholders.n_missing == 1


def test_percent_sign_in_prose_and_urls_is_not_a_placeholder() -> None:
    r = score(
        "Save 100% today https://e.com/a%e2%80%93b", "Economisez 100% aujourd'hui https://e.com/a%e2%80%93b"
    )
    assert r.placeholders.n_source == 0


def test_json_braces_are_not_placeholders() -> None:
    assert score('{"a": 1}', '{"a": 1}').placeholders.n_source == 0


# ---------------------------------------------------------------- URLs and code


def test_changed_url_is_detected() -> None:
    r = score("See https://example.com/en/page now", "Voir https://example.com/fr/page maintenant")
    assert not r.urls.preserved
    assert r.urls.n_missing == 1 and r.urls.n_extra == 1


def test_trailing_punctuation_is_not_part_of_the_url() -> None:
    r = score("See https://example.com/a.", "Voir https://example.com/a !")
    assert r.urls.preserved


def test_url_in_href_is_checked() -> None:
    r = score('<a href="https://e.com/a">x</a>', '<a href="https://e.com/b">x</a>')
    assert not r.urls.preserved
    assert not r.attributes.preserved
    assert not r.gate


def test_inline_code_changed_is_detected() -> None:
    r = score("Run `git status` first", "Lancez `git état` d'abord")
    assert not r.code_spans.preserved
    assert r.code_spans.n_missing == 1


def test_tilde_fenced_code_changed_is_detected() -> None:
    src = "Example:\n~~~\nls -l\n~~~\nDone"
    assert score(src, "Exemple :\n~~~\nls -l\n~~~\nFini").code_spans.preserved
    assert not score(src, "Exemple :\n~~~\nls -a\n~~~\nFini").code_spans.preserved


def test_fenced_code_with_a_backtick_inside_is_one_span() -> None:
    src = "Run:\n```\necho `date` 5\n```\nok"
    r = score(src, src)
    assert r.code_spans.n_source == 1
    assert r.numbers.n_source == 0


def test_fenced_code_changed_is_detected() -> None:
    src = "Example:\n```\nprint('hi')\n```\nDone"
    assert score(src, "Exemple :\n```\nprint('hi')\n```\nFini").code_spans.preserved
    assert not score(src, "Exemple :\n```\nprint('salut')\n```\nFini").code_spans.preserved


def test_html_code_element_content_is_checked() -> None:
    r = score("Use <code>len(x)</code> here", "Utilisez <code>longueur(x)</code> ici")
    assert not r.code_spans.preserved
    assert r.tags.preserved


def test_tags_and_numbers_inside_code_are_not_scored_separately() -> None:
    r = score("Type `<b>12</b>` now", "Tapez `<b>12</b>` maintenant")
    assert r.tags.n_source == 0 and r.numbers.n_source == 0


# ---------------------------------------------------------------- numbers


def test_altered_number_is_detected() -> None:
    r = score("We sold 120 units in 2024", "Nous avons vendu 210 unités en 2024")
    assert not r.numbers.preserved
    assert r.numbers.n_missing == 1 and r.numbers.n_extra == 1


def test_number_count_matters() -> None:
    r = score("2 and 2", "2 et")
    assert r.numbers.n_missing == 1


def test_extra_numbers_are_reported_but_do_not_fail() -> None:
    r = score("one item", "1 article")
    assert r.numbers.n_source == 0 and r.numbers.preserved and r.numbers.n_extra == 1


def test_exact_matching_without_a_convention_table() -> None:
    r = score("Price 1,234.50 EUR", "Prix 1.234,50 EUR")
    assert not r.numbers.preserved


def test_convention_table_allows_decimal_and_group_separators() -> None:
    conv = NumberConventions(
        source=NumberConvention(decimal=".", group=","), target=NumberConvention(decimal=",", group=".")
    )
    assert score("Price 1,234.50 EUR", "Prix 1.234,50 EUR", number_conventions=conv).numbers.preserved
    assert not score("Price 1,234.50 EUR", "Prix 1.234,60 EUR", number_conventions=conv).numbers.preserved
    # the same digits read under the target convention are another number
    assert not score("Price 1.2345 EUR", "Prix 1.2345 EUR", number_conventions=conv).numbers.preserved
    # except a mark followed by exactly three digits, which is ambiguous and matches either reading (rule 3)
    assert score("Price 1.234 EUR", "Prix 1.234 EUR", number_conventions=conv).numbers.preserved


def test_convention_table_with_space_grouping() -> None:
    conv = NumberConventions(
        source=NumberConvention(decimal=".", group=","),
        target=NumberConvention(decimal=",", group="\u202f"),
    )
    assert score("Pop 12,345,678.9", "Pop 12\u202f345\u202f678,9", number_conventions=conv).numbers.preserved


def test_convention_table_digit_script() -> None:
    conv = NumberConventions(
        source=NumberConvention(decimal=".", group=","),
        target=NumberConvention(decimal=".", group=",", digits="٠١٢٣٤٥٦٧٨٩"),
    )
    assert score("Room 305", "Room ٣٠٥", number_conventions=conv).numbers.preserved
    assert not score("Room 305", "Room ٣٠٦", number_conventions=conv).numbers.preserved


def test_plain_space_is_not_a_group_separator_without_a_convention() -> None:
    r = score("In 2020 300 people came", "En 2020 300 personnes sont venues")
    assert r.numbers.n_source == 2


def test_digits_in_tag_names_attributes_urls_and_placeholders_are_not_numbers() -> None:
    r = score(
        '<h1 id="a7">T</h1> https://e.com/9 %1$s {x2} $V3', '<h1 id="a7">T</h1> https://e.com/9 %1$s {x2} $V3'
    )
    assert r.numbers.n_source == 0


def test_html_entities_are_not_numbers() -> None:
    r = score("Don&#39;t pay &#x27; 5 &amp; 6&nbsp;now", "Ne payez pas &#39; 5 &amp; 6&nbsp;maintenant")
    assert r.numbers.n_source == 2


def test_unparsable_number_is_compared_as_written_under_a_convention() -> None:
    conv = NumberConventions(
        source=NumberConvention(decimal=".", group=","), target=NumberConvention(decimal=",", group=".")
    )
    assert score("Version 1.2.3", "Version 1.2.3", number_conventions=conv).numbers.preserved
    assert not score("Version 1.2.3", "Version 1.2.4", number_conventions=conv).numbers.preserved


def test_malformed_number_never_matches_a_well_formed_one() -> None:
    conv = NumberConventions(
        source=NumberConvention(decimal=".", group=","), target=NumberConvention(decimal=",", group=".")
    )
    # 1234.567 is a decimal in the source convention but not a valid number in the target convention
    assert not score("Total 1234.567", "Total 1234.567", number_conventions=conv).numbers.preserved
    # 1234,567 is not valid in the source convention (group of four digits), so it is not read as 1234567
    assert not score("Code 1234,567", "Code 1234567", number_conventions=conv).numbers.preserved
    # 1,5 is not valid in the source convention (group of one digit); the same digits are valid in the target
    assert not score("Size 1,5 kg", "Taille 1,5 kg", number_conventions=conv).numbers.preserved


def test_ordered_list_markers_are_not_numbers() -> None:
    assert score("1. one\n2. two", "1. un\n2. deux").numbers.n_source == 0


# ---------------------------------------------------------------- protected entities


def test_changed_protected_entity_is_detected() -> None:
    r = score("Acme Corp sells widgets", "Acme Société vend des widgets", protect=("Acme Corp",))
    assert not r.protected.preserved
    assert r.protected.n_missing == 1
    assert not r.all_preserved


def test_protected_match_is_exact_and_case_sensitive() -> None:
    assert not score("Ask Acme Corp", "Demandez acme corp", protect=("Acme Corp",)).protected.preserved


def test_protected_entity_counted_per_occurrence() -> None:
    r = score("Acme Corp and Acme Corp", "Acme Corp et Acme", protect=("Acme Corp",))
    assert r.protected.n_source == 2 and r.protected.n_missing == 1


def test_protect_string_absent_from_source_is_refused_naming_item_and_string() -> None:
    with pytest.raises(ValueError, match=r"it1.*Globex"):
        score("Acme Corp", "Acme Corp", protect=("Globex",))


def test_empty_protect_string_is_refused() -> None:
    with pytest.raises(ValueError, match="empty"):
        score("Acme Corp", "Acme Corp", protect=("",))


def test_no_protect_list_means_nothing_to_check() -> None:
    r = score("Acme", "Acme")
    assert r.protected.n_source == 0 and r.protected.preserved


# ---------------------------------------------------------------- empty output


def test_empty_output_fails_every_applicable_check() -> None:
    r = score(RICH_SOURCE, "", protect=PROTECT)
    assert not r.all_preserved
    assert not r.tags.preserved and not r.placeholders.preserved and not r.urls.preserved
    assert not r.code_spans.preserved and not r.numbers.preserved and not r.protected.preserved


# ---------------------------------------------------------------- copy-the-source baseline


def test_copy_of_the_source_is_100_percent_copied() -> None:
    sources = ["Hello world", "<b>x</b> 5", "Bonjour"]
    assert copy_rate(list(zip(sources, sources, strict=True))) == 1.0
    assert all(copied_source(s, s) for s in sources)


def test_copy_baseline_passes_the_format_checks_trivially() -> None:
    r = score(RICH_SOURCE, RICH_SOURCE, protect=PROTECT)
    assert r.all_preserved and r.copied_source


def test_copy_rate_is_a_share_of_items() -> None:
    pairs = [("a b", "a b"), ("a b", "x y"), ("c", "c"), ("d", "e")]
    assert copy_rate(pairs) == 0.5


def test_copy_ignores_outer_whitespace_only() -> None:
    assert copied_source("Hello", "  Hello\n")
    assert not copied_source("Hello world", "Hello  world")


def test_copy_rate_refuses_an_empty_list() -> None:
    with pytest.raises(ValueError, match="empty"):
        copy_rate([])


# ---------------------------------------------------------------- aggregate


def _results() -> list[FormatResult]:
    return [
        score_item("a", "<b>x</b> 5", "<b>y</b> 5"),
        score_item("b", "<b>x</b> 5", "y 5"),
        score_item("c", "no tags 7", "sans balises 8"),
        score_item("d", "same", "same"),
    ]


def test_aggregate_rates_over_applicable_items() -> None:
    agg = aggregate("C", _results())
    assert agg.set_name == "C" and agg.n_items == 4
    assert agg.tags.n_applicable == 2 and agg.tags.n_passed == 1 and agg.tags.rate == 0.5
    assert agg.tag_order.n_applicable == 2 and agg.tag_order.n_passed == 1
    assert agg.numbers.n_applicable == 3 and agg.numbers.n_passed == 2
    assert agg.numbers.rate == pytest.approx(2 / 3)
    assert agg.copied_rate == 0.25
    assert agg.all_preserved_rate == 0.5  # a and d
    assert agg.gate_rate == 0.5
    assert agg.tags_well_formed.n_applicable == 2 and agg.tags_well_formed.n_passed == 2


def test_aggregate_gate_rate_ignores_order_but_all_preserved_rate_does_not() -> None:
    results = [
        score_item("a", "<b>x</b> <i>y</i>", "<i>y</i> <b>x</b>"),  # reordered: gate passes
        score_item("b", "<b>x</b> 5", "<b>x</b> 6"),  # number changed: gate fails
    ]
    agg = aggregate("C", results)
    assert agg.gate_rate == 0.5
    assert agg.all_preserved_rate == 0.0
    assert agg.tag_order.n_passed == 1 and agg.tag_order.n_applicable == 2


def test_aggregate_rate_is_none_when_no_item_applies() -> None:
    agg = aggregate("C", [score_item("a", "plain", "simple")])
    assert agg.urls.n_applicable == 0 and agg.urls.rate is None


def test_aggregate_refuses_an_empty_list() -> None:
    with pytest.raises(ValueError, match="empty"):
        aggregate("C", [])


def test_scoring_is_deterministic() -> None:
    a = aggregate("C", _results())
    b = aggregate("C", _results())
    assert a == b
    assert repr(a) == repr(b)


# ---------------------------------------------------------------- strip_non_prose


def test_strip_removes_tags_urls_code_placeholders_and_numbers() -> None:
    text = (
        '<p class="x">Visit <a href="https://e.com/a?id=7">{name}</a> now `pip install` 42 times'
        " &amp; 1,234.5</p>"
    )
    assert strip_non_prose(text) == "Visit now times"


def test_strip_removes_fenced_code_and_html_code_content() -> None:
    assert strip_non_prose("Run:\n```\nls -l\n```\nthen <code>len(x)</code> done") == "Run: then done"


def test_strip_removes_markdown_markers_and_link_targets() -> None:
    text = (
        "# Title\n\n- **bold** and *it* [the docs](https://e.com/d) or [local](page.html)\n"
        "1. first ![pic](a.png)"
    )
    assert strip_non_prose(text) == "Title bold and it the docs or local first pic"


def test_strip_keeps_snake_case_and_prose_asterisk_words() -> None:
    assert strip_non_prose("call my_func_name now") == "call my_func_name now"


def test_strip_removes_printf_and_shell_placeholders() -> None:
    assert (
        strip_non_prose("Hello %s and %(n)d and $USER and ${HOME} and {{x}} bye")
        == "Hello and and and and bye"
    )


def test_strip_of_markup_only_text_is_empty() -> None:
    assert strip_non_prose('<div><a href="https://e.com/x">https://e.com/y</a></div> 12 {a}') == ""


def test_strip_collapses_whitespace_and_is_deterministic() -> None:
    text = "a  <br>\n\n  b\t<i>c</i>"
    assert strip_non_prose(text) == "a b c"
    assert strip_non_prose(text) == strip_non_prose(text)


def test_strip_link_target_scan_stops_at_the_end_of_the_line() -> None:
    assert strip_non_prose("see x](oops\nmore) end") == "see x oops more) end"


# ---------------------------------------------------------------- number canonicalization needs the table


def test_requesting_canonicalization_without_a_table_is_refused_naming_the_item() -> None:
    with pytest.raises(ValueError, match=r"item it1: .*convention table"):
        score_item("it1", "Total 1,234.5", "Gesamt 1.234,5", canonicalize_numbers=True)


def test_requesting_canonicalization_with_a_table_scores_by_value() -> None:
    conv = NumberConventions(
        source=NumberConvention(decimal=".", group=","), target=NumberConvention(decimal=",", group=".")
    )
    r = score_item(
        "it1", "Total 1,234.5", "Gesamt 1.234,5", number_conventions=conv, canonicalize_numbers=True
    )
    assert r.numbers.preserved


def test_without_the_request_and_without_a_table_the_exact_match_still_applies() -> None:
    assert not score("Total 1,234.5", "Gesamt 1.234,5").numbers.preserved
    assert score("Total 1,234.5", "Gesamt 1,234.5").numbers.preserved


# ---------------------------------------------------------------- score_item_protocol


def test_score_item_protocol_has_no_parameter_for_the_table() -> None:
    params = inspect.signature(score_item_protocol).parameters
    assert "number_conventions" not in params and "canonicalize_numbers" not in params
    assert {"source_language", "target_language"} <= set(params)
    assert params["source_language"].kind is inspect.Parameter.KEYWORD_ONLY
    assert params["target_language"].kind is inspect.Parameter.KEYWORD_ONLY
    with pytest.raises(TypeError):
        score_item_protocol(  # type: ignore[call-arg]
            "it1", "a 1", "b 1", source_language="en", target_language="de", number_conventions=None
        )


def test_score_item_protocol_uses_the_table_of_the_pair() -> None:
    r = score_item_protocol(
        "it1", "Total 1,234.5 EUR", "Gesamt 1.234,5 EUR", source_language="en", target_language="de"
    )
    assert r.numbers.preserved and r.gate
    r = score_item_protocol(
        "it1", "Total 1,234.5 EUR", "Gesamt 1.234,6 EUR", source_language="en", target_language="de"
    )
    assert not r.numbers.preserved and not r.gate


def test_score_item_protocol_keeps_the_other_checks_and_the_protect_list() -> None:
    src = "<p>Call Acme Corp, {name}: 1,234.5</p>"
    ok = score_item_protocol(
        "it1", src, "<p>Appelez Acme Corp, {name} : 1\u202f234,5</p>",
        source_language="en", target_language="fr", protect=("Acme Corp",),
    )  # fmt: skip
    assert ok.gate
    bad = score_item_protocol(
        "it1", src, "<p>Appelez Acme, {name} : 1\u202f234,5</p>",
        source_language="en", target_language="fr", protect=("Acme Corp",),
    )  # fmt: skip
    assert not bad.gate and not bad.protected.preserved


def test_score_item_protocol_refuses_an_unknown_language_naming_the_item() -> None:
    with pytest.raises(ValueError, match=r"item it9: .*unknown language 'xx'"):
        score_item_protocol("it9", "a 1", "b 1", source_language="en", target_language="xx")


# ---------------------------------------------------------------- four rules found on human references
# PROTOCOL section 5, "Set C scoring definitions" (2026-11-24).


def sup(text: str, cls: str = "oj-super") -> str:
    return f'<span class="{cls}">{text}</span>'


# (1) an extra oj-super span of one to three letters is not an extra tag


@pytest.mark.parametrize("letters", ["o", "º", "os", "abc", "éè"])
def test_extra_superscript_ordinal_of_one_to_three_letters_is_allowed(letters: str) -> None:
    r = score("<p>Regulation No 910 applies.</p>", f"<p>Regulamento n.{sup(letters)} 910 aplica-se.</p>")
    assert r.tags.preserved and r.tags_multiset_ok and r.tags_well_formed and r.tags_order_ok
    assert r.tags.n_extra == 0 and r.gate


@pytest.mark.parametrize("letters", ["abcd", "1", "o1", "", "n o", "o."])
def test_superscript_span_with_other_text_is_still_an_extra_tag(letters: str) -> None:
    r = score("<p>Regulation No 910 applies.</p>", f"<p>Regulamento n.{sup(letters)} 910 aplica-se.</p>")
    assert not r.tags.preserved and not r.gate


def test_only_the_exact_oj_super_class_is_allowed() -> None:
    src = "<p>No 910</p>"
    assert not score(src, f"<p>n.{sup('o', 'oj-bold')} 910</p>").gate
    assert not score(src, f"<p>n.{sup('o', 'oj-super oj-note-tag')} 910</p>").gate
    assert not score(src, "<p>n.<b>o</b> 910</p>").gate
    assert not score(src, '<p>n.<span class="oj-super" id="x">o</span> 910</p>').tags.preserved


def test_superscript_ordinal_tag_name_case_and_quote_style_do_not_matter() -> None:
    src = "<p>No 910</p>"
    assert score(src, "<p>n.<SPAN class='oj-super'>o</SPAN> 910</p>").gate
    assert score(src, '<p>n.<span  class = "oj-super" >o</span > 910</p>').gate
    assert not score(src, '<p>n.<span class="OJ-SUPER">o</span> 910</p>').gate


def test_superscript_span_with_another_attribute_is_still_an_extra_tag() -> None:
    src = "<p>No 910</p>"
    assert not score(src, '<p>n.<span id="x" class="oj-super">o</span> 910</p>').tags.preserved
    assert not score(src, '<p>n.<span class="oj-super" id="x">o</span> 910</p>').tags.preserved
    assert not score(src, '<p>n.<span lang="pt" class="oj-super">o</span> 910</p>').tags.preserved


def test_superscript_surplus_is_the_output_count_minus_the_source_count() -> None:
    two = f"<p>n.{sup('o')} 1 and n.{sup('o')} 2</p>"
    assert score(two, f"<p>{sup('o')} {sup('o')} {sup('o')} 1 2</p>").tags.preserved
    assert score(two, f"<p>{sup('o')} {sup('o')} {sup('o')} {sup('o')} 1 2</p>").tags.preserved
    assert not score(two, f"<p>{sup('o')} 1 2</p>").tags.preserved


def test_several_extra_superscript_ordinals_are_allowed() -> None:
    r = score("<p>No 1 and No 2</p>", f"<p>n.{sup('o')} 1 et n.{sup('o')} 2</p>")
    assert r.gate and r.tags.n_extra == 0


def test_superscript_ordinal_already_in_the_source_is_not_forgiven_when_dropped() -> None:
    src = f"<p>n.{sup('o')} 910</p>"
    assert score(src, src).gate
    assert not score(src, "<p>n. 910</p>").tags.preserved
    # Source has one, the output has three: two are extra and allowed, one matches.
    assert score(src, f"<p>{sup('o')} {sup('o')} {sup('o')} 910</p>").tags.preserved


def test_extra_superscript_ordinal_does_not_hide_a_missing_tag_or_a_changed_attribute() -> None:
    src = '<p class="a"><b>x</b> No 5</p>'
    assert not score(src, f'<p class="a">x n.{sup("o")} 5</p>').tags.preserved
    assert not score(src, f'<p class="b"><b>x</b> n.{sup("o")} 5</p>').attributes.preserved


def test_superscript_ordinal_rule_uses_the_scorer_and_the_claim_level_entry_point() -> None:
    r = proto("<p>Regulation No 910/2014</p>", f"<p>Regulamento n.{sup('o')} 910/2014</p>", "pt")
    assert r.gate


# (2) numeric dates are compared as the multiset of their integer components


@pytest.mark.parametrize(
    ("language", "date"),
    [
        ("hu", "2008. 11. 12."),
        ("hu", "2008.11.12."),
        ("lt", "2008-11-12"),
        ("de", "12.11.2008"),
        ("fr", "12.11.2008"),
    ],
)
def test_numeric_date_in_another_format_passes(language: str, date: str) -> None:
    r = proto("<p>Decision of 12.11.2008 applies.</p>", f"<p>Beschluss vom {date} gilt.</p>", language)
    assert r.numbers.preserved and r.numbers.n_source == 3 and r.gate


@pytest.mark.parametrize(
    "date", ["2008. 11. 13.", "2008-11-13", "13.11.2008", "12.11.2009", "2008. 12. 12.", "2008-11"]
)
def test_numeric_date_with_a_changed_digit_fails(date: str) -> None:
    r = proto("<p>Decision of 12.11.2008 applies.</p>", f"<p>Beschluss vom {date} gilt.</p>", "hu")
    assert not r.numbers.preserved and not r.gate


@pytest.mark.parametrize(
    "date",
    [
        "2026. 06. 05.",
        "2026.06.05.",
        "2026.\u00a006.\u00a005.",
        "2026.\u202f06.\u202f05.",
        "2026. 06. 05",
        "2026.06.05",
    ],
)
def test_year_first_dotted_date_with_any_spacing_and_zero_padding(date: str) -> None:
    assert proto("<p>of 5.6.2026 applies</p>", f"<p>gilt am {date} hier</p>", "hu").numbers.preserved
    assert not proto(
        "<p>of 5.6.2026 applies</p>", f"<p>gilt am {date.replace('05', '06')} hier</p>", "hu"
    ).numbers.preserved


def test_two_digit_years_are_not_dates() -> None:
    assert not score("v 12.11.08", "v 08.11.12").numbers.preserved
    assert not proto("<p>v 12.11.08</p>", "<p>v 08.11.12</p>", "de").numbers.preserved
    assert proto("<p>v 12.11.08</p>", "<p>v 12.11.08</p>", "de").numbers.preserved


def test_a_date_inside_a_longer_dotted_or_hyphenated_code_is_not_a_date() -> None:
    # 1.12.11.2008 and 1.2.2026.5 are codes, compared as written; so is 2008-06-05-3.
    assert not score("id 1.12.11.2008", "id 1.11.12.2008").numbers.preserved
    assert score("id 1.12.11.2008", "id 1.12.11.2008").numbers.preserved
    assert not score("id 1.2.2026.5", "id 2026.2.1.5").numbers.preserved
    assert not score("code 2008-06-05-3", "code 2008-6-5-3").numbers.preserved


def test_dropped_numeric_date_fails_and_zero_padding_does_not_matter() -> None:
    assert not proto("<p>of 12.11.2008 applies</p>", "<p>gilt</p>", "de").numbers.preserved
    assert proto("<p>of 5.6.2026 applies</p>", "<p>le 2026-06-05 s'applique</p>", "fr").numbers.preserved


def test_date_rule_is_narrow_other_dotted_numbers_are_unchanged() -> None:
    assert score("v 1.2.3", "v 1.2.3").numbers.preserved
    assert not score("v 1.2.3", "v 1.2.4").numbers.preserved
    assert not proto("<p>range 2024-2028</p>", "<p>plage 2024-2029</p>", "fr").numbers.preserved
    assert proto("<p>range 2024-2028</p>", "<p>plage 2024-2028</p>", "fr").numbers.preserved


def test_a_date_is_compared_as_a_multiset_so_a_swapped_day_and_month_passes() -> None:
    # Known limit of the rule, stated in the protocol: only the components are compared.
    assert proto("<p>of 12.11.2008</p>", "<p>vom 11.12.2008</p>", "de").numbers.preserved


def test_dates_are_counted_per_component() -> None:
    r = proto("<p>from 1.2.2026 to 3.4.2026</p>", "<p>von 1.2.2026</p>", "de")
    assert not r.numbers.preserved and r.numbers.n_source == 6 and r.numbers.n_missing == 3


# (3) a number with one dot or comma and exactly three digits is ambiguous


@pytest.mark.parametrize("out", ["2.346", "2,346", "2346", "2 346", "2\u00a0346"])
@pytest.mark.parametrize("language", ["de", "fr", "en", "sv"])
def test_ambiguous_three_digit_number_matches_either_reading(language: str, out: str) -> None:
    assert proto("<p>code 2.346 here</p>", f"<p>Kode {out} hier</p>", language).numbers.preserved
    assert proto("<p>code 2,346 here</p>", f"<p>Kode {out} hier</p>", language).numbers.preserved


@pytest.mark.parametrize("out", ["2.347", "2,347", "2347", "2.34", "2.3460", "3.346", "1.346", "2"])
def test_ambiguous_three_digit_number_with_a_changed_digit_fails(out: str) -> None:
    assert not proto("<p>code 2.346 here</p>", f"<p>Kode {out} hier</p>", "de").numbers.preserved


def test_ambiguity_is_narrow() -> None:
    # Four digits after the mark, a leading zero before the mark, two marks: not ambiguous.
    assert not proto("<p>12.3456</p>", "<p>123456</p>", "de").numbers.preserved
    assert proto("<p>12.3456</p>", "<p>12,3456</p>", "de").numbers.preserved
    assert not proto("<p>0.346</p>", "<p>346</p>", "de").numbers.preserved
    assert proto("<p>0.346</p>", "<p>0,346</p>", "de").numbers.preserved
    assert not proto("<p>1.234.567</p>", "<p>1.234.568</p>", "de").numbers.preserved
    assert proto("<p>1,234,567</p>", "<p>1.234.567</p>", "de").numbers.preserved
    assert not proto("<p>2.346 and 5</p>", "<p>2346</p>", "de").numbers.preserved


def test_ambiguity_needs_one_to_three_digits_in_front_and_three_behind() -> None:
    assert not proto("<p>0.346</p>", "<p>0.346</p>", "de").numbers.preserved  # a decimal, not a group
    assert not proto("<p>2.34</p>", "<p>234</p>", "de").numbers.preserved
    assert proto("<p>2.34</p>", "<p>2,34</p>", "de").numbers.preserved
    assert not proto("<p>1234.567</p>", "<p>1234567</p>", "de").numbers.preserved
    assert not proto("<p>2.3466</p>", "<p>23466</p>", "de").numbers.preserved


def test_ambiguity_reads_native_digits_first() -> None:
    arabic = NumberConvention(
        decimal=",", group=".", digits="\u0660\u0661\u0662\u0663\u0664\u0665\u0666\u0667\u0668\u0669"
    )
    conv = NumberConventions(source=NumberConvention(decimal=".", group=","), target=arabic)
    assert score(
        "<p>code 2.346</p>", "<p>code \u0662,\u0663\u0664\u0666</p>", number_conventions=conv
    ).numbers.preserved
    assert not score(
        "<p>code 2.346</p>", "<p>code \u0662,\u0663\u0664\u0667</p>", number_conventions=conv
    ).numbers.preserved


def test_ambiguity_applies_only_with_a_convention_table() -> None:
    assert not score("<p>2.346</p>", "<p>2346</p>").numbers.preserved
    assert score("<p>2.346</p>", "<p>2.346</p>").numbers.preserved


# (4) the numbers of an article reference N(M) are excluded


@pytest.mark.parametrize(
    "out",
    ["artikel 6.1", "article 6, paragraphe 1", "Artikel 6 Absatz 1", "artikel 6(1)", "artykulu", ""],
)
def test_article_reference_numbers_are_not_checked(out: str) -> None:
    r = proto("<p>Having regard to Article 6(1) thereof,</p>", f"<p>{out}</p>", "sv")
    assert r.numbers.n_source == 0 and r.numbers.preserved


def test_a_dropped_number_outside_an_article_reference_still_fails() -> None:
    src = "<p>5 items under Article 6(1) thereof</p>"
    r = proto(src, "<p>5 Gegenstande nach Artikel 6.1</p>", "de")
    assert r.numbers.n_source == 1 and r.numbers.preserved
    assert not proto(src, "<p>Gegenstande nach Artikel 6.1</p>", "de").numbers.preserved


def test_article_reference_needs_digits_inside_the_parentheses_and_no_decimal_before() -> None:
    assert not proto("<p>point 5(a) here</p>", "<p>Punkt hier</p>", "de").numbers.preserved
    assert proto("<p>point 5(a) here</p>", "<p>Punkt 5(a) hier</p>", "de").numbers.preserved
    assert not proto("<p>ratio 2.6(1) end</p>", "<p>Verhaeltnis 2.7(1) Ende</p>", "de").numbers.preserved
    assert proto("<p>ratio 2.6(1) end</p>", "<p>Verhaeltnis 2,6(1) Ende</p>", "de").numbers.preserved


def test_article_reference_rule_is_narrow() -> None:
    f = proto
    assert f("<p>point 6 (1) here</p>", "<p>Punkt 6 hier</p>", "de").numbers.n_source == 2
    assert not f("<p>point 6 (1) here</p>", "<p>Punkt 6 hier</p>", "de").numbers.preserved
    assert f("<p>Article 6(1)(b)</p>", "<p>Artikel</p>", "de").numbers.n_source == 0
    assert f("<p>(1) first (a) second</p>", "<p>(1) erstens (a) zweitens</p>", "de").numbers.n_source == 1
    assert f("<p>Article 12(34) and 7</p>", "<p>Artikel 12 Absatz 34</p>", "de").numbers.n_source == 1
    assert not f("<p>Article 12(34) and 7</p>", "<p>Artikel 12 Absatz 34</p>", "de").numbers.preserved
    assert f("<p>Article 6(1)</p>", "<p>Article 6(1)</p>", "en").numbers.n_extra == 0


def test_rules_work_together_on_a_realistic_human_translation() -> None:
    src = (
        '<p class="oj-normal">Having regard to Regulation (EU) No 910/2014 of 12.11.2008, '
        "in particular Article 6(1), code 2.346.</p>"
    )
    out = (
        '<p class="oj-normal">tendo em conta o Regulamento (UE) n.' + sup("o") + " 910/2014 de 2008-11-12, "
        "nomeadamente o artigo 6.1, código 2,346.</p>"
    )
    assert proto(src, out, "pt").gate
