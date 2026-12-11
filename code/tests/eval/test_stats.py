"""Known-answer tests for olala_translate.eval.stats (PROTOCOL sections 2, 7 and 8)."""

from __future__ import annotations

import math

import numpy as np
import pytest
from numpy.typing import NDArray
from sacrebleu.metrics.chrf import CHRF

from olala_translate.eval import scoring, stats
from olala_translate.eval.stats import BootstrapResult, Margin

# ----- helpers -----


def mean_metric(sums: NDArray[np.float64]) -> float:
    return float(sums[0] / sums[1])


def make_result(replicates: list[float] | NDArray[np.float64], point: float | None = None) -> BootstrapResult:
    reps = np.asarray(replicates, dtype=np.float64)
    lo, hi = np.percentile(reps, [2.5, 97.5])
    return BootstrapResult(
        point=float(np.median(reps)) if point is None else point,
        lower=float(lo),
        upper=float(hi),
        confidence=0.95,
        n_resamples=len(reps),
        seed=0,
        n_items=len(reps),
        n_clusters=len(reps),
        replicates=reps,
    )


def bare_result(point: float, lower: float, confidence: float = 0.95) -> BootstrapResult:
    """A result with chosen point and lower bound, for the decision-rule boundary tests."""
    return BootstrapResult(
        point=point,
        lower=lower,
        upper=point + 10.0,
        confidence=confidence,
        n_resamples=10_000,
        seed=0,
        n_items=100,
        n_clusters=10,
        replicates=np.zeros(1),
    )


def with_p_below_null(count_below: int, n: int = 1000) -> NDArray[np.float64]:
    """Replicates in which `count_below` are at or below 0 and the rest are well above."""
    return np.concatenate([np.full(count_below, -1.0), np.linspace(1.0, 5.0, n - count_below)])


def paired_values(
    rng: np.random.Generator,
    n_clusters: int,
    per_cluster: int,
    delta: float,
    cluster_sd: float,
    item_sd: float,
) -> tuple[NDArray[np.float64], NDArray[np.float64], list[int]]:
    """Two systems on the same items; the true mean difference is `delta`; the difference carries a
    cluster effect of SD `cluster_sd` and an item effect of SD `item_sd`."""
    n = n_clusters * per_cluster
    clusters = [i // per_cluster for i in range(n)]
    cluster_effect = np.repeat(rng.normal(0.0, cluster_sd, n_clusters), per_cluster)
    base = rng.normal(50.0, 5.0, n)
    a = base + delta + cluster_effect + rng.normal(0.0, item_sd, n)
    b = base
    return a, b, clusters


# ----- bootstrap: recovery, coverage, clustering -----


def test_planted_gap_is_recovered_with_an_interval_containing_it() -> None:
    rng = np.random.default_rng(1)
    a, b, clusters = paired_values(rng, n_clusters=60, per_cluster=5, delta=3.0, cluster_sd=0.5, item_sd=1.0)
    res = stats.paired_cluster_bootstrap_mean(a, b, clusters, seed=11)
    assert res.point == pytest.approx(float(a.mean() - b.mean()))
    assert abs(res.point - 3.0) < 0.5
    assert res.lower < 3.0 < res.upper
    assert res.lower <= res.point <= res.upper
    assert res.n_resamples == 10_000
    assert res.confidence == 0.95
    assert res.n_clusters == 60
    assert res.n_items == 300
    assert res.seed == 11


def test_identical_systems_give_a_degenerate_zero_interval() -> None:
    """Pairing: both systems are resampled with the same draw, so identical systems differ by 0 always."""
    rng = np.random.default_rng(2)
    values = rng.normal(size=40)
    res = stats.paired_cluster_bootstrap_mean(values, values, list(range(40)), seed=1, n_resamples=200)
    assert res.point == 0.0
    assert res.lower == 0.0
    assert res.upper == 0.0
    assert np.all(res.replicates == 0.0)


def test_bootstrap_is_deterministic_and_seed_dependent() -> None:
    rng = np.random.default_rng(3)
    a, b, clusters = paired_values(rng, 20, 3, 1.0, 0.5, 1.0)
    r1 = stats.paired_cluster_bootstrap_mean(a, b, clusters, seed=5, n_resamples=300)
    r2 = stats.paired_cluster_bootstrap_mean(a, b, clusters, seed=5, n_resamples=300)
    r3 = stats.paired_cluster_bootstrap_mean(a, b, clusters, seed=6, n_resamples=300)
    assert r1.replicates.tobytes() == r2.replicates.tobytes()
    assert (r1.lower, r1.upper) == (r2.lower, r2.upper)
    assert r1.replicates.tobytes() != r3.replicates.tobytes()


def test_seed_is_required_not_defaulted() -> None:
    a = np.arange(10.0)
    with pytest.raises(TypeError):
        stats.paired_cluster_bootstrap_mean(a, a, list(range(10)))  # type: ignore[call-arg]


def test_default_number_of_resamples_is_10000() -> None:
    a = np.arange(10.0)
    res = stats.paired_cluster_bootstrap_mean(a, a * 0.5, list(range(10)), seed=1)
    assert res.n_resamples == 10_000
    assert len(res.replicates) == 10_000


def test_interval_covers_a_known_difference_at_about_the_nominal_rate() -> None:
    rng = np.random.default_rng(2024)
    true_delta = 0.5
    n_rep = 300
    covered = 0
    for rep in range(n_rep):
        a, b, clusters = paired_values(rng, 40, 4, true_delta, cluster_sd=1.0, item_sd=1.0)
        res = stats.paired_cluster_bootstrap_mean(a, b, clusters, seed=rep, n_resamples=400)
        covered += res.lower <= true_delta <= res.upper
    rate = covered / n_rep
    # nominal 0.95; the percentile bootstrap on 40 clusters runs slightly low, 300 repetitions give SE 0.013
    assert 0.91 <= rate <= 0.99, rate


def test_clustering_widens_the_interval_when_items_in_a_cluster_move_together() -> None:
    rng = np.random.default_rng(4)
    a, b, clusters = paired_values(rng, n_clusters=20, per_cluster=10, delta=1.0, cluster_sd=1.0, item_sd=0.3)
    clustered = stats.paired_cluster_bootstrap_mean(a, b, clusters, seed=1, n_resamples=2000)
    item_level = stats.paired_cluster_bootstrap_mean(a, b, list(range(len(a))), seed=1, n_resamples=2000)
    width_c = clustered.upper - clustered.lower
    width_i = item_level.upper - item_level.lower
    assert width_c > 2.0 * width_i
    assert clustered.point == item_level.point


def test_clustering_does_not_widen_the_interval_when_clusters_carry_no_effect() -> None:
    rng = np.random.default_rng(5)
    a, b, clusters = paired_values(rng, n_clusters=40, per_cluster=10, delta=1.0, cluster_sd=0.0, item_sd=1.0)
    clustered = stats.paired_cluster_bootstrap_mean(a, b, clusters, seed=1, n_resamples=2000)
    item_level = stats.paired_cluster_bootstrap_mean(a, b, list(range(len(a))), seed=1, n_resamples=2000)
    ratio = (clustered.upper - clustered.lower) / (item_level.upper - item_level.lower)
    assert 0.7 < ratio < 1.4


def test_cluster_ids_may_be_any_hashable_and_order_does_not_matter() -> None:
    rng = np.random.default_rng(6)
    a, b, clusters = paired_values(rng, 12, 3, 1.0, 0.5, 0.5)
    names = [f"act-{c}" for c in clusters]
    r_int = stats.paired_cluster_bootstrap_mean(a, b, clusters, seed=3, n_resamples=100)
    r_str = stats.paired_cluster_bootstrap_mean(a, b, names, seed=3, n_resamples=100)
    assert r_int.replicates.tobytes() == r_str.replicates.tobytes()


def test_fast_bootstrap_matches_the_slow_reference_on_chrfpp() -> None:
    """Slow reference: per replicate, draw clusters with the documented scheme, rebuild the corpus from the
    chosen items and call sacreBLEU's public corpus_score for both systems."""
    rng = np.random.default_rng(7)
    alphabet = [chr(c) for c in range(0x4E00, 0x4E00 + 60)]
    refs = [" ".join("".join(rng.choice(alphabet, 4)) for _ in range(6)) for _ in range(12)]

    def damage(keep: float) -> list[str]:
        return [" ".join(w if rng.random() < keep else "#" + w for w in s.split()) for s in refs]

    hyps_a, hyps_b = damage(0.8), damage(0.4)
    clusters = [i // 3 for i in range(12)]  # four clusters of three items, first-seen order 0..3
    res = stats.paired_cluster_bootstrap_chrfpp(hyps_a, hyps_b, refs, clusters, seed=99, n_resamples=40)

    slow_rng = np.random.default_rng(99)
    expected = []
    for _ in range(40):
        chosen = slow_rng.integers(0, 4, size=4)
        items = [i for c in chosen for i in range(12) if clusters[i] == c]
        r = [refs[i] for i in items]
        sa = CHRF(word_order=2).corpus_score([hyps_a[i] for i in items], [r]).score
        sb = CHRF(word_order=2).corpus_score([hyps_b[i] for i in items], [r]).score
        expected.append(sa - sb)
    assert res.replicates == pytest.approx(np.array(expected), abs=1e-9)
    full_a = CHRF(word_order=2).corpus_score(hyps_a, [refs]).score
    full_b = CHRF(word_order=2).corpus_score(hyps_b, [refs]).score
    assert res.point == pytest.approx(full_a - full_b, abs=1e-9)


def test_chrfpp_gap_between_a_perfect_and_a_damaged_system_is_recovered() -> None:
    rng = np.random.default_rng(8)
    alphabet = [chr(c) for c in range(0x4E00, 0x4E00 + 200)]
    refs = [" ".join("".join(rng.choice(alphabet, 4)) for _ in range(7)) for _ in range(60)]
    damaged = [" ".join(w if rng.random() < 0.5 else "#" + w for w in s.split()) for s in refs]
    clusters = [i // 5 for i in range(60)]
    res = stats.paired_cluster_bootstrap_chrfpp(refs, damaged, refs, clusters, seed=1, n_resamples=500)
    truth = 100.0 - scoring.chrfpp_corpus(damaged, refs).score
    assert res.point == pytest.approx(truth, abs=1e-9)
    assert res.lower < truth < res.upper
    assert res.lower > 0.0


@pytest.mark.parametrize(
    ("kwargs", "needle"),
    [
        ({"clusters": [0, 1, 2]}, "clusters"),  # wrong length
        ({"clusters": [0] * 10}, "at least 2 clusters"),
        ({"n_resamples": 0}, "n_resamples"),
        ({"confidence": 1.0}, "confidence"),
        ({"confidence": 0.0}, "confidence"),
    ],
)
def test_bootstrap_refuses_bad_arguments(kwargs: dict[str, object], needle: str) -> None:
    a = np.arange(10.0)
    args: dict[str, object] = {"clusters": list(range(10)), "seed": 1, "n_resamples": 10}
    args.update(kwargs)
    with pytest.raises(ValueError, match=needle):
        stats.paired_cluster_bootstrap_mean(a, a + 1, **args)  # type: ignore[arg-type]


def test_bootstrap_refuses_mismatched_systems_and_non_finite_values() -> None:
    with pytest.raises(ValueError, match="same shape"):
        stats.paired_cluster_bootstrap_mean(np.arange(10.0), np.arange(9.0), list(range(10)), seed=1)
    bad = np.arange(10.0)
    bad[3] = np.nan
    with pytest.raises(ValueError, match="finite"):
        stats.paired_cluster_bootstrap_mean(bad, np.arange(10.0), list(range(10)), seed=1)


# ----- bootstrap p-value -----


def test_bootstrap_p_value_known_answer() -> None:
    res = make_result([-1.0, 0.0, 1.0, 2.0, 3.0])
    assert stats.bootstrap_p_value(res, null=0.0) == pytest.approx(3 / 6)  # (2 at or below 0 + 1) / (5 + 1)
    assert stats.bootstrap_p_value(res, null=-5.0) == pytest.approx(1 / 6)
    assert stats.bootstrap_p_value(res, null=10.0) == pytest.approx(1.0)
    assert stats.bootstrap_p_value(res, null=1.0) == pytest.approx(4 / 6)  # value equal to null counts


# ----- Holm -----


def test_holm_adjust_matches_hand_computation() -> None:
    # sorted: .005 x4 = .02 ; .01 x3 = .03 ; .03 x2 = .06 ; .04 x1 = .04 -> running max .06
    assert stats.holm_adjust([0.03, 0.04, 0.01, 0.005]) == pytest.approx([0.06, 0.06, 0.03, 0.02])


def test_holm_adjust_clips_at_one_and_keeps_order() -> None:
    assert stats.holm_adjust([0.6, 0.7]) == pytest.approx([1.0, 1.0])
    assert stats.holm_adjust([0.2]) == pytest.approx([0.2])
    assert stats.holm_adjust([0.0, 0.5]) == pytest.approx([0.0, 0.5])


def test_holm_adjust_with_ties_is_order_independent() -> None:
    adj = stats.holm_adjust([0.02, 0.02, 0.5])
    assert adj == pytest.approx([0.06, 0.06, 0.5])
    assert stats.holm_adjust([0.5, 0.02, 0.02]) == pytest.approx([0.5, 0.06, 0.06])


def test_holm_is_stricter_than_raw_and_weaker_than_bonferroni() -> None:
    p = [0.001, 0.011, 0.02, 0.2]
    holm = stats.holm_adjust(p)
    bonf = [min(1.0, x * len(p)) for x in p]
    for h, b, raw in zip(holm, bonf, p, strict=True):
        assert raw <= h <= b
    # 0.011 x3 = 0.033 under Holm: step-down uses the shrinking multiplier, Bonferroni would say 0.044
    assert holm[1] == pytest.approx(0.033)
    assert bonf[1] == pytest.approx(0.044)


def test_holm_reject_boundary() -> None:
    # adjusted p are .025 and .025 (.0125 x2, then .0125 x1 lifted by the running max): reject at <= alpha
    assert stats.holm_reject([0.0125, 0.0125], alpha=0.025) == [True, True]
    assert stats.holm_reject([0.0126, 0.0126], alpha=0.025) == [False, False]
    # step-down stops at the first failure: .02 is below alpha alone but is lifted to .028 by the step before
    assert stats.holm_reject([0.02, 0.001, 0.014], alpha=0.025) == [False, True, False]
    assert stats.holm_reject([0.014, 0.014], alpha=0.025) == [False, False]


@pytest.mark.parametrize("bad", [[], [-0.1], [1.1], [float("nan")]])
def test_holm_refuses_bad_pvalues(bad: list[float]) -> None:
    with pytest.raises(ValueError, match="p-value"):
        stats.holm_adjust(bad)


@pytest.mark.parametrize("alpha", [0.0, 1.0, -0.1])
def test_holm_reject_refuses_bad_alpha(alpha: float) -> None:
    with pytest.raises(ValueError, match="alpha"):
        stats.holm_reject([0.01], alpha=alpha)


# ----- margins and noise -----


def test_margin_from_sd_is_a_multiple_of_the_measured_sd() -> None:
    m = stats.margin_from_sd(0.4, k=2.0)
    assert m.value == pytest.approx(0.8)
    assert m.sd == 0.4
    assert m.multiple == pytest.approx(2.0)
    assert stats.margin_from_sd(0.4, k=1.0).value == pytest.approx(0.4)  # equal to noise is allowed


@pytest.mark.parametrize("k", [0.99, 0.5, 0.0, -2.0])
def test_margin_below_measured_noise_is_refused(k: float) -> None:
    with pytest.raises(ValueError, match="below the measured"):
        stats.margin_from_sd(0.4, k=k)


def test_margin_cannot_be_built_below_noise_directly() -> None:
    with pytest.raises(ValueError, match="below the measured"):
        Margin(value=0.3, sd=0.4)
    assert Margin(value=0.4, sd=0.4).value == 0.4


@pytest.mark.parametrize("sd", [0.0, -0.1, float("nan"), float("inf")])
def test_margin_refuses_unmeasured_noise(sd: float) -> None:
    with pytest.raises(ValueError, match="sd"):
        stats.margin_from_sd(sd, k=2.0)


def test_margin_refuses_non_finite_multiple() -> None:
    with pytest.raises(ValueError, match="k"):
        stats.margin_from_sd(0.4, k=float("nan"))


def test_smallest_visible_difference_known_answers() -> None:
    assert stats.smallest_visible_difference(0.5, n_seeds=2) == pytest.approx(2 * 0.5 / math.sqrt(2))
    assert stats.smallest_visible_difference(0.5, n_seeds=4) == pytest.approx(0.5)
    assert stats.smallest_visible_difference(1.0, n_seeds=1) == pytest.approx(2.0)


@pytest.mark.parametrize(("sd", "n"), [(0.0, 2), (-1.0, 2), (float("nan"), 2), (0.5, 0), (0.5, -2)])
def test_smallest_visible_difference_refuses_bad_input(sd: float, n: int) -> None:
    with pytest.raises(ValueError, match=r"sd|n_seeds"):
        stats.smallest_visible_difference(sd, n_seeds=n)


# ----- decision rules -----

M2 = stats.margin_from_sd(1.0, k=2.0)  # margin 2.0


@pytest.mark.parametrize(
    ("point", "lower", "passed", "lower_ok", "gap_ok"),
    [
        (2.5, 0.5, True, True, True),
        (2.0, 0.1, True, True, True),  # point gap exactly at the margin passes ("at least")
        (1.99, 0.1, False, True, False),  # lower bound fine, gap below margin
        (3.0, 0.0, False, False, True),  # lower bound exactly 0 fails ("above 0")
        (3.0, -0.1, False, False, True),
        (1.0, -0.5, False, False, False),
    ],
)
def test_superiority_boundaries(
    point: float, lower: float, passed: bool, lower_ok: bool, gap_ok: bool
) -> None:
    d = stats.superiority(bare_result(point, lower), M2)
    assert d.rule == "superiority"
    assert (d.passed, d.lower_bound_ok, d.margin_ok) == (passed, lower_ok, gap_ok)
    assert d.point == point
    assert d.lower == lower
    assert d.margin == 2.0
    assert d.passed_after_holm is None
    assert d.holm_adjusted_p is None


@pytest.mark.parametrize(
    ("lower", "passed"),
    [(-1.99, True), (-2.0, False), (-2.01, False), (0.5, True), (-0.0001, True)],
)
def test_non_inferiority_boundaries(lower: float, passed: bool) -> None:
    d = stats.non_inferiority(bare_result(point=0.0, lower=lower), M2)
    assert d.rule == "non_inferiority"
    assert d.passed is passed
    assert d.lower_bound_ok is passed
    assert d.margin_ok is True  # not a condition of this rule
    assert d.margin == 2.0


def test_non_inferiority_ignores_the_point_estimate() -> None:
    assert stats.non_inferiority(bare_result(point=-5.0, lower=-1.0), M2).passed
    assert not stats.non_inferiority(bare_result(point=5.0, lower=-3.0), M2).passed


@pytest.mark.parametrize("rule", [stats.superiority, stats.non_inferiority])
def test_decisions_refuse_an_interval_that_is_not_95_percent(rule: object) -> None:
    with pytest.raises(ValueError, match="95%"):
        rule(bare_result(3.0, 1.0, confidence=0.90), M2)  # type: ignore[operator]


def test_decisions_need_a_margin_object_not_a_bare_number() -> None:
    with pytest.raises(TypeError, match="Margin"):
        stats.superiority(bare_result(3.0, 1.0), 2.0)  # type: ignore[arg-type]
    with pytest.raises(TypeError, match="Margin"):
        stats.non_inferiority(bare_result(3.0, 1.0), 2.0)  # type: ignore[arg-type]


# ----- Holm over a family of bootstrap results -----


def test_superiority_family_holm_tightens_the_raw_rule() -> None:
    # p = 1/1001, 11/1001, 15/1001, 20/1001 for null 0; all point gaps above the margin
    counts = [0, 10, 14, 19]
    results = [make_result(with_p_below_null(c), point=3.0) for c in counts]
    assert all(r.lower > 0 for r in results)  # each passes the raw lower-bound rule
    decisions = stats.superiority_family(results, M2, alpha=0.025)
    assert [d.passed for d in decisions] == [True, True, True, True]
    # Holm: sorted 1 x4 = 4 ; 11 x3 = 33 -> above .025 ; later ones inherit the running max (all /1001)
    assert [d.passed_after_holm for d in decisions] == [True, False, False, False]
    assert decisions[0].holm_adjusted_p == pytest.approx(4 * 1 / 1001)
    assert decisions[1].holm_adjusted_p == pytest.approx(3 * 11 / 1001)
    assert decisions[2].holm_adjusted_p == pytest.approx(3 * 11 / 1001)  # running max keeps it monotone
    assert decisions[3].holm_adjusted_p == pytest.approx(3 * 11 / 1001)


def test_superiority_family_holm_step_down_passes_what_bonferroni_would_not() -> None:
    results = [make_result(with_p_below_null(c), point=3.0) for c in (0, 10, 0)]
    decisions = stats.superiority_family(results, M2, alpha=0.025)
    # p = 1/1001, 11/1001, 1/1001 -> sorted 1/1001 x3, 1/1001 x2, 11/1001 x1: all adjusted <= .025
    assert [d.passed_after_holm for d in decisions] == [True, True, True]
    assert decisions[1].holm_adjusted_p == pytest.approx(11 / 1001)
    assert 3 * 11 / 1001 > 0.025  # Bonferroni would reject only two of the three


def test_superiority_family_requires_the_gap_after_holm_too() -> None:
    results = [make_result(with_p_below_null(0), point=3.0), make_result(with_p_below_null(0), point=1.0)]
    decisions = stats.superiority_family(results, M2, alpha=0.025)
    assert [d.passed_after_holm for d in decisions] == [True, False]
    assert [d.passed for d in decisions] == [True, False]


def test_non_inferiority_family_uses_minus_margin_as_the_null() -> None:
    # replicates shifted so that the null is -2: 0 and 10 replicates at or below -2
    shifted = [r - 2.0 for r in (with_p_below_null(0), with_p_below_null(10), with_p_below_null(40))]
    results = [make_result(r, point=-2.0 + 3.0) for r in shifted]
    decisions = stats.non_inferiority_family(results, M2, alpha=0.025)
    assert [d.passed for d in decisions] == [True, True, False]
    # p = 1/1001, 11/1001, 41/1001 -> adjusted 3/1001, 2*11/1001, 41/1001
    assert [d.passed_after_holm for d in decisions] == [True, True, False]
    assert decisions[1].holm_adjusted_p == pytest.approx(22 / 1001)


def test_bootstrap_refuses_statistics_of_different_shapes() -> None:
    a = np.ones((10, 2))
    with pytest.raises(ValueError, match="same shape"):
        stats.paired_cluster_bootstrap(a, np.ones((10, 3)), list(range(10)), mean_metric, seed=1)
    with pytest.raises(ValueError, match="same shape"):
        stats.paired_cluster_bootstrap(a, np.ones((9, 2)), list(range(10)), mean_metric, seed=1)


@pytest.mark.parametrize("family", [stats.superiority_family, stats.non_inferiority_family])
@pytest.mark.parametrize("alpha", [0.0, 1.0, 5.0])
def test_family_functions_refuse_a_bad_alpha(family: object, alpha: float) -> None:
    with pytest.raises(ValueError, match="alpha"):
        family([make_result(with_p_below_null(0), point=3.0)], M2, alpha=alpha)  # type: ignore[operator]


def test_family_functions_refuse_an_empty_family() -> None:
    with pytest.raises(ValueError, match="empty"):
        stats.superiority_family([], M2)
    with pytest.raises(ValueError, match="empty"):
        stats.non_inferiority_family([], M2)


# ----- protocol constants and claim-level helpers (PROTOCOL.md section 8) -----


def test_protocol_constants_are_the_ones_the_protocol_states() -> None:
    assert stats.PROTOCOL_BOOTSTRAP_SEED == 20261123
    assert stats.PROTOCOL_MARGIN_MULTIPLE == 2.0
    assert stats.DEFAULT_RESAMPLES == 10_000


def test_the_low_level_bootstrap_still_requires_its_seed() -> None:
    a = np.arange(10.0)
    with pytest.raises(TypeError):
        stats.paired_cluster_bootstrap_chrfpp(["a"] * 10, ["b"] * 10, ["c"] * 10, list(range(10)))  # type: ignore[call-arg]
    res = stats.paired_cluster_bootstrap_mean(
        a, a * 0.5, list(range(10)), seed=stats.PROTOCOL_BOOTSTRAP_SEED, n_resamples=50
    )
    assert res.seed == 20261123


def test_protocol_margin_is_exactly_two_sd() -> None:
    m = stats.protocol_margin(0.35)
    assert m.value == pytest.approx(0.7)
    assert m.sd == 0.35
    assert m.multiple == pytest.approx(2.0)
    assert m == stats.margin_from_sd(0.35, k=2.0)


@pytest.mark.parametrize("sd", [0.0, -0.1, float("nan"), float("inf")])
def test_protocol_margin_refuses_unmeasured_noise(sd: float) -> None:
    with pytest.raises(ValueError, match="sd"):
        stats.protocol_margin(sd)


def test_claim_helper_offers_no_way_to_pass_another_k() -> None:
    import inspect

    params = inspect.signature(stats.claim_decisions).parameters
    assert set(params) == {
        "rule",
        "members",
        "measured_sd",
        "seed_differences",
        "comet_applies",
        "comet_margin",
        "format_margin",
    }
    assert params["comet_margin"].kind is inspect.Parameter.KEYWORD_ONLY
    assert params["format_margin"].kind is inspect.Parameter.KEYWORD_ONLY
    with pytest.raises(TypeError):
        stats.claim_decisions("superiority", [], 0.5, {}, comet_applies=False, k=1.0)  # type: ignore[call-arg]
    with pytest.raises(TypeError):  # comet_applies has no default: the caller states it
        stats.claim_decisions("superiority", [], 0.5, {})  # type: ignore[call-arg]


# ----- claim level: per-direction margin, direction p-value, COMET-22 veto (PROTOCOL sections 2, 7, 8) -----


def member(
    direction: str,
    *results: BootstrapResult,
    comet: tuple[BootstrapResult | None, ...] | None = None,
    format_gate: tuple[BootstrapResult | None, ...] | None = None,
) -> stats.DirectionResults:
    return stats.DirectionResults(
        direction=direction, results=tuple(results), comet=comet, format_gate=format_gate
    )


def interval(lower: float, upper: float, confidence: float = 0.95) -> BootstrapResult:
    """A COMET-22 style paired interval with chosen bounds."""
    return BootstrapResult(
        point=(lower + upper) / 2,
        lower=lower,
        upper=upper,
        confidence=confidence,
        n_resamples=10_000,
        seed=0,
        n_items=100,
        n_clusters=10,
        replicates=np.zeros(1),
    )


def sup_ok(count_below: int, point: float = 3.0) -> BootstrapResult:
    return make_result(with_p_below_null(count_below), point=point)


@pytest.mark.parametrize(
    ("point", "lower", "expected"),
    [
        (0.7, 0.01, True),  # gap exactly 2 SD (sd 0.35)
        (0.69, 0.01, False),  # 1.97 SD
        (0.665, 0.01, False),  # 1.9 SD would pass if k were 1.9
        (0.735, 0.01, True),  # 2.1 SD
    ],
)
def test_claim_helper_superiority_uses_k_equal_two(point: float, lower: float, expected: bool) -> None:
    sd = 0.35
    # replicates with no mass at or below 0, so Holm rejects; only the gap rule can differ
    res = make_result(np.linspace(lower, point + 1.0, 1000), point=point)
    (d,) = stats.claim_decisions(
        "superiority", [member("en-fr", res)], sd, {"en-fr": 0.0}, comet_applies=False
    )
    assert d.rule == "superiority"
    assert d.set_decisions[0].margin == pytest.approx(0.7)
    assert d.passed_after_holm is expected
    assert d.passed is expected


@pytest.mark.parametrize(
    ("lower_bound", "expected"),
    [(-0.69, True), (-0.71, False), (-0.665, True), (-0.735, False)],
)
def test_claim_helper_non_inferiority_uses_k_equal_two(lower_bound: float, expected: bool) -> None:
    sd = 0.35
    # the 2.5th percentile of these replicates is lower_bound to within 1e-5; the null is -0.7
    reps = np.concatenate([np.full(25, lower_bound - 1e-6), np.linspace(lower_bound, 3.0, 975)])
    res = make_result(reps, point=0.0)
    assert res.lower == pytest.approx(lower_bound, abs=1e-5)
    (d,) = stats.claim_decisions(
        "non_inferiority", [member("en-fr", res)], sd, {"en-fr": 0.0}, comet_applies=False
    )
    assert d.rule == "non_inferiority"
    assert d.set_decisions[0].margin == pytest.approx(0.7)
    assert d.set_decisions[0].lower_bound_ok is expected
    assert d.passed_after_holm is expected


@pytest.mark.parametrize("sd", [0.0, -1.0, float("nan"), float("inf")])
@pytest.mark.parametrize("rule", ["superiority", "non_inferiority"])
def test_claim_helper_refuses_unmeasured_noise(rule: str, sd: float) -> None:
    with pytest.raises(ValueError, match="sd"):
        stats.claim_decisions(
            rule,  # type: ignore[arg-type]
            [member("en-fr", sup_ok(0))],
            sd,
            {"en-fr": 0.0},
            comet_applies=False,
        )


def test_claim_helper_refuses_an_unknown_rule() -> None:
    with pytest.raises(ValueError, match="rule"):
        stats.claim_decisions(
            "equivalence",  # type: ignore[arg-type]
            [member("en-fr", sup_ok(0))],
            1.0,
            {"en-fr": 0.0},
            comet_applies=False,
        )


def test_claim_helper_refuses_an_empty_family() -> None:
    with pytest.raises(ValueError, match="empty"):
        stats.claim_decisions("superiority", [], 1.0, {}, comet_applies=False)


# --- per-direction margin: max(pooled 2 SD, the direction's own seed-to-seed difference) ---


def test_direction_margin_is_the_larger_of_pooled_and_own_difference() -> None:
    assert stats.direction_margin(0.35, 1.0).value == pytest.approx(1.0)  # own difference larger
    assert stats.direction_margin(0.35, 0.5).value == pytest.approx(0.7)  # pooled margin larger
    assert stats.direction_margin(0.35, 0.7).value == pytest.approx(0.7)
    assert stats.direction_margin(0.35, 0.0).value == pytest.approx(0.7)
    assert stats.direction_margin(0.35, 1.0).sd == 0.35  # the SD of the margin stays the pooled SD


@pytest.mark.parametrize("sd", [0.0, -0.1, float("nan"), float("inf")])
def test_direction_margin_refuses_an_unmeasured_pooled_sd(sd: float) -> None:
    with pytest.raises(ValueError, match="sd"):
        stats.direction_margin(sd, 1.0)


@pytest.mark.parametrize("difference", [float("nan"), float("inf"), -0.1, None])
def test_direction_margin_refuses_an_unmeasured_seed_difference(difference: float | None) -> None:
    with pytest.raises(ValueError, match="seed"):
        stats.direction_margin(0.35, difference)  # type: ignore[arg-type]


def test_direction_margins_need_every_direction_measured() -> None:
    margins = stats.direction_margins(0.35, ["en-fr", "fr-en"], {"en-fr": 1.0, "fr-en": 0.1})
    assert {d: m.value for d, m in margins.items()} == pytest.approx({"en-fr": 1.0, "fr-en": 0.7})
    with pytest.raises(ValueError, match=r"fr-en.*seed|seed.*fr-en"):
        stats.direction_margins(0.35, ["en-fr", "fr-en"], {"en-fr": 1.0})
    with pytest.raises(ValueError, match="empty"):
        stats.direction_margins(0.35, [], {})


def test_claim_decisions_apply_the_per_direction_margin() -> None:
    sd = 0.35  # pooled margin 0.7
    gap = sup_ok(0, point=0.9)  # clears the pooled margin, not a margin of 1.0
    noisy, quiet = member("en-fr", gap), member("fr-en", gap)
    d_noisy, d_quiet = stats.claim_decisions(
        "superiority", [noisy, quiet], sd, {"en-fr": 1.0, "fr-en": 0.5}, comet_applies=False
    )
    assert d_noisy.set_decisions[0].margin == pytest.approx(1.0)
    assert d_noisy.passed_raw is False
    assert d_quiet.set_decisions[0].margin == pytest.approx(0.7)  # pooled margin, not the smaller 0.5
    assert d_quiet.passed_raw is True


def test_claim_decisions_refuse_a_direction_without_a_measured_seed_difference() -> None:
    with pytest.raises(ValueError, match="seed"):
        stats.claim_decisions(
            "superiority", [member("en-fr", sup_ok(0))], 0.35, {"fr-en": 0.1}, comet_applies=False
        )


# --- one direction over its gating sets: larger p-value, raw rule on every set ---


def test_direction_p_value_is_the_larger_of_the_set_p_values() -> None:
    m = stats.protocol_margin(1.0)
    d = stats.combine_gating_sets("superiority", [sup_ok(0), sup_ok(10)], m, direction="en-fr")
    assert d.p_value == pytest.approx(11 / 1001)  # the larger, not 1/1001
    d_rev = stats.combine_gating_sets("superiority", [sup_ok(10), sup_ok(0)], m, direction="en-fr")
    assert d_rev.p_value == pytest.approx(11 / 1001)
    assert d.direction == "en-fr"
    assert len(d.set_decisions) == 2


def test_direction_p_value_uses_the_non_inferiority_null_per_direction_margin() -> None:
    m = stats.Margin(value=2.0, sd=1.0)
    shifted = [r - 2.0 for r in (with_p_below_null(0), with_p_below_null(10))]
    d = stats.combine_gating_sets(
        "non_inferiority", [make_result(r, point=1.0) for r in shifted], m, direction="en-fr"
    )
    assert d.p_value == pytest.approx(11 / 1001)


def test_the_larger_p_value_enters_holm_across_directions() -> None:
    # direction X: sets with p 1/1001 and 20/1001 (so 21/1001 by the larger rule is not it: 20+1)
    # direction Y: single set with p 11/1001. With the larger rule X has 21/1001 > Y.
    x = member("en-fr", sup_ok(0), sup_ok(20))
    y = member("fr-en", sup_ok(10))
    dx, dy = stats.claim_decisions(
        "superiority", [x, y], 1.0, {"en-fr": 0.0, "fr-en": 0.0}, comet_applies=False
    )
    assert dx.p_value == pytest.approx(21 / 1001)
    assert dy.p_value == pytest.approx(11 / 1001)
    # Holm: sorted Y (11) then X (21): Y x2 = 22/1001, X max(22, 21) = 22/1001, both under .025
    assert dy.holm_adjusted_p == pytest.approx(22 / 1001)
    assert dx.holm_adjusted_p == pytest.approx(22 / 1001)
    # a larger set p-value on X that pushes the pair over alpha under Holm
    x2 = member("en-fr", sup_ok(0), sup_ok(24))  # 25/1001
    dx2, dy2 = stats.claim_decisions(
        "superiority", [x2, y], 1.0, {"en-fr": 0.0, "fr-en": 0.0}, comet_applies=False
    )
    assert dy2.holm_adjusted_p == pytest.approx(22 / 1001)
    assert dx2.holm_adjusted_p == pytest.approx(25 / 1001)
    assert dx2.passed_after_holm is True  # 25/1001 is below alpha .025 (= 25.025/1001)
    x3 = member("en-fr", sup_ok(0), sup_ok(25))  # 26/1001
    dx3, _ = stats.claim_decisions(
        "superiority", [x3, y], 1.0, {"en-fr": 0.0, "fr-en": 0.0}, comet_applies=False
    )
    assert dx3.passed_after_holm is False  # 26/1001 is above alpha; the smaller p (1/1001) would pass


def test_raw_rule_must_hold_on_every_gating_set() -> None:
    m = stats.protocol_margin(1.0)  # gap of 2
    both = stats.combine_gating_sets("superiority", [sup_ok(0, 3.0), sup_ok(0, 3.0)], m, direction="en-fr")
    assert both.passed_raw is True
    first_fails = stats.combine_gating_sets(
        "superiority", [sup_ok(0, 1.0), sup_ok(0, 3.0)], m, direction="en-fr"
    )
    second_fails = stats.combine_gating_sets(
        "superiority", [sup_ok(0, 3.0), sup_ok(0, 1.0)], m, direction="en-fr"
    )
    assert first_fails.passed_raw is False
    assert second_fails.passed_raw is False
    assert [x.passed for x in second_fails.set_decisions] == [True, False]


def test_a_direction_that_fails_raw_on_one_set_does_not_pass_after_holm() -> None:
    members = [
        member("en-fr", sup_ok(0, 3.0), sup_ok(0, 1.0)),
        member("fr-en", sup_ok(0, 3.0), sup_ok(0, 3.0)),
    ]
    bad, good = stats.claim_decisions(
        "superiority", members, 1.0, {"en-fr": 0.0, "fr-en": 0.0}, comet_applies=False
    )
    assert (bad.passed_after_holm, bad.passed) == (False, False)
    assert (good.passed_after_holm, good.passed) == (True, True)


def test_combine_refuses_no_gating_set() -> None:
    with pytest.raises(ValueError, match="gating set"):
        stats.combine_gating_sets("superiority", [], stats.protocol_margin(1.0), direction="en-fr")


def test_combine_refuses_a_bare_number_as_margin_and_an_unknown_rule() -> None:
    with pytest.raises(TypeError, match="Margin"):
        stats.combine_gating_sets("superiority", [sup_ok(0)], 2.0, direction="en-fr")  # type: ignore[arg-type]
    with pytest.raises(ValueError, match="rule"):
        stats.combine_gating_sets(
            "equivalence",  # type: ignore[arg-type]
            [sup_ok(0)],
            stats.protocol_margin(1.0),
            direction="en-fr",
        )


# --- COMET-22 veto: upper bound below 0, and nothing else ---


@pytest.mark.parametrize(
    ("lower", "upper", "vetoed"),
    [
        (-3.0, -0.001, True),
        (-3.0, -1.0, True),
        (-3.0, 0.0, False),  # the interval touches 0: not entirely below
        (-3.0, 0.001, False),
        (-0.5, 2.0, False),
        (0.1, 2.0, False),
    ],
)
def test_comet_veto_needs_the_whole_interval_below_zero(lower: float, upper: float, vetoed: bool) -> None:
    assert stats.comet_veto(interval(lower, upper)) is vetoed


def test_comet_veto_ignores_the_point_estimate_and_the_lower_bound() -> None:
    wide = BootstrapResult(
        point=-5.0,
        lower=-9.0,
        upper=0.5,
        confidence=0.95,
        n_resamples=10,
        seed=0,
        n_items=1,
        n_clusters=1,
        replicates=np.zeros(1),
    )
    assert stats.comet_veto(wide) is False  # point and lower bound below 0, upper above


def test_a_direction_without_a_comet_result_is_never_vetoed() -> None:
    assert stats.comet_veto(None) is False


def test_comet_veto_refuses_an_interval_that_is_not_95_percent() -> None:
    with pytest.raises(ValueError, match="95%"):
        stats.comet_veto(interval(-3.0, -1.0, confidence=0.90))


def test_a_vetoed_direction_does_not_pass_but_keeps_its_raw_and_holm_result() -> None:
    m = stats.protocol_margin(1.0)
    vetoed = stats.combine_gating_sets(
        "superiority", [sup_ok(0)], m, direction="en-fr", comet=(interval(-3.0, -1.0),)
    )
    clear = stats.combine_gating_sets(
        "superiority", [sup_ok(0)], m, direction="en-fr", comet=(interval(-1.0, 1.0),)
    )
    assert vetoed.comet_veto is True and clear.comet_veto is False
    assert vetoed.passed_raw is True and clear.passed_raw is True


def test_claim_decisions_a_vetoed_direction_does_not_pass() -> None:
    members = [
        member("en-fr", sup_ok(0), comet=(interval(-3.0, -1.0),)),
        member("fr-en", sup_ok(0), comet=(interval(-1.0, 1.0),)),
        member("en-mt", sup_ok(0), comet=None),  # Maltese: COMET-22 does not cover it
    ]
    seeds = {"en-fr": 0.0, "fr-en": 0.0, "en-mt": 0.0}
    vetoed, clear, maltese = stats.claim_decisions("superiority", members, 1.0, seeds, comet_applies=True)
    assert vetoed.comet_veto is True
    assert vetoed.passed_after_holm is True  # raw rule and Holm both hold
    assert vetoed.passed is False  # the veto decides
    assert (clear.comet_veto, clear.passed) == (False, True)
    assert (maltese.comet_veto, maltese.passed) == (False, True)  # never vetoed


def test_a_vetoed_direction_stays_in_the_holm_family() -> None:
    members = [
        member("en-fr", sup_ok(10), comet=(interval(-3.0, -1.0),)),
        member("fr-en", sup_ok(0), comet=(interval(-1.0, 1.0),)),
    ]
    _, other = stats.claim_decisions(
        "superiority", members, 1.0, {"en-fr": 0.0, "fr-en": 0.0}, comet_applies=True
    )
    assert other.holm_adjusted_p == pytest.approx(2 * 1 / 1001)  # m is 2, not 1


def test_comet_veto_applies_to_a_direction_when_any_gating_set_is_vetoed() -> None:
    m = stats.protocol_margin(1.0)
    d = stats.combine_gating_sets(
        "superiority",
        [sup_ok(0), sup_ok(0)],
        m,
        direction="en-fr",
        comet=(interval(-1.0, 1.0), interval(-3.0, -1.0)),
    )
    assert d.comet_veto is True


def test_comet_coverage_guards() -> None:
    seeds = {"en-fr": 0.0, "en-mt": 0.0}
    with pytest.raises(ValueError, match=r"en-fr.*COMET-22"):  # covered direction, no result
        stats.claim_decisions("superiority", [member("en-fr", sup_ok(0))], 1.0, seeds, comet_applies=True)
    with pytest.raises(ValueError, match=r"en-mt.*COMET-22"):  # Maltese: not covered
        stats.claim_decisions(
            "superiority",
            [member("en-mt", sup_ok(0), comet=(interval(-1.0, 1.0),))],
            1.0,
            seeds,
            comet_applies=True,
        )
    with pytest.raises(ValueError, match=r"en-fr.*COMET-22"):  # family without a veto rule given a result
        stats.claim_decisions(
            "superiority",
            [member("en-fr", sup_ok(0), comet=(interval(-1.0, 1.0),))],
            1.0,
            seeds,
            comet_applies=False,
        )
    with pytest.raises(ValueError, match=r"en-fr.*COMET-22"):  # one interval per gating set
        stats.claim_decisions(
            "superiority",
            [member("en-fr", sup_ok(0), sup_ok(0), comet=(interval(-1.0, 1.0),))],
            1.0,
            seeds,
            comet_applies=True,
        )


def test_the_uncovered_language_list_is_maltese_only() -> None:
    assert stats.COMET22_UNCOVERED_LANGUAGES == ("mt",)  # PROTOCOL section 5


def test_the_seed_difference_is_documented_as_the_range_over_the_winning_pilot_arm() -> None:
    """PROTOCOL.md section 7: the range (max minus min) of chrF++ over the pilot seeds of the winning arm."""
    for doc in (stats.direction_margin.__doc__, stats.direction_margins.__doc__):
        assert doc is not None
        text = " ".join(doc.split())
        assert "maximum minus minimum" in text
        assert "winning pilot arm" in text
        assert "validation sets" in text
    module = " ".join((stats.__doc__ or "").split())
    assert "C3a" in module and "C3b" in module
    assert "C7a" in module


# ----- G1 round 1 (F07, F44): the COMET-22 veto has a scale in non-inferiority families -----

SEEDS = {"en-fr": 0.0, "fr-en": 0.0, "en-mt": 0.0}
COMET_MARGIN = Margin(value=0.2, sd=0.1)  # 2 SD of the pilot seed noise of COMET-22 (made-up numbers)


@pytest.mark.parametrize(
    ("upper", "vetoed"),
    [
        (-0.05, False),  # below 0 but inside the margin: the old zero veto fired here
        (-0.19, False),
        (-0.2, False),  # exactly minus the margin: not entirely below it
        (-0.21, True),
        (0.1, False),
    ],
)
def test_comet_veto_with_a_margin_needs_the_interval_below_minus_the_margin(
    upper: float, vetoed: bool
) -> None:
    assert stats.comet_veto(interval(-3.0, upper), COMET_MARGIN) is vetoed


def test_comet_veto_without_a_margin_is_the_zero_veto() -> None:
    assert stats.comet_veto(interval(-3.0, -0.05)) is True
    assert stats.comet_veto(interval(-3.0, -0.05), None) is True


@pytest.mark.parametrize(
    ("upper", "margin", "vetoed"), [(-0.1, 0.0, True), (-0.1, 0.1, False), (-0.2, 0.1, True)]
)
def test_veto_from_upper_bound_takes_the_margin(upper: float, margin: float, vetoed: bool) -> None:
    assert stats.veto_from_upper_bound(upper, margin) is vetoed


def test_veto_from_upper_bound_refuses_a_negative_margin() -> None:
    with pytest.raises(ValueError, match="margin"):
        stats.veto_from_upper_bound(-0.1, -0.1)


def test_a_loss_inside_the_comet_margin_does_not_veto_a_non_inferiority_direction() -> None:
    members = [member("en-fr", sup_ok(0), comet=(interval(-1.0, -0.05),))]
    (d,) = stats.claim_decisions(
        "non_inferiority", members, 1.0, SEEDS, comet_applies=True, comet_margin=COMET_MARGIN
    )
    assert d.comet_veto is False


def test_a_loss_beyond_the_comet_margin_vetoes_a_non_inferiority_direction() -> None:
    members = [member("en-fr", sup_ok(0), comet=(interval(-1.0, -0.3),))]
    (d,) = stats.claim_decisions(
        "non_inferiority", members, 1.0, SEEDS, comet_applies=True, comet_margin=COMET_MARGIN
    )
    assert d.comet_veto is True
    assert d.passed_after_holm is True
    assert d.passed is False


def test_a_superiority_family_keeps_the_zero_veto() -> None:
    members = [member("en-fr", sup_ok(0), comet=(interval(-1.0, -0.05),))]
    (d,) = stats.claim_decisions("superiority", members, 1.0, SEEDS, comet_applies=True)
    assert d.comet_veto is True


def test_a_non_inferiority_family_with_a_veto_needs_the_comet_margin() -> None:
    members = [member("en-fr", sup_ok(0), comet=(interval(-1.0, 1.0),))]
    with pytest.raises(ValueError, match="COMET-22 margin"):
        stats.claim_decisions("non_inferiority", members, 1.0, SEEDS, comet_applies=True)


def test_a_superiority_family_refuses_a_comet_margin() -> None:
    members = [member("en-fr", sup_ok(0), comet=(interval(-1.0, 1.0),))]
    with pytest.raises(ValueError, match=r"superiority.*COMET-22 margin|COMET-22 margin.*superiority"):
        stats.claim_decisions(
            "superiority", members, 1.0, SEEDS, comet_applies=True, comet_margin=COMET_MARGIN
        )


def test_a_family_without_a_veto_refuses_a_comet_margin() -> None:
    with pytest.raises(ValueError, match="COMET-22 margin"):
        stats.claim_decisions(
            "non_inferiority",
            [member("en-fr", sup_ok(0))],
            1.0,
            SEEDS,
            comet_applies=False,
            comet_margin=COMET_MARGIN,
        )


def test_combine_refuses_a_comet_margin_that_is_not_a_margin() -> None:
    with pytest.raises(TypeError, match="Margin"):
        stats.combine_gating_sets(
            "non_inferiority",
            [sup_ok(0)],
            stats.protocol_margin(1.0),
            direction="en-fr",
            comet=(interval(-1.0, 1.0),),
            comet_margin=0.2,  # type: ignore[arg-type]
        )


def test_combine_needs_the_comet_margin_for_non_inferiority_with_comet_results() -> None:
    with pytest.raises(ValueError, match="COMET-22 margin"):
        stats.combine_gating_sets(
            "non_inferiority",
            [sup_ok(0)],
            stats.protocol_margin(1.0),
            direction="en-fr",
            comet=(interval(-1.0, 1.0),),
        )


def test_a_maltese_direction_in_a_non_inferiority_family_is_never_vetoed() -> None:
    members = [member("en-mt", sup_ok(0), comet=None)]
    (d,) = stats.claim_decisions(
        "non_inferiority", members, 1.0, SEEDS, comet_applies=True, comet_margin=COMET_MARGIN
    )
    assert (d.comet_veto, d.passed) == (False, True)


# ----- F44: COMET-22 is not applied on a gating set where the protocol excludes it (set C) -----


def test_a_gating_set_without_a_comet_interval_does_not_veto_and_the_others_still_do() -> None:
    skip_c = member("en-fr", sup_ok(0), sup_ok(0), comet=(interval(-3.0, -1.0), None))
    only_c = member("fr-en", sup_ok(0), sup_ok(0), comet=(None, interval(-3.0, -1.0)))
    first, second = stats.claim_decisions("superiority", [skip_c, only_c], 1.0, SEEDS, comet_applies=True)
    assert first.comet_veto is True  # the veto of set A stands
    assert second.comet_veto is True


def test_comet_intervals_still_need_one_entry_per_gating_set() -> None:
    with pytest.raises(ValueError, match=r"en-fr.*COMET-22"):
        stats.claim_decisions(
            "superiority",
            [member("en-fr", sup_ok(0), sup_ok(0), comet=(None,))],
            1.0,
            SEEDS,
            comet_applies=True,
        )


def test_a_covered_direction_with_no_comet_interval_on_any_gating_set_is_refused() -> None:
    with pytest.raises(ValueError, match=r"en-fr.*COMET-22"):
        stats.claim_decisions(
            "superiority",
            [member("en-fr", sup_ok(0), sup_ok(0), comet=(None, None))],
            1.0,
            SEEDS,
            comet_applies=True,
        )


# ----- F01, F02: the format rule, a raw non-inferiority interval outside Holm -----

FORMAT_MARGIN = Margin(value=0.04, sd=0.02)  # 2 SD of the pilot seed noise of the gate rate (made up)


def gate_interval(lower: float, upper: float = 0.1, confidence: float = 0.95) -> BootstrapResult:
    return interval(lower, upper, confidence)


@pytest.mark.parametrize(("lower", "ok"), [(-0.03, True), (-0.0399, True), (-0.04, False), (-0.05, False)])
def test_the_format_rule_is_non_inferiority_on_the_gate_difference(lower: float, ok: bool) -> None:
    members = [member("en-fr", sup_ok(0), format_gate=(gate_interval(lower),))]
    (d,) = stats.claim_decisions(
        "superiority", members, 1.0, SEEDS, comet_applies=False, format_margin=FORMAT_MARGIN
    )
    assert d.format_ok is ok
    assert d.passed is ok
    assert d.passed_after_holm is True  # the format rule is outside Holm: raw and Holm are untouched
    assert d.passed_raw is True


def test_the_format_rule_records_one_decision_per_gating_set() -> None:
    members = [member("en-fr", sup_ok(0), sup_ok(0), format_gate=(None, gate_interval(-0.01)))]
    (d,) = stats.claim_decisions(
        "superiority", members, 1.0, SEEDS, comet_applies=False, format_margin=FORMAT_MARGIN
    )
    assert d.format_decisions[0] is None
    second = d.format_decisions[1]
    assert second is not None
    assert (second.rule, second.passed, second.margin) == ("non_inferiority", True, 0.04)


def test_a_direction_without_format_results_is_format_ok() -> None:
    members = [member("en-fr", sup_ok(0)), member("fr-en", sup_ok(0), format_gate=(gate_interval(-0.5),))]
    plain, gated = stats.claim_decisions(
        "superiority", members, 1.0, SEEDS, comet_applies=False, format_margin=FORMAT_MARGIN
    )
    assert plain.format_ok is True and plain.format_decisions == ()
    assert gated.format_ok is False


def test_the_format_rule_does_not_change_the_holm_family() -> None:
    members = [
        member("en-fr", sup_ok(10), format_gate=(gate_interval(-0.5),)),
        member("fr-en", sup_ok(0)),
    ]
    _, other = stats.claim_decisions(
        "superiority", members, 1.0, SEEDS, comet_applies=False, format_margin=FORMAT_MARGIN
    )
    assert other.holm_adjusted_p == pytest.approx(2 / 1001)


def test_format_results_need_the_format_margin_and_the_margin_needs_format_results() -> None:
    gated = [member("en-fr", sup_ok(0), format_gate=(gate_interval(-0.01),))]
    with pytest.raises(ValueError, match="format margin"):
        stats.claim_decisions("superiority", gated, 1.0, SEEDS, comet_applies=False)
    with pytest.raises(ValueError, match="format margin"):
        stats.claim_decisions(
            "superiority",
            [member("en-fr", sup_ok(0))],
            1.0,
            SEEDS,
            comet_applies=False,
            format_margin=FORMAT_MARGIN,
        )


def test_format_intervals_need_one_entry_per_gating_set_and_one_real_interval() -> None:
    for bad in ((gate_interval(0.0),), (None, None)):
        with pytest.raises(ValueError, match=r"en-fr.*format"):
            stats.claim_decisions(
                "superiority",
                [member("en-fr", sup_ok(0), sup_ok(0), format_gate=bad)],
                1.0,
                SEEDS,
                comet_applies=False,
                format_margin=FORMAT_MARGIN,
            )


def test_the_format_rule_refuses_an_interval_that_is_not_95_percent() -> None:
    with pytest.raises(ValueError, match="95%"):
        stats.claim_decisions(
            "superiority",
            [member("en-fr", sup_ok(0), format_gate=(gate_interval(0.0, confidence=0.9),))],
            1.0,
            SEEDS,
            comet_applies=False,
            format_margin=FORMAT_MARGIN,
        )


def test_combine_refuses_a_format_margin_that_is_not_a_margin() -> None:
    with pytest.raises(TypeError, match="Margin"):
        stats.combine_gating_sets(
            "superiority",
            [sup_ok(0)],
            stats.protocol_margin(1.0),
            direction="en-fr",
            format_gate=(gate_interval(0.0),),
            format_margin=0.04,  # type: ignore[arg-type]
        )


def test_the_paired_bootstrap_of_a_binary_gate_is_the_mean_difference() -> None:
    """The format rule's interval: model minus comparator on 0 or 1 per item, at the cluster unit."""
    model = np.array([1.0] * 18 + [0.0, 0.0])
    other = np.array([1.0] * 20)
    res = stats.paired_cluster_bootstrap_mean(
        model, other, [i // 2 for i in range(20)], seed=1, n_resamples=500
    )
    assert res.point == pytest.approx(-0.1)
    assert res.lower < -0.1 < res.upper
