"""Paired COMET-22 intervals, final model minus each other system, on new EU legal text (B) and formatted EU
documents (C). (For the two sets of short sentences, see analysis/comet_d_intervals.py.)

Reads per-segment COMET-22 scores only (no source, output or reference text):
  results/sealed/comet22/comet22_l2d2_sealed.json          (L2D2, the final model)
  results/sealed/comet22/comet22_other_systems_sealed.json.gz  (A2, E9, QW27, GM26)
  results/sealed/comet22/comet22_new_systems_sealed.json.gz    (EU17, NG13, TP2B; NG13 on B only)
Keys are "<set>|<set>:<act>:<n>|en-xx"; the act is the middle field of the item id (314 acts for B, 335 for C).
Statistic: pooled COMET-22, the mean over the directions both systems cover of the per-direction mean.
Interval: one draw of acts for both systems and every direction, numpy default_rng, 2,000 resamples, seed
20261123, percentiles 2.5 and 97.5; the same act bootstrap as the chrF++ intervals. The two sets of short
sentences are read by analysis/comet_d_intervals.py, which takes their clusters from d_clusters.json.

Writes results/sealed/comet22/comet22_intervals.txt. Run from the repository root:
    uv run --no-project --with numpy python analysis/comet_intervals.py
"""

from __future__ import annotations

import gzip
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
COMET = ROOT / "results/sealed/comet22"
FINAL = COMET / "comet22_l2d2_sealed.json"
OTHERS = COMET / "comet22_other_systems_sealed.json.gz"
NEW = COMET / "comet22_new_systems_sealed.json.gz"
OUT = COMET / "comet22_intervals.txt"
SEED, RESAMPLES = 20261123, 2000
# The order of the study's language list; it sets the order in which acts are indexed for the bootstrap.
TARGET_ORDER = tuple("bg cs da de el es et fi fr ga hr hu it lt lv mt nl pl pt ro sk sl sv".split())  # noqa: SIM905
SYSTEMS = {"A2": "OVH translation model", "E9": "EuroLLM-9B", "QW27": "Qwen3.8-27B", "GM26": "Gemma-4-26B-A4B"}
NEW_SYSTEMS = {
    "EU17": ("EuroLLM-1.7B-Instruct", ("B", "C")),
    "NG13": ("NLLB-200-distilled-1.3B", ("B",)),
    "TP2B": ("Tower-Plus-2B", ("B", "C")),
}


def by_direction(scores: dict[str, float]) -> dict[str, dict[str, float]]:
    out: dict[str, dict[str, float]] = {}
    for key, v in scores.items():
        _s, item, direction = key.split("|")
        out.setdefault(direction.split("-")[1], {})[item] = float(v)
    return out


def paired(a: dict[str, dict[str, float]], b: dict[str, dict[str, float]]):
    common = [lang for lang in TARGET_ORDER if lang in a and lang in b]
    index: dict[str, int] = {}
    for lang in common:
        if set(a[lang]) != set(b[lang]):
            raise SystemExit(f"en-{lang}: the two systems do not hold the same items")
        for item in a[lang]:
            index.setdefault(item.split(":")[1], len(index))
    n = len(index)
    ba, bb = np.zeros((n, 2 * len(common))), np.zeros((n, 2 * len(common)))
    for d, lang in enumerate(common):
        for item in a[lang]:
            c = index[item.split(":")[1]]
            ba[c, 2 * d] += a[lang][item]
            bb[c, 2 * d] += b[lang][item]
            ba[c, 2 * d + 1] += 1
            bb[c, 2 * d + 1] += 1

    def metric(s: np.ndarray) -> float:
        return float(np.mean([s[2 * d] / s[2 * d + 1] for d in range(len(common))]))

    point = metric(ba.sum(axis=0)) - metric(bb.sum(axis=0))
    rng = np.random.default_rng(SEED)
    reps = np.empty(RESAMPLES)
    for r in range(RESAMPLES):
        counts = np.bincount(rng.integers(0, n, size=n), minlength=n).astype(np.float64)
        reps[r] = metric(counts @ ba) - metric(counts @ bb)
    lo, hi = np.percentile(reps, [2.5, 97.5])
    return len(common), n, metric(ba.sum(axis=0)), metric(bb.sum(axis=0)), point, float(lo), float(hi)


def main() -> None:
    final = json.loads(FINAL.read_text(encoding="utf-8"))
    with gzip.open(OTHERS, "rt", encoding="utf-8") as fh:
        others = json.load(fh)
    with gzip.open(NEW, "rt", encoding="utf-8") as fh:
        others.update(json.load(fh))
    lines = [
        f"seed {SEED}, resamples {RESAMPLES}, unit: act",
        "set system directions acts final competitor final_minus_competitor lower upper excludes_zero",
    ]
    runs = [(s, code, name) for s in ("B", "C") for code, name in SYSTEMS.items()]
    runs += [(s, code, name) for code, (name, sets) in NEW_SYSTEMS.items() for s in sets]
    for s, code, name in runs:
        a = by_direction(final[f"L2D2.{s}"])
        b = by_direction(others[f"{code}.{s}"])
        k, n, fa, fb, p, lo, hi = paired(a, b)
        ex = "up" if lo > 0 else "down" if hi < 0 else "no"
        lines.append(f"{s} | {name} | {k} | {n} | {fa:.4f} | {fb:.4f} | {p:+.4f} | {lo:+.4f} | {hi:+.4f} | {ex}")
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
