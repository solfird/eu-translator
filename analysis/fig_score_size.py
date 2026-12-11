"""Report figure: chrF++ on the sealed legal set against active parameters per token.

Every system is scored on all 23 directions, English into each other EU language: the mean over
directions of the per-direction chrF++ of the sealed legal set (set B). OVH's translation model
covers 11 of the 23, so it has no 23-direction mean and is not shown (it stays in the tables).
Same data and systems as the card figure notes/release/hf-card/score_vs_size.png.

Sources (all read here, nothing typed):
  results/sealed/final/per_direction.csv             final model, set B per direction
  results/sealed/vs-ovh-eurollm/per_direction.csv    EuroLLM-9B (E9)
  results/sealed/vs-qwen-gemma/per_direction.csv     Qwen3.8-27B (QW), Gemma-4-26B-A4B (GM)
  results/sealed/vs-nllb/per_direction.csv           NLLB-200-distilled-1.3B (NG13), placed at 1.3 B
                                                     (dense, every parameter active)
  results/sealed/vs-eurollm-1.7b/per_direction.csv   EuroLLM-1.7B-Instruct (E17), placed at 1.657 B
                                                     (dense, every parameter active, from its model card)
Active parameters:
  results/params/tensors.tsv and config.json (the base model's tensors; ours and OVH's
    translation model share this architecture): active per token without embedding table and output layer
  results/params/comparators.json (EuroLLM-9B: dense 9.153B parameters, from its technical report;
    Qwen3.8-27B and Gemma-4-26B-A4B active parameters, from their model cards)

Writes figures/fig_score_size.{png,svg,pdf}: vector PDF, TrueType fonts embedded, STIX Two Text.
Run from the repository root:
    uv run --no-project --with matplotlib==3.10.7 python analysis/fig_score_size.py
"""

from __future__ import annotations

import csv
import json
import math
import re
from pathlib import Path
from statistics import mean

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import FixedLocator, NullLocator

plt.rcParams.update(
    {
        "font.family": "serif",
        "font.serif": ["STIX Two Text", "STIXGeneral", "DejaVu Serif"],
        "mathtext.fontset": "stix",
        "pdf.fonttype": 42,
        "svg.fonttype": "path",
        "svg.hashsalt": "eu-translator",
    }
)

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures"
SEALED = ROOT / "results/sealed"
HF = ROOT / "results/params"
BLUE, ORANGE, INK, GRID, SURFACE = "#2a78d6", "#eb6834", "#1f2933", "#d9dde3", "#ffffff"
LEADER = "#8a94a3"


def rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def set_b(path: Path, value: str, system: str | None = None) -> dict[str, float]:
    out = {}
    for r in rows(path):
        if r["set"] != "B" or r["direction"] == "POOLED":
            continue
        if system is not None and r["system"] != system:
            continue
        out[r["direction"]] = float(r[value])
    return out


def active_ours() -> float:
    """Active parameters per token of the base architecture, embedding table and output layer included."""
    cfg = json.loads((HF / "config.json").read_text(encoding="utf-8"))
    total = routed = outer = 0
    for line in (HF / "tensors.tsv").read_text(encoding="utf-8").splitlines():
        fields = line.split("\t")
        name, shape = fields[0], fields[2] if len(fields) > 2 else ""
        n = math.prod(int(x) for x in shape.split("x")) if shape else 1
        total += n
        if ".mlp.experts." in name:
            routed += n
        if name in ("model.embedding.weight", "lm_head.weight"):
            outer += n
    share = cfg["moe_num_active_experts"] / cfg["moe_num_routed_experts"]
    active = total - routed + round(routed * share)
    print(
        f"base tensors: total {total:,}, routed {routed:,}, active with embedding and output {active:,}, "
        f"without {active - outer:,}"
    )
    return active / 1e9


def active_others() -> dict[str, float]:
    cmp = json.loads((HF / "comparators.json").read_text(encoding="utf-8"))
    note = cmp["EuroLLM-9B"]["note"]
    m = re.search(r"dense ([0-9.]+)B parameters", note)
    assert m, "EuroLLM-9B parameter count not found"
    return {
        "QW": cmp["Qwen3.8-27B"]["active_params_b"],
        "GM": cmp["Gemma-4-26B-A4B"]["active_params_b"],
        "E17": cmp["EuroLLM-1.7B-Instruct"]["active_params_b"],
        "E9": float(m.group(1)),
    }


def main() -> None:
    OUT.mkdir(exist_ok=True)
    cmp_file = SEALED / "vs-ovh-eurollm/per_direction.csv"
    big_file = SEALED / "vs-qwen-gemma/per_direction.csv"
    per_dir = {
        "final": set_b(SEALED / "final/per_direction.csv", "chrf"),
        "E9": set_b(cmp_file, "chrf", "E9"),
        "QW": set_b(big_file, "chrf", "QW"),
        "GM": set_b(big_file, "chrf", "GM"),
        "NG": set_b(SEALED / "vs-nllb/per_direction.csv", "chrf", "NG13"),
        "E17": set_b(SEALED / "vs-eurollm-1.7b/per_direction.csv", "chrf", "E17"),
    }
    full = sorted(d for d in per_dir["final"] if d.startswith("en-"))
    assert len(full) == 23, full
    for k, v in per_dir.items():
        assert set(full) <= set(v), (k, sorted(set(full) - set(v)))
    score = {k: mean(v[d] for d in full) for k, v in per_dir.items()}
    expected = {"final": 72.52, "E9": 72.71, "NG": 71.98, "QW": 69.68, "GM": 65.83, "E17": 63.47}
    assert {k: round(v, 2) for k, v in score.items()} == expected, score

    ours = active_ours()
    others = active_others()
    systems = (
        # key, label, active (billions), color, filled (ours) or ring (others), label offset (points), ha
        ("final", "Final model", ours, BLUE, True, (26, 16), "left"),
        ("NG", "NLLB-200-distilled-1.3B", 1.3, ORANGE, False, (24, -20), "left"),
        ("E9", "EuroLLM-9B", others["E9"], ORANGE, False, (0, 11), "center"),
        ("E17", "EuroLLM-1.7B-Instruct", others["E17"], ORANGE, False, (11, 0), "left"),
        ("QW", "Qwen3.8-27B", others["QW"], ORANGE, False, (0, 11), "center"),
        ("GM", "Gemma-4-26B-A4B", others["GM"], ORANGE, False, (0, -14), "center"),
    )
    fig, ax = plt.subplots(figsize=(5.4, 3.4), dpi=250)
    fig.patch.set_facecolor(SURFACE)
    for key, label, x, color, filled, (dx, dy), ha in systems:
        y = score[key]
        print(f"{label}: active {x:.3f} B, chrF++ mean over 23 directions {y:.2f}")
        ax.plot(
            [x],
            [y],
            linestyle="none",
            marker="o",
            markersize=6 if filled else 9,
            markerfacecolor=color if filled else "none",
            markeredgecolor=SURFACE if filled else color,
            markeredgewidth=1.0 if filled else 1.2,
            zorder=4 if filled else 3,
        )
        ax.annotate(
            label,
            (x, y),
            xytext=(dx, dy),
            textcoords="offset points",
            ha=ha,
            va="center",
            color=INK,
            fontsize=8.5,
            arrowprops=(
                {"arrowstyle": "-", "color": LEADER, "linewidth": 0.7, "shrinkA": 1, "shrinkB": 5}
                if abs(dx) > 20
                else None
            ),
        )
    ax.set_xscale("log")
    ax.set_xlim(0.35, 50)
    ticks = [0.5, 1, 2, 5, 10, 20, 50]
    ax.xaxis.set_major_locator(FixedLocator(ticks))
    ax.xaxis.set_minor_locator(NullLocator())
    ax.set_xticklabels([f"{t:g}" for t in ticks])
    lo, hi = min(score.values()), max(score.values())
    ax.set_ylim(math.floor(lo - 0.8), math.ceil(hi + 0.8))
    ax.set_xlabel("Active parameters per token, billions (log scale)", color=INK, fontsize=9)
    ax.set_ylabel("chrF++, mean of 23 directions", color=INK, fontsize=9)
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(GRID)
    ax.tick_params(colors=INK, labelsize=8.5, length=0)
    handles = [
        Line2D([], [], linestyle="none", marker="o", markersize=6, color=BLUE, label="Our final model"),
        Line2D(
            [],
            [],
            linestyle="none",
            marker="o",
            markersize=9,
            markerfacecolor="none",
            markeredgecolor=ORANGE,
            markeredgewidth=1.2,
            label="Other systems",
        ),
    ]
    ax.legend(handles=handles, frameon=False, fontsize=8.5, loc="lower right", labelcolor=INK)
    fig.tight_layout()
    stable = {"svg": {"Date": None}, "pdf": {"CreationDate": None, "ModDate": None}}
    for ext in ("png", "svg", "pdf"):
        fig.savefig(OUT / f"fig_score_size.{ext}", facecolor=SURFACE, metadata=stable.get(ext))


if __name__ == "__main__":
    main()
