"""Tests for the number-convention table of the 24 EU languages (PROTOCOL section 5, set C).

The expected table is written out here as a second, independent copy (decimal mark, group class) and
was also compared with the CLDR data of Node's ICU in a one-off check; the code does not import this.
"""

from __future__ import annotations

import dataclasses

import pytest

from olala_translate.eval.format_checks import NumberConvention, NumberConventions, score_item_protocol
from olala_translate.eval.number_conventions import (
    EU_LANGUAGES,
    NEEDS_NATIVE_REVIEW,
    NUMBER_CONVENTION_TABLE,
    convention_for,
    conventions_for_pair,
)

NBSP = chr(0x00A0)  # no-break space
NNBSP = chr(0x202F)  # narrow no-break space

# language: (decimal mark, group class) with group class "dot", "comma", "nbsp" (no-break space) or "nnbsp"
EXPECTED: dict[str, tuple[str, str]] = {
    "bg": (",", "nbsp"),
    "cs": (",", "nbsp"),
    "da": (",", "dot"),
    "de": (",", "dot"),
    "el": (",", "dot"),
    "en": (".", "comma"),
    "es": (",", "dot"),
    "et": (",", "nbsp"),
    "fi": (",", "nbsp"),
    "fr": (",", "nnbsp"),
    "ga": (".", "comma"),
    "hr": (",", "dot"),
    "hu": (",", "nbsp"),
    "it": (",", "dot"),
    "lt": (",", "nbsp"),
    "lv": (",", "nbsp"),
    "mt": (".", "comma"),
    "nl": (",", "dot"),
    "pl": (",", "nbsp"),
    "pt": (",", "nbsp"),
    "ro": (",", "dot"),
    "sk": (",", "nbsp"),
    "sl": (",", "dot"),
    "sv": (",", "nbsp"),
}
GROUP_CHAR = {"dot": ".", "comma": ",", "nbsp": NBSP, "nnbsp": NNBSP}


def pscore(source: str, output: str, sl: str, tl: str) -> bool:
    return score_item_protocol("it", source, output, source_language=sl, target_language=tl).numbers.preserved


# ---------------------------------------------------------------- the table


def test_the_table_has_exactly_the_24_eu_languages() -> None:
    assert len(EU_LANGUAGES) == 24 and len(set(EU_LANGUAGES)) == 24
    assert set(EU_LANGUAGES) == set(EXPECTED)
    assert set(NUMBER_CONVENTION_TABLE) == set(EU_LANGUAGES)


@pytest.mark.parametrize("language", sorted(EXPECTED))
def test_each_language_has_its_entry(language: str) -> None:
    conv = convention_for(language)
    decimal, group_class = EXPECTED[language]
    assert isinstance(conv, NumberConvention)
    assert conv.decimal == decimal
    assert conv.group == GROUP_CHAR[group_class]
    assert conv.digits == "0123456789"
    assert conv.decimal != conv.group


def test_review_flags_are_a_subset_of_the_table_and_listed_in_the_docstring() -> None:
    import olala_translate.eval.number_conventions as module

    assert NEEDS_NATIVE_REVIEW.issubset(EU_LANGUAGES)
    assert NEEDS_NATIVE_REVIEW  # at least the languages the author is not sure about
    assert module.__doc__ is not None
    assert "NEEDS NATIVE REVIEW" in module.__doc__
    for language in sorted(NEEDS_NATIVE_REVIEW):
        assert NUMBER_CONVENTION_TABLE[language].needs_native_review
        assert f"``{language}``" in module.__doc__
    for language in set(EU_LANGUAGES) - NEEDS_NATIVE_REVIEW:
        assert not NUMBER_CONVENTION_TABLE[language].needs_native_review


def test_the_docstring_lists_exactly_the_languages_flagged_for_review() -> None:
    import re

    import olala_translate.eval.number_conventions as module

    assert module.__doc__ is not None
    review_part = module.__doc__.split("NEEDS NATIVE REVIEW.", 1)[1].split("Decided 2026-11-23", 1)[0]
    listed = set(re.findall(r"^\* ``([a-z]{2})``:", review_part, flags=re.MULTILINE))
    assert listed == set(NEEDS_NATIVE_REVIEW)
    assert listed == {"es", "ga", "hr", "mt", "pt", "ro", "sl"}


def test_the_table_entries_are_immutable() -> None:
    entry = NUMBER_CONVENTION_TABLE["de"]
    with pytest.raises(dataclasses.FrozenInstanceError):
        entry.decimal = "."  # type: ignore[misc]
    with pytest.raises(TypeError):
        NUMBER_CONVENTION_TABLE["xx"] = entry  # type: ignore[index]


def test_an_unknown_language_is_refused_naming_it() -> None:
    for bad in ("xx", "EN", "de-DE", "", "eng"):
        with pytest.raises(ValueError, match=f"unknown language {bad!r}"):
            convention_for(bad)


# ---------------------------------------------------------------- the pair


def test_pair_takes_the_source_convention_from_the_source_language() -> None:
    pair = conventions_for_pair("en", "de")
    assert isinstance(pair, NumberConventions)
    assert pair.source == convention_for("en")
    assert pair.target == convention_for("de")
    assert conventions_for_pair("de", "en").source == convention_for("de")


def test_pair_direction_matters() -> None:
    assert conventions_for_pair("en", "fr") != conventions_for_pair("fr", "en")


def test_pair_with_an_unknown_language_is_refused() -> None:
    with pytest.raises(ValueError, match="unknown language 'xx'"):
        conventions_for_pair("en", "xx")
    with pytest.raises(ValueError, match="unknown language 'xx'"):
        conventions_for_pair("xx", "en")


# ---------------------------------------------------------------- scoring through the table


def test_en_to_de_passes_with_the_german_separators() -> None:
    assert pscore("Total 1,234.5 EUR", "Gesamt 1.234,5 EUR", "en", "de")


def test_en_to_de_fails_with_the_english_separators_kept() -> None:
    assert not pscore("Total 1,234.5 EUR", "Gesamt 1,234.5 EUR", "en", "de")


@pytest.mark.parametrize("space", [" ", NBSP, NNBSP])
def test_en_to_fr_passes_with_any_space_as_group_separator(space: str) -> None:
    assert pscore("Total 1,234.5 EUR", f"Total 1{space}234,5 EUR", "en", "fr")
    assert pscore("Pop 12,345,678.9", f"Pop 12{space}345{space}678,9", "en", "fr")


def test_en_to_fr_fails_with_german_separators() -> None:
    assert not pscore("Total 1,234.5 EUR", "Total 1.234,5 EUR", "en", "fr")


@pytest.mark.parametrize("output", ["Gesamt 1.234,6 EUR", "Gesamt 1.235,5 EUR", "Gesamt 1.234,55 EUR"])
def test_a_changed_digit_fails_to_de(output: str) -> None:
    assert not pscore("Total 1,234.5 EUR", output, "en", "de")


@pytest.mark.parametrize("space", [" ", NBSP, NNBSP])
def test_a_changed_digit_fails_to_fr(space: str) -> None:
    assert not pscore("Total 1,234.5 EUR", f"Total 1{space}234,6 EUR", "en", "fr")


def test_the_direction_of_the_pair_is_the_direction_of_the_item() -> None:
    assert pscore("Gesamt 1.234,5 EUR", "Total 1,234.5 EUR", "de", "en")
    assert not pscore("Gesamt 1.234,5 EUR", "Total 1.234,5 EUR", "de", "en")
    assert pscore(f"Total 1{NNBSP}234,5 EUR", "Total 1,234.5 EUR", "fr", "en")


def test_plain_numbers_pass_in_every_language_pair_of_the_study() -> None:
    for language in EU_LANGUAGES:
        if language != "en":
            assert pscore("Page 12 of 3405", "Seite 12 von 3405", "en", language)
            assert pscore("Seite 12 von 3405", "Page 12 of 3405", language, "en")


@pytest.mark.parametrize("language", sorted(set(EXPECTED) - {"en"}))
def test_a_decimal_number_round_trips_through_every_language(language: str) -> None:
    decimal, group_class = EXPECTED[language]
    group = GROUP_CHAR[group_class]
    written = f"1{group}234{group}567{decimal}25"
    assert pscore("Total 1,234,567.25 EUR", f"Total {written} EUR", "en", language)
    assert not pscore("Total 1,234,567.25 EUR", f"Total {written[:-1]}6 EUR", "en", language)
    assert pscore(f"Total {written} EUR", "Total 1,234,567.25 EUR", language, "en")


# ---------------------------------------------------------------- space grouping for every language


@pytest.mark.parametrize("space", [" ", NBSP, NNBSP])
def test_official_journal_space_grouping_in_the_source_is_accepted(space: str) -> None:
    source = f"EUR 1{space}000{space}000 total"
    assert pscore(source, "EUR 1.000.000 gesamt", "en", "de")
    assert pscore(source, f"EUR 1{space}000{space}000 total", "en", "fr")
    assert pscore(source, "EUR 1 000 000 gesamt", "en", "de")  # spaces in a language that groups with dots
    assert pscore(source, f"EUR 1{NBSP}000{NNBSP}000 total", "en", "pl")
    assert pscore(source, "EUR 1,000,000 total", "en", "ga")


def test_space_grouping_on_the_output_side_in_a_comma_language() -> None:
    assert pscore("EUR 1.000.000 gesamt", "EUR 1 000 000 total", "de", "en")
    assert pscore("EUR 1 000 000 total", "EUR 1 000 000 total", "en", "en")


def test_the_language_own_group_character_is_still_accepted() -> None:
    assert pscore("EUR 1 000 000 total", "EUR 1.000.000 gesamt", "en", "de")
    assert pscore("EUR 1 000 000 total", "EUR 1,000,000 total", "en", "ga")
    for language in ("es", "hr", "ro", "sl"):
        assert pscore("EUR 1 000 000 total", "EUR 1.000.000 total", "en", language)
        assert pscore("EUR 1 000 000 total", "EUR 1 000 000 total", "en", language)


def test_a_changed_digit_fails_with_space_grouping() -> None:
    assert not pscore("EUR 1 000 000 total", "EUR 1.000.001 gesamt", "en", "de")
    assert not pscore("EUR 1 000 000 total", "EUR 1 000 001 total", "en", "fr")


def test_12_345_and_12_346_differ() -> None:
    assert pscore("Count 12 345 items", "Anzahl 12.345 Elemente", "en", "de")
    assert pscore("Count 12 345 items", "Anzahl 12345 Elemente", "en", "de")
    assert not pscore("Count 12 345 items", "Anzahl 12.346 Elemente", "en", "de")
    assert not pscore("Count 12 345 items", "Anzahl 12 346 Elemente", "en", "de")


def test_decimals_stay_strict_with_space_grouping() -> None:
    assert pscore("EUR 1 234.5 total", "EUR 1 234,5 total", "en", "fr")
    assert not pscore("EUR 1 234.5 total", "EUR 1 234.5 total", "en", "fr")  # a dot is not a French decimal
    assert not pscore("EUR 1 234.5 total", "EUR 1 234,5 total", "en", "ga")  # a comma is not an Irish decimal
    assert not pscore(
        "EUR 1 234,5 total", "EUR 1 234,5 total", "en", "fr"
    )  # a comma is not an English decimal


def test_a_space_groups_only_one_to_three_digits_then_groups_of_exactly_three() -> None:
    def n_numbers(text: str) -> int:
        return score_item_protocol(
            "it", text, text, source_language="en", target_language="de"
        ).numbers.n_source

    assert n_numbers("x 12 345 y") == 1
    assert n_numbers("x 1 000 000 y") == 1
    assert n_numbers("x 1 2345 y") == 2  # two numbers: 1 and 2345
    assert n_numbers("x 2020 100 y") == 2  # four leading digits cannot start a grouped number
    assert n_numbers("x 12 34 y") == 2
    assert not pscore("x 1 2345 y", "x 12345 y", "en", "de")
    assert not pscore("x 1 2345 y", "x 12 345 y", "en", "de")


def test_known_ambiguity_two_numbers_written_as_12_345_read_as_one() -> None:
    """'12 345' written as two separate numbers is read as 12345. The rule's known limit."""
    assert pscore("rooms 12 345", "Zimmer 12345", "en", "de")


def test_a_grouped_number_cannot_start_inside_a_longer_digit_run_nor_end_inside_one() -> None:
    assert pscore("In 2020 100 people", "En 2020 et 100 personnes", "en", "fr")
    assert pscore("Code 1 0001 here", "Code 1 0001 ici", "en", "de")
    assert not pscore("Code 1 0001 here", "Code 1000 1 ici", "en", "de")  # 1 and 0001, not 1000 and 1
