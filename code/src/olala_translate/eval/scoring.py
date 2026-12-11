"""Metric scoring for the translation study (PROTOCOL.md section 5).

chrF++ is the primary gate: sacreBLEU ``CHRF(word_order=2)`` with every other setting at the sacreBLEU
default (character order 6, beta 2, case kept, whitespace excluded). spBLEU (BLEU with the ``flores200``
tokenizer) is descriptive only.

Every result carries the exact sacreBLEU signature string of the metric object that produced it.

Corpus score. The corpus-level chrF++ is the one sacreBLEU's ``corpus_score`` returns: n-gram match
statistics are summed over all items first and the F-score is taken once on the sums. It is not the mean
of item scores. ``chrfpp_statistics`` exposes the per-item statistics, which add up exactly, so that the
paired cluster bootstrap in ``stats.py`` can resample items without re-scoring text.

Private sacreBLEU API. ``CHRF._extract_corpus_statistics`` and ``CHRF._compute_score_from_stats`` are
private, but sacreBLEU's own significance module uses them for the same purpose. Tests compare this module
with the public ``corpus_score`` and ``sentence_score`` calls and with an independent slow implementation,
so a change in a new sacreBLEU release fails the tests instead of changing scores.

Input checks. Hypothesis and reference lists must be non-empty, equal in length and hold strings. A
reference that is empty or only whitespace is refused with its index. An empty hypothesis is legal and
scores 0 (PROTOCOL.md section 4: empty output counts as wrong, no item is dropped). Item identity
(that two systems were scored on the same item ids) is checked by the caller, not here.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

import numpy as np
from numpy.typing import NDArray
from sacrebleu.metrics.bleu import BLEU
from sacrebleu.metrics.chrf import CHRF

CHRFPP_WORD_ORDER = 2
_N_ORDERS = 6 + CHRFPP_WORD_ORDER  # character orders 1-6 plus word orders 1-2
N_STATISTICS = 3 * _N_ORDERS  # (hypothesis count, reference count, match count) per order


@dataclass(frozen=True)
class ChrfppScore:
    """Corpus-level chrF++ with the sacreBLEU signature that produced it."""

    score: float
    signature: str
    n_items: int


@dataclass(frozen=True)
class ChrfppItems:
    """Per-item chrF++ scores, in input order, with the sacreBLEU signature."""

    scores: tuple[float, ...]
    signature: str


@dataclass(frozen=True)
class ChrfppStatistics:
    """Per-item additive n-gram statistics, shape (n_items, 24), with the sacreBLEU signature."""

    stats: NDArray[np.float64] = field(repr=False, compare=False)
    signature: str


@dataclass(frozen=True)
class SpbleuScore:
    """Corpus-level spBLEU (descriptive only) with the sacreBLEU signature."""

    score: float
    signature: str
    n_items: int


def _validate(hypotheses: Sequence[str], references: Sequence[str]) -> None:
    if len(hypotheses) != len(references):
        raise ValueError(
            "hypotheses and references must have the same length, "
            f"got {len(hypotheses)} and {len(references)}"
        )
    if len(hypotheses) == 0:
        raise ValueError("hypotheses and references are empty: nothing to score")
    for i, hyp in enumerate(hypotheses):
        if not isinstance(hyp, str):
            raise ValueError(f"hypothesis {i} is not a string: {type(hyp).__name__}")
    for i, ref in enumerate(references):
        if not isinstance(ref, str):
            raise ValueError(f"reference {i} is not a string: {type(ref).__name__}")
        if not ref.strip():
            raise ValueError(f"reference {i} is empty: refusing to score an item without a reference")


def _chrfpp_metric() -> CHRF:
    return CHRF(word_order=CHRFPP_WORD_ORDER)


def _statistics(hypotheses: Sequence[str], references: Sequence[str]) -> tuple[NDArray[np.float64], str]:
    _validate(hypotheses, references)
    metric = _chrfpp_metric()
    rows = metric._extract_corpus_statistics(list(hypotheses), [list(references)])
    stats = np.asarray(rows, dtype=np.float64)
    return stats, str(metric.get_signature())


def chrfpp_statistics(hypotheses: Sequence[str], references: Sequence[str]) -> ChrfppStatistics:
    """Per-item n-gram statistics. Summing rows over any set of items and passing the sum to
    ``chrfpp_from_statistics`` gives the corpus chrF++ of that set of items."""
    stats, signature = _statistics(hypotheses, references)
    return ChrfppStatistics(stats=stats, signature=signature)


def chrfpp_from_statistics(summed: NDArray[np.float64]) -> float:
    """Corpus chrF++ from a vector of summed statistics of length 24."""
    vector = np.asarray(summed, dtype=np.float64)
    if vector.shape != (N_STATISTICS,):
        raise ValueError(f"summed statistics must have shape ({N_STATISTICS},), got {vector.shape}")
    return float(_chrfpp_metric()._compute_score_from_stats(vector.tolist()).score)


def chrfpp_corpus(hypotheses: Sequence[str], references: Sequence[str]) -> ChrfppScore:
    """Corpus-level chrF++ (statistics pooled over items, as sacreBLEU ``corpus_score``)."""
    stats, signature = _statistics(hypotheses, references)
    return ChrfppScore(
        score=chrfpp_from_statistics(stats.sum(axis=0)), signature=signature, n_items=len(hypotheses)
    )


def chrfpp_items(hypotheses: Sequence[str], references: Sequence[str]) -> ChrfppItems:
    """chrF++ of each item taken alone, in input order."""
    stats, signature = _statistics(hypotheses, references)
    scores = tuple(chrfpp_from_statistics(row) for row in stats)
    return ChrfppItems(scores=scores, signature=signature)


def spbleu_corpus(hypotheses: Sequence[str], references: Sequence[str]) -> SpbleuScore:
    """Corpus spBLEU: BLEU with the ``flores200`` SentencePiece tokenizer. Descriptive only.

    The tokenizer needs the ``sentencepiece`` package and downloads its model on first use. Both are
    reported as a RuntimeError that names the cause; nothing falls back to another tokenizer.
    """
    _validate(hypotheses, references)
    try:
        metric = BLEU(tokenize="flores200")
        score = metric.corpus_score(list(hypotheses), [list(references)])
    except Exception as exc:  # sacreBLEU raises ImportError, OSError, URLError depending on the cause
        raise RuntimeError(
            f"spBLEU unavailable: the flores200 tokenizer needs sentencepiece and its model file ({exc!r})"
        ) from exc
    return SpbleuScore(
        score=float(score.score), signature=str(metric.get_signature()), n_items=len(hypotheses)
    )
