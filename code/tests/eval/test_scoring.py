"""Known-answer tests for olala_translate.eval.scoring (PROTOCOL sections 5 and 11)."""

from __future__ import annotations

import random
import re
from collections import Counter

import numpy as np
import pytest
import sacrebleu
from sacrebleu.metrics.bleu import BLEU
from sacrebleu.metrics.chrf import CHRF

from olala_translate.eval import scoring

PUNCTS = set("!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~")


def make_corpus(n: int, seed: int = 0) -> list[str]:
    """Synthetic sentences over a wide alphabet so that two different sentences share few n-grams."""
    rng = random.Random(seed)
    alphabet = [chr(c) for c in range(0x4E00, 0x4E00 + 400)]
    sentences = []
    for _ in range(n):
        words = ["".join(rng.choices(alphabet, k=rng.randint(2, 6))) for _ in range(rng.randint(5, 9))]
        sentences.append(" ".join(words))
    return sentences


def corrupt(sentences: list[str], keep: float, seed: int) -> list[str]:
    """Keep each word with probability `keep`, replace the others with a disjoint token."""
    rng = random.Random(seed)
    out = []
    for s in sentences:
        words = [w if rng.random() < keep else "#" + w[::-1] + "#" for w in s.split()]
        out.append(" ".join(words))
    return out


# ----- slow reference, written from Popovic 2017 (chrF++: char 1-6 plus word 1-2, beta 2) -----


def _slow_word_tokens(sentence: str) -> list[str]:
    tokens: list[str] = []
    for w in sentence.split():
        if len(w) == 1:
            tokens.append(w)
        elif w[-1] in PUNCTS:
            tokens += [w[:-1], w[-1]]
        elif w[0] in PUNCTS:
            tokens += [w[0], w[1:]]
        else:
            tokens.append(w)
    return tokens


def _slow_ngrams(seq: str | list[str], n: int) -> Counter[object]:
    return Counter(
        tuple(seq[i : i + n]) if isinstance(seq, list) else seq[i : i + n] for i in range(len(seq) - n + 1)
    )


def slow_chrfpp_corpus(hyps: list[str], refs: list[str]) -> float:
    tot = np.zeros((8, 3))
    for hyp, ref in zip(hyps, refs, strict=True):
        h_chars, r_chars = re.sub(r"\s", "", hyp), re.sub(r"\s", "", ref)
        h_words, r_words = _slow_word_tokens(hyp), _slow_word_tokens(ref)
        for order in range(8):
            if order < 6:
                h_ng, r_ng = _slow_ngrams(h_chars, order + 1), _slow_ngrams(r_chars, order + 1)
            else:
                h_ng, r_ng = _slow_ngrams(h_words, order - 5), _slow_ngrams(r_words, order - 5)
            match = sum(min(c, r_ng[g]) for g, c in h_ng.items())
            tot[order] += [sum(h_ng.values()) if r_ng else 0, sum(r_ng.values()), match]
    precs, recs = [], []
    for n_hyp, n_ref, n_match in tot:
        if n_hyp > 0 and n_ref > 0:
            precs.append(n_match / n_hyp)
            recs.append(n_match / n_ref)
    if not precs:
        return 0.0
    p, r = sum(precs) / len(precs), sum(recs) / len(recs)
    if p + r == 0:
        return 0.0
    return float(100 * 5 * p * r / (4 * p + r))


# ----- tests -----


def test_identical_outputs_score_100() -> None:
    refs = make_corpus(40)
    result = scoring.chrfpp_corpus(refs, refs)
    assert result.score == pytest.approx(100.0)
    items = scoring.chrfpp_items(refs, refs)
    assert all(s == pytest.approx(100.0) for s in items.scores)


def test_shuffled_outputs_score_near_zero() -> None:
    refs = make_corpus(60)
    shuffled = refs[1:] + refs[:1]
    result = scoring.chrfpp_corpus(shuffled, refs)
    assert result.score < 5.0


def test_disjoint_characters_score_exactly_zero() -> None:
    result = scoring.chrfpp_corpus(["zzzz zzzz"], ["aaaa aaaa"])
    assert result.score == 0.0


def test_case_is_kept_not_folded() -> None:
    assert scoring.chrfpp_corpus(["ABC DEF"], ["abc def"]).score < 50.0


def test_empty_hypothesis_counts_as_wrong_not_dropped() -> None:
    refs = make_corpus(5)
    hyps = list(refs)
    hyps[2] = ""
    items = scoring.chrfpp_items(hyps, refs)
    assert len(items.scores) == 5
    assert items.scores[2] == 0.0
    assert scoring.chrfpp_corpus(hyps, refs).score < 100.0


def test_signature_is_recorded_and_says_chrfpp() -> None:
    refs = make_corpus(3)
    sig = scoring.chrfpp_corpus(refs, refs).signature
    assert "nw:2" in sig
    assert "nc:6" in sig
    assert "nrefs:1" in sig
    assert "case:mixed" in sig
    assert f"version:{sacrebleu.__version__}" in sig
    assert scoring.chrfpp_items(refs, refs).signature == sig
    assert scoring.chrfpp_statistics(refs, refs).signature == sig


def test_matches_sacrebleu_public_api() -> None:
    refs = make_corpus(30, seed=1)
    hyps = corrupt(refs, keep=0.6, seed=2)
    oracle = CHRF(word_order=2)
    expected = oracle.corpus_score(hyps, [refs]).score
    assert scoring.chrfpp_corpus(hyps, refs).score == pytest.approx(expected, abs=1e-9)
    per_item = scoring.chrfpp_items(hyps, refs).scores
    for h, r, got in zip(hyps, refs, per_item, strict=True):
        assert got == pytest.approx(CHRF(word_order=2).sentence_score(h, [r]).score, abs=1e-9)


def test_matches_slow_reference_from_the_paper() -> None:
    refs = make_corpus(25, seed=3)
    hyps = corrupt(refs, keep=0.5, seed=4)
    # include punctuation handling and a short word
    refs += ["Hello, world (again) a b.", "Der Hund, der bellt."]
    hyps += ["Hello world (again) a b", "Der Hund der bellt!"]
    assert scoring.chrfpp_corpus(hyps, refs).score == pytest.approx(slow_chrfpp_corpus(hyps, refs), abs=1e-9)


def test_corpus_score_is_not_the_mean_of_item_scores() -> None:
    """The corpus score pools n-gram statistics (sacreBLEU corpus_score), it does not average items."""
    refs = ["a" * 40, "b c"]
    hyps = ["a" * 40, "x y"]
    corpus = scoring.chrfpp_corpus(hyps, refs).score
    mean_items = float(np.mean(scoring.chrfpp_items(hyps, refs).scores))
    assert abs(corpus - mean_items) > 1.0


def test_statistics_sum_reproduces_corpus_score() -> None:
    refs = make_corpus(20, seed=5)
    hyps = corrupt(refs, keep=0.7, seed=6)
    stats = scoring.chrfpp_statistics(hyps, refs)
    assert stats.stats.shape == (20, 24)
    assert scoring.chrfpp_from_statistics(stats.stats.sum(axis=0)) == pytest.approx(
        scoring.chrfpp_corpus(hyps, refs).score, abs=1e-9
    )
    # a subset of items scores like a corpus made of those items
    subset = [1, 4, 4, 9]
    sub_score = scoring.chrfpp_from_statistics(stats.stats[subset].sum(axis=0))
    expected = scoring.chrfpp_corpus([hyps[i] for i in subset], [refs[i] for i in subset]).score
    assert sub_score == pytest.approx(expected, abs=1e-9)


def test_from_statistics_refuses_wrong_length() -> None:
    with pytest.raises(ValueError, match="24"):
        scoring.chrfpp_from_statistics(np.zeros(5))


@pytest.mark.parametrize(
    ("hyps", "refs", "needle"),
    [
        (["a"], ["a", "b"], "same length"),
        ([], [], "empty"),
        (["a", "b"], ["a", ""], "reference 1"),
        (["a", "b"], ["a", "   "], "reference 1"),
        (["a", 3], ["a", "b"], "hypothesis 1"),
        (["a", "b"], ["a", 3], "reference 1"),
    ],
)
def test_refuses_broken_inputs_and_names_the_item(hyps: list[str], refs: list[str], needle: str) -> None:
    for fn in (scoring.chrfpp_corpus, scoring.chrfpp_items, scoring.chrfpp_statistics, scoring.spbleu_corpus):
        with pytest.raises(ValueError, match=needle):
            fn(hyps, refs)


def test_scoring_is_deterministic() -> None:
    refs = make_corpus(15, seed=7)
    hyps = corrupt(refs, keep=0.4, seed=8)
    assert scoring.chrfpp_corpus(hyps, refs) == scoring.chrfpp_corpus(hyps, refs)
    a, b = scoring.chrfpp_statistics(hyps, refs), scoring.chrfpp_statistics(hyps, refs)
    assert a.stats.tobytes() == b.stats.tobytes()


# ----- spBLEU: the flores200 tokenizer needs sentencepiece and a model download, so the wiring is tested
# with a stand-in and the real tokenizer only when it is available offline -----


def test_spbleu_asks_sacrebleu_for_the_flores200_tokenizer(monkeypatch: pytest.MonkeyPatch) -> None:
    seen: dict[str, object] = {}

    def fake_bleu(**kwargs: object) -> BLEU:
        seen.update(kwargs)
        return BLEU(tokenize="13a")

    monkeypatch.setattr(scoring, "BLEU", fake_bleu)
    refs = make_corpus(10, seed=9)
    result = scoring.spbleu_corpus(refs, refs)
    assert seen["tokenize"] == "flores200"
    assert result.score == pytest.approx(100.0)
    assert "tok:" in result.signature
    assert f"version:{sacrebleu.__version__}" in result.signature


def test_spbleu_reports_missing_tokenizer_dependency(monkeypatch: pytest.MonkeyPatch) -> None:
    def failing_bleu(**kwargs: object) -> BLEU:
        raise ImportError("no sentencepiece")

    monkeypatch.setattr(scoring, "BLEU", failing_bleu)
    with pytest.raises(RuntimeError, match="sentencepiece"):
        scoring.spbleu_corpus(["a b"], ["a b"])


def test_spbleu_real_tokenizer_when_available() -> None:
    pytest.importorskip("sentencepiece")
    try:
        result = scoring.spbleu_corpus(["the cat sat on the mat"], ["the cat sat on the mat"])
    except RuntimeError as exc:  # model file not downloadable offline
        pytest.skip(str(exc))
    assert result.score == pytest.approx(100.0)
    assert "flores200" in result.signature
