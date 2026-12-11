"""Statistics for the translation study (PROTOCOL.md sections 2, 7 and 8).

Contents
--------
* ``paired_cluster_bootstrap`` and two wrappers: paired cluster bootstrap of the difference in a
  corpus-level metric between two systems scored on identical items.
* ``bootstrap_p_value``, ``holm_adjust``, ``holm_reject``: Holm step-down correction.
* ``Margin``, ``margin_from_sd``, ``smallest_visible_difference``: margins that cannot sit below noise.
* ``superiority``, ``non_inferiority`` and their ``*_family`` forms: the decision rules of section 2.

Bootstrap scheme (fixed, so that a slow reference can reproduce it)
-------------------------------------------------------------------
Items carry additive statistics (for chrF++, the n-gram counts of ``scoring.chrfpp_statistics``; for a
mean, the pair value and 1). A corpus metric is a function of the summed statistics. Clusters are indexed
in order of first appearance in ``clusters``. ``rng = numpy.random.default_rng(seed)``. For each of the
``n_resamples`` replicates, ``C`` cluster indices are drawn with ``rng.integers(0, C, size=C)``, every item
of each drawn cluster is included (a cluster drawn twice counts twice), and the replicate is
``metric(sum of A statistics) - metric(sum of B statistics)`` over those items. Both systems use the same
draw, so the resampling is paired. The seed has no default: the caller states it. Streams of
``default_rng`` are tied to the numpy version, which ``uv.lock`` pins.

The point difference is the metric on all items, not the mean of the replicates. The interval is the
percentile interval (numpy ``percentile``, linear interpolation) at ``100*(1-c)/2`` and
``100*(1+c)/2`` with ``c = 0.95``. A lower bound above 0 is one-sided 97.5% (PROTOCOL.md section 8).

Holm
----
``holm_adjust(p)`` returns step-down adjusted p-values: sort ascending, multiply the l-th smallest (l
from 1) by ``m - l + 1``, take the running maximum, clip at 1. A hypothesis is rejected at level ``alpha``
when its adjusted p-value is at most ``alpha``. For a family of bootstrap results the p-value of member i
is ``bootstrap_p_value(result_i, null_i)``, the one-sided bootstrap p-value of ``H0: difference <= null_i``
with the add-one correction ``(count(replicates <= null) + 1) / (n_resamples + 1)``. ``null`` is 0 for
superiority and minus the margin for non-inferiority. ``alpha`` defaults to 0.025, which is the one-sided
level that the protocol's 95% two-sided interval stands for.

The family functions return, for each member, the raw single-comparison decision (``passed``, from the
95% interval alone) and the Holm decision (``passed_after_holm``, the raw decision AND Holm rejects). Holm
can therefore only tighten the raw decision. Which of the two the report states is not fixed by the
protocol text (see the ambiguity list in the task report); both are returned and neither is chosen here.

Decision rules (PROTOCOL.md section 2)
---------------------------------------
* superiority: lower bound strictly above 0 AND point difference at least the margin.
* non-inferiority: lower bound strictly above minus the margin.

Both refuse an interval whose confidence is not 0.95.

Claim runs
----------
Seed ``PROTOCOL_BOOTSTRAP_SEED`` (20261123, PROTOCOL.md section 8) and 10,000 resamples. The seed stays a
required argument of the low-level functions. ``protocol_margin`` fixes the pooled margin at 2 SD.

Claim level (PROTOCOL.md sections 2, 7 and 8, protocol v1)
-----------------------------------------------------------
* Per-direction margin: ``direction_margin`` is ``max(2 * pooled SD, the direction's own seed-to-seed
  absolute difference)``. It refuses an SD or a difference that is not measured. The caller supplies one
  number per direction: the range (maximum minus minimum) of chrF++ in that direction across the pilot
  seeds of the winning pilot arm on the validation sets (PROTOCOL.md section 7).
* One direction over its gating sets (``combine_gating_sets``): the direction's p-value is the LARGER of its
  gating sets' one-sided p-values (null 0 for superiority, minus the direction margin for non-inferiority)
  and the raw interval rule must hold on EVERY gating set. Holm then runs over the members of a claim family
  with these direction p-values (``claim_decisions``). A member is one (direction, comparator) of one claim;
  the caller lists the gating sets, so a non-gating set (set B, xx to en) never reaches this module.
* COMET-22 veto (``comet_veto``): a direction is vetoed if and only if the upper bound of the 95% paired
  COMET-22 interval of the same comparison is below minus the veto margin. In a superiority family (C1, C2,
  C3b, C7b) the margin is 0 (the zero veto). In a non-inferiority family (C3a, C4, C7a) it is the COMET-22
  margin, 2 SD of the pilot seed noise of COMET-22, passed as ``comet_margin`` (G1 round 1, F07);
  ``claim_decisions`` refuses a non-inferiority family with a veto and no ``comet_margin``, and a
  superiority family with one. A direction with no COMET-22 result is never vetoed; ``claim_decisions``
  accepts that only for a direction that involves an uncovered language (``COMET22_UNCOVERED_LANGUAGES``,
  PROTOCOL.md section 5), and refuses a covered direction without a result. The veto applies in C1, C2,
  C3a, C3b, C4, C7a and C7b and not in C5 (PROTOCOL.md section 2): the caller sets ``comet_applies`` per
  family. It is not applied on set C in C7a and C7b (F44): the interval of that gating set is ``None``
  (one entry per gating set, ``None`` where COMET-22 is not scored). Recorded choices (the protocol does
  not fix them): a direction with several gating sets is vetoed when the interval of ANY of its scored
  gating sets lies entirely below minus the margin; a vetoed direction stays in the Holm family (the family
  size does not shrink). A vetoed direction has ``passed`` False and still reports its raw and Holm results.
* Format rule (``format_gate``, G1 round 1, F01): on a gating set that carries it (set C in C5a, C7a and
  C7b) the 95% paired interval of the item-level difference in gate pass (binary per item, model minus
  comparator) must have its lower bound above minus the format margin (``format_margin``, 2 SD of the pilot
  seed noise of the gate rate). It is the non-inferiority rule on that interval. It is a raw interval rule
  outside the Holm family, like the veto: it never enters a p-value and it can only remove a pass
  (``format_ok``; ``passed`` needs it). ``passed_after_holm`` does not include it.
* Holm families: C1, C2, C3a (non-inferiority, "at or above"), C3b (superiority, "above"), C4, C5 (C5a and
  C5b together), C7a, C7b.
"""

from __future__ import annotations

import dataclasses
import math
from collections.abc import Callable, Hashable, Mapping, Sequence
from dataclasses import dataclass, field
from typing import Literal

import numpy as np
from numpy.typing import NDArray

from olala_translate.eval import scoring

REQUIRED_CONFIDENCE = 0.95
DEFAULT_RESAMPLES = 10_000
DEFAULT_HOLM_ALPHA = 0.025  # one-sided level equal to the lower bound of a 95% two-sided interval
PROTOCOL_MARGIN_MULTIPLE = 2.0  # PROTOCOL.md section 8: superiority, non-inferiority and capability margins
PROTOCOL_BOOTSTRAP_SEED = 20261123  # PROTOCOL.md section 8: the seed of every claim run
VISIBLE_DIFFERENCE_SD_MULTIPLE = 2.0  # PROTOCOL.md section 7: "about two SD"
COMET22_UNCOVERED_LANGUAGES = ("mt",)  # PROTOCOL.md section 5: COMET-22 covers the 22 others, not Maltese

Metric = Callable[[NDArray[np.float64]], float]


# ----- paired cluster bootstrap -----


@dataclass(frozen=True)
class BootstrapResult:
    """Point difference (A minus B), percentile interval and the replicates behind it."""

    point: float
    lower: float
    upper: float
    confidence: float
    n_resamples: int
    seed: int
    n_items: int
    n_clusters: int
    replicates: NDArray[np.float64] = field(repr=False, compare=False)


def _as_statistics(name: str, array: NDArray[np.float64] | Sequence[Sequence[float]]) -> NDArray[np.float64]:
    out = np.asarray(array, dtype=np.float64)
    if out.ndim != 2:
        raise ValueError(f"{name} must be 2-dimensional (items by statistics), got {out.ndim} dimensions")
    if not np.all(np.isfinite(out)):
        raise ValueError(f"{name} contains values that are not finite")
    return out


def paired_cluster_bootstrap(
    stats_a: NDArray[np.float64],
    stats_b: NDArray[np.float64],
    clusters: Sequence[Hashable],
    metric: Metric,
    *,
    seed: int,
    n_resamples: int = DEFAULT_RESAMPLES,
    confidence: float = REQUIRED_CONFIDENCE,
) -> BootstrapResult:
    """Paired cluster bootstrap of ``metric(A) - metric(B)``.

    ``stats_a`` and ``stats_b`` have shape (n_items, k): additive per-item statistics of the two systems
    on identical items in identical order. ``clusters[i]`` is the cluster id of item i. ``metric`` maps the
    summed statistics (a vector of length k) to the corpus-level score.
    """
    a = _as_statistics("stats_a", stats_a)
    b = _as_statistics("stats_b", stats_b)
    if a.shape != b.shape:
        raise ValueError(f"stats_a and stats_b must have the same shape, got {a.shape} and {b.shape}")
    n_items = a.shape[0]
    if len(clusters) != n_items:
        raise ValueError(f"clusters has {len(clusters)} entries for {n_items} items")
    if n_resamples < 1:
        raise ValueError(f"n_resamples must be at least 1, got {n_resamples}")
    if not 0.0 < confidence < 1.0:
        raise ValueError(f"confidence must be strictly between 0 and 1, got {confidence}")

    index_of: dict[Hashable, int] = {}
    item_cluster = np.empty(n_items, dtype=np.int64)
    for i, cid in enumerate(clusters):
        item_cluster[i] = index_of.setdefault(cid, len(index_of))
    n_clusters = len(index_of)
    if n_clusters < 2:
        raise ValueError(f"the bootstrap needs at least 2 clusters, got {n_clusters}")

    sums_a = np.zeros((n_clusters, a.shape[1]))
    sums_b = np.zeros((n_clusters, b.shape[1]))
    np.add.at(sums_a, item_cluster, a)
    np.add.at(sums_b, item_cluster, b)

    point = metric(a.sum(axis=0)) - metric(b.sum(axis=0))
    rng = np.random.default_rng(seed)
    replicates = np.empty(n_resamples)
    for r in range(n_resamples):
        drawn = rng.integers(0, n_clusters, size=n_clusters)
        counts = np.bincount(drawn, minlength=n_clusters).astype(np.float64)
        replicates[r] = metric(counts @ sums_a) - metric(counts @ sums_b)

    tail = 100.0 * (1.0 - confidence) / 2.0
    lower, upper = np.percentile(replicates, [tail, 100.0 - tail])
    replicates.setflags(write=False)
    return BootstrapResult(
        point=float(point),
        lower=float(lower),
        upper=float(upper),
        confidence=confidence,
        n_resamples=n_resamples,
        seed=seed,
        n_items=n_items,
        n_clusters=n_clusters,
        replicates=replicates,
    )


def _mean_of_pairs(sums: NDArray[np.float64]) -> float:
    return float(sums[0] / sums[1])


def paired_cluster_bootstrap_mean(
    values_a: NDArray[np.float64] | Sequence[float],
    values_b: NDArray[np.float64] | Sequence[float],
    clusters: Sequence[Hashable],
    *,
    seed: int,
    n_resamples: int = DEFAULT_RESAMPLES,
    confidence: float = REQUIRED_CONFIDENCE,
) -> BootstrapResult:
    """Bootstrap of the difference of the mean item value (for metrics that are item means)."""
    va = np.asarray(values_a, dtype=np.float64)
    vb = np.asarray(values_b, dtype=np.float64)
    if va.shape != vb.shape or va.ndim != 1:
        raise ValueError(
            f"values_a and values_b must be 1-dimensional of the same shape, got {va.shape} and {vb.shape}"
        )
    ones = np.ones_like(va)
    return paired_cluster_bootstrap(
        np.column_stack([va, ones]),
        np.column_stack([vb, ones]),
        clusters,
        _mean_of_pairs,
        seed=seed,
        n_resamples=n_resamples,
        confidence=confidence,
    )


def paired_cluster_bootstrap_chrfpp(
    hypotheses_a: Sequence[str],
    hypotheses_b: Sequence[str],
    references: Sequence[str],
    clusters: Sequence[Hashable],
    *,
    seed: int,
    n_resamples: int = DEFAULT_RESAMPLES,
    confidence: float = REQUIRED_CONFIDENCE,
) -> BootstrapResult:
    """Bootstrap of the corpus chrF++ difference (A minus B) on identical items and references."""
    sa = scoring.chrfpp_statistics(hypotheses_a, references)
    sb = scoring.chrfpp_statistics(hypotheses_b, references)
    return paired_cluster_bootstrap(
        sa.stats,
        sb.stats,
        clusters,
        scoring.chrfpp_from_statistics,
        seed=seed,
        n_resamples=n_resamples,
        confidence=confidence,
    )


def bootstrap_p_value(result: BootstrapResult, null: float = 0.0) -> float:
    """One-sided bootstrap p-value of ``H0: difference <= null`` against ``difference > null``.

    ``(count(replicates <= null) + 1) / (n_resamples + 1)``: never 0, slightly conservative.
    """
    reps = result.replicates
    return float((np.count_nonzero(reps <= null) + 1) / (len(reps) + 1))


# ----- Holm -----


def _check_pvalues(pvalues: Sequence[float]) -> list[float]:
    values = [float(p) for p in pvalues]
    if not values:
        raise ValueError("p-value list is empty")
    for i, p in enumerate(values):
        if not (0.0 <= p <= 1.0):  # also false for nan
            raise ValueError(f"p-value {i} is not in [0, 1]: {p}")
    return values


def holm_adjust(pvalues: Sequence[float]) -> list[float]:
    """Holm step-down adjusted p-values, returned in the input order."""
    values = _check_pvalues(pvalues)
    m = len(values)
    order = sorted(range(m), key=lambda i: values[i])
    adjusted = [0.0] * m
    running = 0.0
    for rank, i in enumerate(order):  # rank 0 is the smallest p-value
        running = max(running, min(1.0, (m - rank) * values[i]))
        adjusted[i] = running
    return adjusted


def holm_reject(pvalues: Sequence[float], alpha: float = DEFAULT_HOLM_ALPHA) -> list[bool]:
    """True where the Holm-adjusted p-value is at most ``alpha``."""
    if not 0.0 < alpha < 1.0:
        raise ValueError(f"alpha must be strictly between 0 and 1, got {alpha}")
    return [adj <= alpha for adj in holm_adjust(pvalues)]


# ----- margins and noise -----


@dataclass(frozen=True)
class Margin:
    """A margin in metric points, tied to the measured run-to-run SD it was built from.

    Construction refuses an unmeasured SD and any margin below that SD (PROTOCOL.md section 8: "No margin
    is below measured noise"). The decision rules accept only this type, so a bare number cannot slip in.
    """

    value: float
    sd: float

    def __post_init__(self) -> None:
        if not (math.isfinite(self.sd) and self.sd > 0.0):
            raise ValueError(f"sd must be finite and positive (a measured run-to-run SD), got {self.sd}")
        if not math.isfinite(self.value):
            raise ValueError(f"margin value must be finite, got {self.value}")
        if self.value < self.sd:
            raise ValueError(f"margin {self.value} is below the measured noise SD {self.sd}: refused")

    @property
    def multiple(self) -> float:
        return self.value / self.sd


def margin_from_sd(sd: float, k: float) -> Margin:
    """Margin ``k * sd``. Refused when it falls below ``sd`` (k below 1) or when the SD is not measured."""
    if not math.isfinite(k):
        raise ValueError(f"k must be finite, got {k}")
    return Margin(value=k * sd, sd=sd)


def protocol_margin(sd: float) -> Margin:
    """The protocol margin: exactly ``PROTOCOL_MARGIN_MULTIPLE`` (2) times the measured SD."""
    return margin_from_sd(sd, PROTOCOL_MARGIN_MULTIPLE)


def smallest_visible_difference(sd: float, n_seeds: int) -> float:
    """About two SD over the square root of the number of seeds (PROTOCOL.md section 7)."""
    if not (math.isfinite(sd) and sd > 0.0):
        raise ValueError(f"sd must be finite and positive, got {sd}")
    if n_seeds < 1:
        raise ValueError(f"n_seeds must be at least 1, got {n_seeds}")
    return VISIBLE_DIFFERENCE_SD_MULTIPLE * sd / math.sqrt(n_seeds)


def direction_margin(pooled_sd: float, seed_difference: float) -> Margin:
    """Margin of one direction: ``max(2 * pooled SD, the direction's seed-to-seed range)``.

    PROTOCOL.md section 7: margins are applied per direction as the larger of the pooled margin and that
    direction's own range (maximum minus minimum) of chrF++ across the pilot seeds of the winning pilot arm
    on the validation sets. ``seed_difference`` is that one number for the direction. Refuses a pooled SD
    that is not measured and a difference that is missing, not finite or negative (an absolute difference
    cannot be negative).
    """
    pooled = protocol_margin(pooled_sd)
    if (
        isinstance(seed_difference, bool)
        or not isinstance(seed_difference, int | float)
        or not math.isfinite(seed_difference)
        or seed_difference < 0.0
    ):
        raise ValueError(
            "seed-to-seed difference must be a finite absolute difference of at least 0, "
            f"got {seed_difference!r}"
        )
    return Margin(value=max(pooled.value, float(seed_difference)), sd=pooled_sd)


def direction_margins(
    pooled_sd: float, directions: Sequence[str], seed_differences: Mapping[str, float]
) -> dict[str, Margin]:
    """``direction_margin`` for every listed direction; one without a measured difference is refused.

    Each seed difference is the range (maximum minus minimum) of chrF++ across the pilot seeds of the
    winning pilot arm on the validation sets.
    """
    if not directions:
        raise ValueError("direction list is empty")
    out: dict[str, Margin] = {}
    for direction in directions:
        if direction not in seed_differences:
            raise ValueError(f"no seed-to-seed difference for direction {direction!r}: margin not measured")
        out[direction] = direction_margin(pooled_sd, seed_differences[direction])
    return out


# ----- decision rules -----


@dataclass(frozen=True)
class DecisionResult:
    """Outcome of one protocol rule on one bootstrap result.

    ``passed`` is the single-comparison decision from the 95% interval. ``passed_after_holm`` and
    ``holm_adjusted_p`` are filled by the family functions only.
    """

    rule: Literal["superiority", "non_inferiority"]
    passed: bool
    lower_bound_ok: bool
    margin_ok: bool
    point: float
    lower: float
    margin: float
    confidence: float
    n_resamples: int
    holm_adjusted_p: float | None = None
    passed_after_holm: bool | None = None


def _check(result: BootstrapResult, margin: Margin) -> None:
    if not isinstance(margin, Margin):
        raise TypeError(
            f"margin must be a Margin (build it with margin_from_sd), got {type(margin).__name__}"
        )
    if result.confidence != REQUIRED_CONFIDENCE:
        raise ValueError(
            f"the decision rules are defined on the 95% interval, got confidence {result.confidence}"
        )


def superiority(result: BootstrapResult, margin: Margin) -> DecisionResult:
    """Lower bound strictly above 0 and point difference at least the margin."""
    _check(result, margin)
    lower_ok = result.lower > 0.0
    gap_ok = result.point >= margin.value
    return DecisionResult(
        rule="superiority",
        passed=lower_ok and gap_ok,
        lower_bound_ok=lower_ok,
        margin_ok=gap_ok,
        point=result.point,
        lower=result.lower,
        margin=margin.value,
        confidence=result.confidence,
        n_resamples=result.n_resamples,
    )


def non_inferiority(result: BootstrapResult, margin: Margin) -> DecisionResult:
    """Lower bound strictly above minus the margin. The point difference does not enter."""
    _check(result, margin)
    lower_ok = result.lower > -margin.value
    return DecisionResult(
        rule="non_inferiority",
        passed=lower_ok,
        lower_bound_ok=lower_ok,
        margin_ok=True,
        point=result.point,
        lower=result.lower,
        margin=margin.value,
        confidence=result.confidence,
        n_resamples=result.n_resamples,
    )


def _with_holm(
    decisions: list[DecisionResult], results: Sequence[BootstrapResult], nulls: list[float], alpha: float
) -> list[DecisionResult]:
    adjusted = holm_adjust([bootstrap_p_value(r, n) for r, n in zip(results, nulls, strict=True)])
    holm_ok = [adj <= alpha for adj in adjusted]
    return [
        dataclasses.replace(d, holm_adjusted_p=adj, passed_after_holm=d.passed and ok)
        for d, adj, ok in zip(decisions, adjusted, holm_ok, strict=True)
    ]


def superiority_family(
    results: Sequence[BootstrapResult], margin: Margin, alpha: float = DEFAULT_HOLM_ALPHA
) -> list[DecisionResult]:
    """Superiority for every member of a claim family, with Holm over the family (null: difference <= 0)."""
    if not 0.0 < alpha < 1.0:
        raise ValueError(f"alpha must be strictly between 0 and 1, got {alpha}")
    decisions = [superiority(r, margin) for r in results]
    return _with_holm(decisions, results, [0.0] * len(results), alpha)


def non_inferiority_family(
    results: Sequence[BootstrapResult], margin: Margin, alpha: float = DEFAULT_HOLM_ALPHA
) -> list[DecisionResult]:
    """Non-inferiority for every member of a family, with Holm over it (null: difference <= -margin)."""
    if not 0.0 < alpha < 1.0:
        raise ValueError(f"alpha must be strictly between 0 and 1, got {alpha}")
    decisions = [non_inferiority(r, margin) for r in results]
    return _with_holm(decisions, results, [-margin.value] * len(results), alpha)


# ----- claim level: directions over gating sets, COMET-22 veto, Holm over directions -----


def veto_from_upper_bound(upper: float, margin: float = 0.0) -> bool:
    """The COMET-22 veto rule on an upper bound: vetoed if and only if it is strictly below minus ``margin``.

    ``margin`` is 0 in a superiority family (the zero veto) and the COMET-22 margin in a non-inferiority
    family. A negative margin is refused.
    """
    if not margin >= 0.0:
        raise ValueError(f"the veto margin must be 0 or more, got {margin}")
    return upper < -margin


def comet_veto(interval: BootstrapResult | None, margin: Margin | None = None) -> bool:
    """COMET-22 veto of one comparison: its 95% paired interval lies entirely below minus the margin.

    With no margin this is the zero veto (upper bound below 0). ``None`` stands for "no COMET-22 result"
    (Maltese, not covered, or a set where COMET-22 is not scored) and is never a veto.
    """
    if interval is None:
        return False
    if interval.confidence != REQUIRED_CONFIDENCE:
        raise ValueError(
            f"the COMET-22 veto is defined on the 95% interval, got confidence {interval.confidence}"
        )
    if margin is None:
        return veto_from_upper_bound(interval.upper)
    _require_margin(margin)
    return veto_from_upper_bound(interval.upper, margin.value)


def _require_margin(margin: object) -> None:
    if not isinstance(margin, Margin):
        raise TypeError(
            f"margin must be a Margin (build it with protocol_margin), got {type(margin).__name__}"
        )


@dataclass(frozen=True)
class DirectionDecision:
    """One direction (one member of a Holm family) over its gating sets.

    ``p_value`` is the larger of the set p-values, ``passed_raw`` the raw rule on every gating set.
    ``format_decisions`` holds, per gating set, the non-inferiority decision on the gate-pass difference or
    None where the set carries no format rule; ``format_ok`` is True when none fails.
    ``holm_adjusted_p``, ``passed_after_holm`` (raw on every set AND Holm rejects) and ``passed``
    (``passed_after_holm`` AND no COMET-22 veto AND ``format_ok``) are filled by ``claim_decisions``.
    """

    direction: str
    rule: Literal["superiority", "non_inferiority"]
    set_decisions: tuple[DecisionResult, ...]
    p_value: float
    passed_raw: bool
    comet_veto: bool
    holm_adjusted_p: float | None = None
    passed_after_holm: bool | None = None
    passed: bool | None = None
    format_ok: bool = True
    format_decisions: tuple[DecisionResult | None, ...] = ()


def combine_gating_sets(
    rule: Literal["superiority", "non_inferiority"],
    results: Sequence[BootstrapResult],
    margin: Margin,
    *,
    direction: str,
    comet: Sequence[BootstrapResult | None] | None = None,
    comet_margin: Margin | None = None,
    format_gate: Sequence[BootstrapResult | None] | None = None,
    format_margin: Margin | None = None,
) -> DirectionDecision:
    """Combine the per-set results of one direction into one decision (before Holm).

    ``results`` holds one bootstrap result per gating set. The p-value is the larger of the set p-values
    and the raw rule must hold on every set. ``comet`` holds the COMET-22 interval of each set (same order;
    None where COMET-22 is not scored on that set) or None; the direction is vetoed if any of them lies
    entirely below minus ``comet_margin`` (below 0 in a superiority family, where ``comet_margin`` must be
    None; in a non-inferiority family it is required when ``comet`` is given). ``format_gate`` holds the
    paired interval of the gate-pass difference of each set (None where the set carries no format rule);
    each must have its lower bound above minus ``format_margin``.
    """
    if rule not in ("superiority", "non_inferiority"):
        raise ValueError(f"unknown rule {rule!r}: expected 'superiority' or 'non_inferiority'")
    if not results:
        raise ValueError(f"direction {direction!r}: no gating set result")
    if rule == "superiority" and comet_margin is not None:
        raise ValueError(
            f"direction {direction!r}: a superiority family has the zero veto; a COMET-22 margin is refused"
        )
    if rule == "non_inferiority" and comet is not None and comet_margin is None:
        raise ValueError(
            f"direction {direction!r}: a non-inferiority family needs the COMET-22 margin for its veto"
        )
    decide = superiority if rule == "superiority" else non_inferiority
    null = 0.0 if rule == "superiority" else -margin.value
    decisions = tuple(decide(r, margin) for r in results)
    p_value = max(bootstrap_p_value(r, null) for r in results)
    vetoed = any(comet_veto(c, comet_margin) for c in comet) if comet is not None else False
    format_decisions: tuple[DecisionResult | None, ...] = ()
    if format_gate is not None:
        if format_margin is None:
            raise ValueError(f"direction {direction!r}: the format rule needs the format margin")
        format_decisions = tuple(
            None if g is None else non_inferiority(g, format_margin) for g in format_gate
        )
    return DirectionDecision(
        direction=direction,
        rule=rule,
        set_decisions=decisions,
        p_value=p_value,
        passed_raw=all(d.passed for d in decisions),
        comet_veto=vetoed,
        format_ok=all(d.passed for d in format_decisions if d is not None),
        format_decisions=format_decisions,
    )


@dataclass(frozen=True)
class DirectionResults:
    """The input of one family member: its direction, one result per gating set, and its COMET-22 intervals.

    ``comet`` is None where COMET-22 has no result for the direction (Maltese, not covered); otherwise it
    has one entry per gating set, None on a set where COMET-22 is not scored (set C in C7a and C7b).
    ``format_gate`` is None for a direction with no format rule; otherwise one entry per gating set, None
    on a set that carries no format rule: the paired interval of the item-level gate-pass difference.
    """

    direction: str
    results: tuple[BootstrapResult, ...]
    comet: tuple[BootstrapResult | None, ...] | None = None
    format_gate: tuple[BootstrapResult | None, ...] | None = None


def _check_comet_input(member: DirectionResults, comet_applies: bool) -> None:
    covered = not any(lang in COMET22_UNCOVERED_LANGUAGES for lang in member.direction.split("-"))
    if not comet_applies:
        if member.comet is not None:
            raise ValueError(
                f"direction {member.direction!r}: COMET-22 results given to a family with no veto rule"
            )
    elif member.comet is None:
        if covered:
            raise ValueError(
                f"direction {member.direction!r}: COMET-22 result missing for a covered direction"
            )
    elif not covered:
        raise ValueError(
            f"direction {member.direction!r}: COMET-22 does not cover this language (PROTOCOL section 5)"
        )
    elif len(member.comet) != len(member.results):
        raise ValueError(
            f"direction {member.direction!r}: COMET-22 needs one interval per gating set, got "
            f"{len(member.comet)} for {len(member.results)}"
        )
    elif all(c is None for c in member.comet):
        raise ValueError(f"direction {member.direction!r}: COMET-22 has no interval on any gating set")


def _check_format_input(member: DirectionResults) -> None:
    if member.format_gate is None:
        return
    if len(member.format_gate) != len(member.results):
        raise ValueError(
            f"direction {member.direction!r}: the format rule needs one entry per gating set, got "
            f"{len(member.format_gate)} for {len(member.results)}"
        )
    if all(g is None for g in member.format_gate):
        raise ValueError(f"direction {member.direction!r}: the format rule has no interval on any gating set")


def claim_decisions(
    rule: Literal["superiority", "non_inferiority"],
    members: Sequence[DirectionResults],
    measured_sd: float,
    seed_differences: Mapping[str, float],
    comet_applies: bool,
    *,
    comet_margin: Margin | None = None,
    format_margin: Margin | None = None,
) -> list[DirectionDecision]:
    """Claim-level decisions for one Holm family (C1, C2, C3a, C3b, C4, C5, C7a or C7b).

    The pooled margin is 2 SD of ``measured_sd``; each member's margin is ``direction_margin`` with the
    seed difference of its direction (the caller cannot pass another multiple). A member's p-value is
    the larger of its gating sets' p-values, its raw rule must hold on every gating set, and Holm runs over
    the members at the default one-sided alpha. A member passes only where ``passed`` is True
    (PROTOCOL.md section 8: raw rule AND Holm, no COMET-22 veto where ``comet_applies`` and, where a member
    carries ``format_gate``, the format rule). The veto margin is ``comet_margin`` in a non-inferiority
    family with a veto (required) and 0 in a superiority family (``comet_margin`` refused). ``format_margin``
    is required exactly when a member carries ``format_gate``. Claim runs use
    ``PROTOCOL_BOOTSTRAP_SEED`` and ``DEFAULT_RESAMPLES`` when they build the bootstrap results; this function
    does not check that. The result list follows the order of ``members``.
    """
    if rule not in ("superiority", "non_inferiority"):
        raise ValueError(f"unknown rule {rule!r}: expected 'superiority' or 'non_inferiority'")
    margins = direction_margins(measured_sd, [m.direction for m in members], seed_differences)
    if comet_margin is not None and not (comet_applies and rule == "non_inferiority"):
        raise ValueError(
            "a COMET-22 margin belongs to a non-inferiority family with a veto only "
            f"(rule {rule!r}, veto applies: {comet_applies})"
        )
    if comet_applies and rule == "non_inferiority" and comet_margin is None:
        raise ValueError("a non-inferiority family with a COMET-22 veto needs the COMET-22 margin")
    if (format_margin is None) == any(m.format_gate is not None for m in members):
        raise ValueError(
            "the format margin is required when a member carries the format rule, and refused otherwise"
        )
    combined: list[DirectionDecision] = []
    for member in members:
        _check_comet_input(member, comet_applies)
        _check_format_input(member)
        combined.append(
            combine_gating_sets(
                rule,
                member.results,
                margins[member.direction],
                direction=member.direction,
                comet=member.comet,
                comet_margin=comet_margin,
                format_gate=member.format_gate,
                format_margin=format_margin,
            )
        )
    adjusted = holm_adjust([d.p_value for d in combined])
    return [
        dataclasses.replace(
            d,
            holm_adjusted_p=adj,
            passed_after_holm=d.passed_raw and adj <= DEFAULT_HOLM_ALPHA,
            passed=d.passed_raw and adj <= DEFAULT_HOLM_ALPHA and not d.comet_veto and d.format_ok,
        )
        for d, adj in zip(combined, adjusted, strict=True)
    ]
