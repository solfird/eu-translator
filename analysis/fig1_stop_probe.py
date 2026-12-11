"""Figure 3 of the report: stop-probe failures by training step, the two DPO attempts of Run 3.

Reads the probe events of the two trainer step logs (results/stop-probe/)
and writes figures/fig1_stop_probe.{png,svg,pdf}.
The PDF is vector, with TrueType fonts embedded, in a Times-like serif to match the LaTeX text.
Run from the repository root:
    uv run --no-project --with matplotlib==3.10.7 python analysis/fig1_stop_probe.py
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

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
RUNS = (
    (
        "DPO with the Run 2 model as reference",
        ROOT / "results/stop-probe/attempt2_dpo.probe.jsonl",
        "#eb6834",
    ),
    (
        "Closing tokens masked, DPOP penalty",
        ROOT / "results/stop-probe/attempt3_masked_dpop.probe.jsonl",
        "#2a78d6",
    ),
)
INK, GRID, SURFACE = "#1f2933", "#d9dde3", "#ffffff"


def probes(path: Path) -> list[tuple[int, int]]:
    points = []
    for line in path.read_text(encoding="utf-8").split("\n"):
        if line.strip():
            rec = json.loads(line)
            if rec.get("event") == "probe":
                points.append((int(rec["step"]), int(rec["fail_count"])))
    return sorted(points)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    fig, ax = plt.subplots(figsize=(5.4, 2.9), dpi=250)
    fig.patch.set_facecolor(SURFACE)
    for label, path, color in RUNS:
        pts = probes(path)
        xs, ys = zip(*pts, strict=True)
        print(label, pts)
        ax.plot(
            xs,
            ys,
            color=color,
            linewidth=2,
            marker="o",
            markersize=5,
            markeredgecolor=SURFACE,
            markeredgewidth=1.5,
            label=label,
            solid_capstyle="round",
        )
        ax.annotate(
            f"{ys[-1]}",
            (xs[-1], ys[-1]),
            xytext=(6, 0),
            textcoords="offset points",
            va="center",
            color=INK,
            fontsize=9,
        )
    ax.set_xlabel("Training step", color=INK, fontsize=9)
    ax.set_ylabel("Rows of 1,000 that fail the stop probe", color=INK, fontsize=9)
    ax.set_ylim(0, 52)
    ax.set_xlim(-10, 660)
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(GRID)
    ax.tick_params(colors=INK, labelsize=8.5, length=0)
    ax.legend(frameon=False, fontsize=8.5, loc="upper right", labelcolor=INK)
    fig.tight_layout()
    stable = {"svg": {"Date": None}, "pdf": {"CreationDate": None, "ModDate": None}}
    for ext in ("png", "svg", "pdf"):
        fig.savefig(
            OUT / f"fig1_stop_probe.{ext}",
            facecolor=SURFACE,
            metadata=stable.get(ext),
        )


if __name__ == "__main__":
    main()
