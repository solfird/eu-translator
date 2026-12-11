"""Paired COMET-22 intervals, final model minus EuroLLM-9B, EuroLLM-1.7B-Instruct, NLLB-200-distilled-1.3B and
Tower-Plus-2B, on the Tatoeba sentences (D-real) and the model-written sentences (D-synth).

Reads per-segment COMET-22 scores and resampling units only (no source, output or reference text):
  results/sealed/comet22/comet22_l2d2_sealed.json              (L2D2, the final model)
  results/sealed/comet22/comet22_other_systems_sealed.json.gz  (E9)
  results/sealed/comet22/comet22_new_systems_sealed.json.gz    (EU17, NG13, TP2B)
  results/sealed/comet22/d_clusters.json                       item id -> [cluster, line]
The cluster of an item: on D-real the Tatoeba contributor (coded per language, de-016), on D-synth the generation batch
of 50 lines; the line is the second field. Statistic: the mean over directions of the per-direction mean COMET-22
(Maltese has no score). Interval: one draw of clusters shared by both systems and every direction, numpy default_rng,
2,000 resamples, seed 20261123, percentiles 2.5 and 97.5, the same bootstrap as the chrF++ intervals of these sets;
on D-synth the interval by cluster and the interval by line are both computed and the wider is quoted.

Writes results/sealed/comet22/comet22_d_intervals.json. Run from the repository root:
    uv run --no-project --with numpy python analysis/comet_d_intervals.py
"""

from __future__ import annotations

import gzip
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
COMET = ROOT / "results/sealed/comet22"
OUT = COMET / "comet22_d_intervals.json"
SEED, RESAMPLES = 20261123, 2000
SYSTEMS = (
    ("E9", "comet22_other_systems_sealed.json.gz"),
    ("EU17", "comet22_new_systems_sealed.json.gz"),
    ("NG13", "comet22_new_systems_sealed.json.gz"),
    ("TP2B", "comet22_new_systems_sealed.json.gz"),
)
POOLS = (("out", "English into the language"), ("in", "the language into English"), ("all", "all directions"))


def pooled_paired(a: list[tuple[np.ndarray, list[str]]], b: list[np.ndarray]) -> tuple[float, float, float]:
    """Mean over directions of the paired difference of mean scores; clusters indexed in order of first appearance."""
    index: dict[str, int] = {}
    for _, clusters in a:
        for c in clusters:
            index.setdefault(c, len(index))
    blocks_a = np.zeros((len(index), 2 * len(a)))
    blocks_b = np.zeros((len(index), 2 * len(a)))
    for i, ((sa, clusters), sb) in enumerate(zip(a, b, strict=True)):
        for row, c in enumerate(clusters):
            blocks_a[index[c], 2 * i : 2 * i + 2] += sa[row]
            blocks_b[index[c], 2 * i : 2 * i + 2] += sb[row]

    def metric(x: np.ndarray, y: np.ndarray) -> float:
        return float(np.mean([x[2 * i] / x[2 * i + 1] - y[2 * i] / y[2 * i + 1] for i in range(len(a))]))

    point = metric(blocks_a.sum(axis=0), blocks_b.sum(axis=0))
    rng = np.random.default_rng(SEED)
    reps = np.empty(RESAMPLES)
    for r in range(RESAMPLES):
        counts = np.bincount(rng.integers(0, len(index), size=len(index)), minlength=len(index)).astype(np.float64)
        reps[r] = metric(counts @ blocks_a, counts @ blocks_b)
    lo, hi = np.percentile(reps, [2.5, 97.5])
    return point, float(lo), float(hi)


def paired(final: dict[str, float], other: dict[str, float], units: dict[str, list[str]], which: str, by: int):
    if set(other) - set(final):
        raise SystemExit("keys of the system that the final model does not have")
    dirs: dict[str, list[str]] = {}
    for k in other:
        d = k.split("|")[2]
        if k not in final or "mt" in d.split("-"):
            continue
        if (which == "out" and not d.startswith("en-")) or (which == "in" and not d.endswith("-en")):
            continue
        dirs.setdefault(d, []).append(k)
    a, b = [], []
    for d in sorted(dirs):
        ks = dirs[d]
        clusters = [units[k.split("|")[1]][by] for k in ks]
        a.append((np.array([[final[k], 1.0] for k in ks]), clusters))
        b.append(np.array([[other[k], 1.0] for k in ks]))
    point, lo, hi = pooled_paired(a, b)
    fa = float(np.mean([x[0][:, 0].mean() for x in a]))
    fb = float(np.mean([x[:, 0].mean() for x in b]))
    return len(dirs), fa, fb, point, lo, hi


def main() -> None:
    final_all = json.loads((COMET / "comet22_l2d2_sealed.json").read_text(encoding="utf-8"))
    units = json.loads((COMET / "d_clusters.json").read_text(encoding="utf-8"))
    files: dict[str, dict] = {}
    rows = []
    for system, name in SYSTEMS:
        if name not in files:
            with gzip.open(COMET / name, "rt", encoding="utf-8") as fh:
                files[name] = json.load(fh)
        for st in ("D-real", "D-synth"):
            other, final = files[name][f"{system}.{st}"], final_all[f"L2D2.{st}"]
            for which, label in POOLS:
                n, fa, fb, pt, lo, hi = paired(final, other, units[st], which, 0)
                if st == "D-synth":
                    _, _, _, _, llo, lhi = paired(final, other, units[st], which, 1)
                    if (lhi - llo) > (hi - lo):
                        lo, hi = llo, lhi
                rows.append(
                    {
                        "system": system,
                        "set": st,
                        "pool": label,
                        "directions": n,
                        "final": round(fa, 4),
                        "system_score": round(fb, 4),
                        "difference": round(pt, 4),
                        "lower": round(lo, 4),
                        "upper": round(hi, 4),
                    }
                )
                print(f"{st} | {system} | {label} | {n} | {fa:.4f} | {fb:.4f} | {pt:+.4f} | [{lo:+.4f}, {hi:+.4f}]")
    OUT.write_text(json.dumps(rows, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
