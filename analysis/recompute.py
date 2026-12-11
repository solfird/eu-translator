"""Recompute the claims of the report from the stored result files of this repository.

The claims: the final model against EuroLLM-9B, NLLB-200-distilled-1.3B, OVH's translation model, Qwen3.8-27B
and Gemma-4-26B-A4B on new EU law (chrF++ with paired intervals, COMET-22) and on the other sealed sets
(formatted documents with layout kept, Tatoeba sentences, model-written sentences); Maltese and Irish on new EU
law; the stop-probe reproduction; the cost under 500 USD; the active-parameter counts; the sealing and the
leave-out lists. EuroLLM-1.7B-Instruct, NLLB-200-distilled-1.3B and Tower-Plus-2B (on its 13 languages) on every
sealed set they can translate, with COMET-22 and the output checks (results/sealed/vs-eurollm-1.7b, vs-nllb,
vs-tower-plus-2b, off-target, comet22); and the claims of the abstract that rest on the signs of those intervals.

Every value is read from a file under results/ or seals/ and formatted as the report prints it. The output is
results/report_numbers.csv (table, row, column, value), with the same keys as analysis/report_values.csv,
which holds the report's values as published. analysis/check_report.py compares the two.

Names in the result files are the study's working names; README.md maps them: L2D2 = final model,
A2 or A2V = OVH's translation model, E9 or EU9B = EuroLLM-9B, QW or QW27 = Qwen3.8-27B, GM or GM26 =
Gemma-4-26B-A4B, NG13 = NLLB-200-distilled-1.3B, E17 or EU17 = EuroLLM-1.7B-Instruct, TP2B = Tower-Plus-2B.

Run from the repository root:
    uv run --no-project python analysis/recompute.py
Needs Python 3.12 or later and nothing outside the standard library.
"""

from __future__ import annotations

import csv
import gzip
import json
import math
from collections import defaultdict
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "results"
SEALED = RES / "sealed"
OUT = RES / "report_numbers.csv"
COMET_NAMES = {"A2": "OVH translation model", "E9": "EuroLLM-9B", "QW27": "Qwen3.8-27B", "GM26": "Gemma-4-26B-A4B"}
NEW_NAMES = {"EU17": "EuroLLM-1.7B-Instruct", "NG13": "NLLB-200-distilled-1.3B", "TP2B": "Tower-Plus-2B"}
TABLE3_COLS = {2: "B", 3: "C", 4: "D-real", 5: "D-synth"}
# Raw values of the cells of Tables 3 and 4, for the count of the COMET-22 paragraph: (system, column) -> value.
CHRF_CELLS: dict[tuple[str, int], tuple[float, float, float]] = {}
COMET_CELLS: dict[tuple[str, int], float] = {}

rows_out: list[tuple[str, str, int, str]] = []


def put(table: str, row: str, col: int, value: str) -> None:
    rows_out.append((table, row, col, value))


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def half_up(x: float, nd: int) -> float:
    """Round as the report does (Python's round, applied to the stored float)."""
    return round(x, nd)


def f(x: float, nd: int = 2) -> str:
    return f"{half_up(x, nd):.{nd}f}"


def s(x: float, nd: int = 2) -> str:
    """Signed, as the report prints differences; an exact zero after rounding has no sign."""
    r = half_up(x, nd)
    if r == 0:
        return f"{0:.{nd}f}"
    return f"{r:+.{nd}f}"


def interval(lo: float, hi: float, nd: int = 2) -> str:
    return f"[{s(lo, nd)}, {s(hi, nd)}]"


def pct(x: float, nd: int = 1) -> str:
    return f"{f(100 * x, nd)} percent"


# ---------------------------------------------------------------- active parameters
def active_parameters() -> dict[str, str]:
    cfg = read_json(RES / "params/config.json")
    total = routed = outer = 0
    for line in (RES / "params/tensors.tsv").read_text(encoding="utf-8").splitlines():
        fields = line.split("\t")
        name, shape = fields[0], fields[2] if len(fields) > 2 else ""
        n = math.prod(int(x) for x in shape.split("x")) if shape else 1
        total += n
        if ".mlp.experts." in name:
            routed += n
        if name in ("model.embedding.weight", "lm_head.weight"):
            outer += n
    active = total - routed + round(routed * cfg["moe_num_active_experts"] / cfg["moe_num_routed_experts"])
    cmp = read_json(RES / "params/comparators.json")

    def dense(name: str) -> str:
        return f"{cmp[name]['active_params_b']:.1f}"

    gm = cmp["Gemma-4-26B-A4B"]
    return {
        "ours": f"~{active / 1e9:.1f} of {total / 1e9:.1f}",
        "ours_without_outer_b": f"{(active - outer) / 1e9:.1f}",
        "E9": dense("EuroLLM-9B"),
        "NG": dense("NLLB-200-distilled-1.3B"),
        "QW": dense("Qwen3.8-27B"),
        "GM": f"{gm['active_params_b']:.1f} of {gm['total_params_b']:.1f}",
    }


# ---------------------------------------------------------------- sealed sets
def per_dir(path: Path, system: str | None, value: str, set_name: str = "B") -> dict[str, float]:
    out = {}
    for r in read_csv(path):
        if r["set"] != set_name or r["direction"] == "POOLED":
            continue
        if system is not None and r.get("system") != system:
            continue
        out[r["direction"]] = float(r[value])
    return out


def sealed_tables(params: dict[str, str]) -> None:
    final = read_json(SEALED / "final/summary.json")
    cmp = read_json(SEALED / "vs-ovh-eurollm/summary.json")
    big = read_json(SEALED / "vs-qwen-gemma/summary.json")
    nllb = read_json(SEALED / "vs-nllb/summary.json")
    every = read_json(SEALED / "everyday/summary.json")
    every_cmp = read_json(SEALED / "everyday-vs-systems/summary.json")

    # Means over directions, set B, English into 23 (Table 1, Figure 1).
    b_final = per_dir(SEALED / "final/per_direction.csv", None, "chrf")
    b_e9 = per_dir(SEALED / "vs-ovh-eurollm/per_direction.csv", "E9", "chrf")
    b_a2 = per_dir(SEALED / "vs-ovh-eurollm/per_direction.csv", "A2", "chrf")
    b_qw = per_dir(SEALED / "vs-qwen-gemma/per_direction.csv", "QW", "chrf")
    b_gm = per_dir(SEALED / "vs-qwen-gemma/per_direction.csv", "GM", "chrf")
    b_ng = per_dir(SEALED / "vs-nllb/per_direction.csv", "NG13", "chrf")
    full = sorted(b_final)
    assert len(full) == 23 and all(set(full) <= set(d) for d in (b_e9, b_qw, b_gm, b_ng)), full
    m23 = {
        k: mean(v[d] for d in full)
        for k, v in {"final": b_final, "E9": b_e9, "QW": b_qw, "GM": b_gm, "NG": b_ng}.items()
    }
    fb = final["sets"]["B"]
    assert abs(m23["final"] - fb["pooled"]) < 1e-9
    put(
        "card:headline",
        "final model, legal text, chrF++ (95% interval)",
        1,
        f"{f(fb['pooled'])} [{f(fb['lower'])}, {f(fb['upper'])}]",
    )
    shared11 = sorted(b_a2)
    a2_final = mean(b_final[d] for d in shared11)
    a2_mean = mean(b_a2.values())

    pb = cmp["sets"]["B"]["paired"]
    comet = read_json(SEALED / "comet22/comet22_sealed_report.json")["tables"]

    def comet_against(set_name: str, system: str) -> dict:
        for e in comet[set_name]["l2d2_against"]:
            if e["system"] == system:
                return e
        raise KeyError((set_name, system))

    # Table 1 (tab:summary)
    t = "tab:summary"
    put(t, "Final model", 1, params["ours"])
    put(t, "Final model", 2, f(m23["final"]))
    put(t, "Final model", 4, f(comet["B"]["systems"]["L2D2"]["pooled"], 4))
    put(t, "EuroLLM-9B", 1, params["E9"])
    put(t, "EuroLLM-9B", 2, f(m23["E9"]))
    e = pb["E9"]
    put(t, "EuroLLM-9B", 3, f"{s(e['difference'])} {interval(e['lower'], e['upper'])}")
    put(t, "EuroLLM-9B", 4, f(comet["B"]["systems"]["E9"]["pooled"], 4))
    put(t, "NLLB-200-distilled-1.3B", 1, params["NG"])
    put(t, "NLLB-200-distilled-1.3B", 2, f(m23["NG"]))
    n = nllb["paired"]["pooled"]
    put(t, "NLLB-200-distilled-1.3B", 3, f"{s(n['l2d2_minus_ng13'])} {interval(n['lower'], n['upper'])}")
    put(t, "OVH translation model", 1, params["ours"])
    put(t, "OVH translation model", 2, f"{f(a2_mean)} ({f(a2_final)})")
    e = pb["A2"]
    put(t, "OVH translation model", 3, f"{s(e['difference'])} {interval(e['lower'], e['upper'])}")
    ca2 = comet_against("B", "A2")
    put(t, "OVH translation model", 4, f"{f(ca2['system_pooled'], 4)} ({f(ca2['l2d2_pooled'], 4)})")
    for key, name, csys in (("QW", "Qwen3.8-27B", "QW27"), ("GM", "Gemma-4-26B-A4B", "GM26")):
        put(t, name, 1, params[key])
        put(t, name, 2, f(m23[key]))
        e = big["paired"][f"{key}:B"]
        put(t, name, 3, f"{s(e['pooled'])} {interval(e['lower'], e['upper'])}")
        put(t, name, 4, f(comet["B"]["systems"][csys]["pooled"], 4))

    # Table 3 (tab:sealed): final model minus each system on the five sealed sets.
    t = "tab:sealed"
    put(t, "Final model, chrF++", 1, params["ours"])
    for col, set_name in ((2, "B"), (3, "C")):
        put(t, "Final model, chrF++", col, f(cmp["sets"][set_name]["paired"]["E9"]["l2d2_mean"]))
    pooled_every = {p["set"]: p for p in every["pooled"] if p["directions"] in (10, 44) and "all" in p["label"]}
    put(t, "Final model, chrF++", 4, f(pooled_every["D-real"]["mean"]))
    put(t, "Final model, chrF++", 5, f(pooled_every["D-synth"]["mean"]))

    def d_rows(system: str) -> dict[str, dict]:
        for p in every_cmp["paired"]:
            if p["system"] == system:
                return {
                    r["set"]: r
                    for r in p["rows"]
                    if r.get("pooled") and str(r["direction"]).startswith("all directions")
                }
        raise KeyError(system)

    def row_cells(label: str, bce: list[tuple[float, float, float] | None], d_sys: str | None) -> None:
        for col, v in zip((2, 3), bce, strict=True):
            if v is None:
                continue
            CHRF_CELLS[(label, col)] = v
            put(t, label, col, s(v[0]))
            put(t, f"{label} / interval", col, interval(v[1], v[2]))
        if d_sys is not None:
            d = d_rows(d_sys)
            for col, set_name in ((4, "D-real"), (5, "D-synth")):
                r = d[set_name]
                CHRF_CELLS[(label, col)] = (r["difference"], r["quoted_lower"], r["quoted_upper"])
                put(t, label, col, s(r["difference"]))
                put(t, f"{label} / interval", col, interval(r["quoted_lower"], r["quoted_upper"]))

    def cmp3(system: str) -> list[tuple[float, float, float]]:
        out = []
        for set_name in ("B", "C"):
            p = cmp["sets"][set_name]["paired"][system]
            out.append((p["difference"], p["lower"], p["upper"]))
        return out

    def big3(system: str) -> list[tuple[float, float, float]]:
        out = []
        for set_name in ("B", "C"):
            p = big["paired"][f"{system}:{set_name}"]
            out.append((p["pooled"], p["lower"], p["upper"]))
        return out

    put(t, "OVH translation model", 1, params["ours"])
    row_cells("OVH translation model", cmp3("A2"), "A2V")
    put(t, "EuroLLM-9B", 1, params["E9"])
    row_cells("EuroLLM-9B", cmp3("E9"), "EU9B")
    put(t, "Qwen3.8-27B", 1, params["QW"])
    row_cells("Qwen3.8-27B", big3("QW"), "QW27")
    put(t, "Gemma-4-26B-A4B", 1, params["GM"])
    row_cells("Gemma-4-26B-A4B", big3("GM"), "GM26")
    put(t, "NLLB-200-distilled-1.3B", 1, params["NG"])
    row_cells("NLLB-200-distilled-1.3B", [(n["l2d2_minus_ng13"], n["lower"], n["upper"]), None], None)
    # Text of Section 3: NLLB-200-distilled-1.3B per language, Croatian left out.
    ng_dirs = nllb["paired"]["directions"]
    ahead = sum(1 for v in ng_dirs.values() if v[1] > 0)
    behind = sum(1 for v in ng_dirs.values() if v[2] < 0)
    put("text:nllb", "languages ahead / behind / level", 1, f"{ahead} / {behind} / {len(ng_dirs) - ahead - behind}")
    put("text:nllb", "Maltese, NLLB lead", 1, f(-ng_dirs["mt"][0]))
    no_hr = [d for d in full if d != "en-hr"]
    put(
        "text:nllb",
        "without Croatian, final / NLLB",
        1,
        f"{f(mean(b_final[d] for d in no_hr))} / {f(mean(b_ng[d] for d in no_hr))}",
    )
    # Table 4 (tab:comet), recomputed from the per-segment COMET-22 scores (no text in those files).
    t = "tab:comet"
    seg = read_json(SEALED / "comet22/comet22_l2d2_sealed.json")
    with gzip.open(SEALED / "comet22/comet22_other_systems_sealed.json.gz", "rt", encoding="utf-8") as fh:
        seg.update(json.load(fh))

    def by_direction(system: str, set_name: str) -> dict[str, float]:
        groups: dict[str, list[float]] = defaultdict(list)
        for key, v in seg[f"{system}.{set_name}"].items():
            groups[key.rsplit("|", 1)[-1]].append(v)
        return {d: mean(v) for d, v in groups.items()}

    cols = ((1, "B"), (2, "C"), (3, "D-real"), (4, "D-synth"))
    for col, set_name in cols:
        mine = by_direction("L2D2", set_name)
        pooled = mean(mine.values())
        assert abs(pooled - comet[set_name]["systems"]["L2D2"]["pooled"]) < 1e-9, set_name
        put(t, "Final model, pooled score", col, f(pooled, 4))
    for label, csys in (
        ("OVH translation model", "A2"),
        ("EuroLLM-9B", "E9"),
        ("Qwen3.8-27B", "QW27"),
        ("Gemma-4-26B-A4B", "GM26"),
    ):
        for col, set_name in cols:
            mine, theirs = by_direction("L2D2", set_name), by_direction(csys, set_name)
            common = sorted(set(mine) & set(theirs))
            diff = mean(mine[d] for d in common) - mean(theirs[d] for d in common)
            assert abs(diff - comet_against(set_name, csys)["l2d2_minus_system"]) < 1e-9, (csys, set_name)
            COMET_CELLS[(label, col)] = diff
            put(t, label, col, s(diff, 4))
    # Paired intervals on the two EU sets, from analysis/comet_intervals.py (needs numpy, so stored).
    lines = (SEALED / "comet22/comet22_intervals.txt").read_text(encoding="utf-8").splitlines()[2:]
    for line in lines:
        set_name, label, _k, _n, _fa, _fb, point, lo, hi, _ex = (x.strip() for x in line.split("|"))
        if label in NEW_NAMES.values():
            continue  # read in new_comparators()
        col = {"B": 1, "C": 2}[set_name]
        assert point == s(
            comet_against(set_name, {v: k for k, v in COMET_NAMES.items()}[label])["l2d2_minus_system"], 4
        )
        put(t, f"{label} / interval", col, interval(float(lo), float(hi), 4))

    # Table 5 (tab:layout)
    t = "tab:layout"
    put(t, "Final model", 1, pct(big["gate_c"]["L2D2"]["pass"]))
    put(t, "Qwen3.8-27B", 1, pct(big["gate_c"]["QW"]["pass"]))
    gate = {r["system"]: float(r["gate_pass"]) for r in read_csv(SEALED / "vs-ovh-eurollm/gate.csv")}
    put(t, "OVH translation model", 1, pct(gate["A2"]))
    put(t, "EuroLLM-9B", 1, pct(gate["E9"]))
    put(t, "Gemma-4-26B-A4B", 1, pct(big["gate_c"]["GM"]["pass"]))

    # Table B1 (tab:checks), set B.
    t = "tab:checks"
    sysb = cmp["sets"]["B"]["systems"]
    for label, key in (("Final model", "L2D2"), ("OVH translation model", "A2"), ("EuroLLM-9B", "E9")):
        v = sysb[key]
        put(t, label, 1, f"{v['requests']:,}")
        put(t, label, 2, str(v["empty"]))
        put(t, label, 3, str(v["cut"]))
        put(t, label, 4, f"{v['copied']:,}")
    big_counts = {r["system"]: r for r in read_csv(SEALED / "vs-qwen-gemma/per_direction.csv") if r["set"] == "B"}
    for label, key in (("Qwen3.8-27B", "QW"), ("Gemma-4-26B-A4B", "GM")):
        dirs = [
            r
            for r in read_csv(SEALED / "vs-qwen-gemma/per_direction.csv")
            if r["set"] == "B" and r["system"] == key and r["direction"] != "POOLED"
        ]
        v = big["sets"]["B"][key]
        put(t, label, 1, f"{v['requests_after']:,}")
        put(t, label, 2, str(sum(int(r["empty"]) for r in dirs)))
        put(t, label, 3, str(sum(int(r["cut"]) for r in dirs)))
        put(t, label, 4, f"{sum(int(r['copied']) for r in dirs):,}")
    assert big_counts
    for label, key in (("Final model", "L2D2"), ("Qwen3.8-27B", "QW"), ("Gemma-4-26B-A4B", "GM")):
        put(t, label, 5, f"{f(100 * big['sets']['B'][key]['langid']['POOLED']['excess_off_vs_reference'])} percent")

    # Table 6 (tab:mtga), new EU law columns: set B, en-mt and en-ga.
    t = "tab:mtga"
    sealed_cols = {
        "Final model": b_final,
        "EuroLLM-9B": b_e9,
        "Qwen3.8-27B": b_qw,
        "Gemma-4-26B-A4B": b_gm,
    }
    for label, d in sealed_cols.items():
        put(t, label, 2, f(d["en-mt"]))
        put(t, label, 4, f(d["en-ga"]))


# ---------------------------------------------------------------- spend, stop probe, test sets
def spend_tables() -> None:
    rows = read_csv(RES / "spend/spend_classification.csv")
    by = defaultdict(float)
    for r in rows:
        by[r["category"]] += float(r["usd"])
    t = "tab:spend"
    labels = {
        "data generation": "Data generation: teacher translations, synthetic training rows, preference pairs",
        "training": "Training: every training run on rented GPUs, rehearsals and stopped runs included",
        "evaluation": (
            "Evaluation: scoring and COMET-22 runs, comparator runs, the model-written test set, sealed reads"
        ),
        "judges": "Judges: judge-model calls",
    }
    for key, label in labels.items():
        put(t, label, 1, f(by[key]))
    put(t, "Total on the ledgers", 1, f(sum(by.values())))


def eurollm_1_7b() -> None:
    """EuroLLM-1.7B-Instruct on new EU law (set B), English into 23 languages, paired with the final model."""
    e = read_json(SEALED / "vs-eurollm-1.7b/summary.json")
    sysm, pr = e["systems"]["E17"], e["paired"]
    final_b = per_dir(SEALED / "final/per_direction.csv", None, "chrf")
    assert abs(e["systems"]["L2D2"]["pooled"] - mean(final_b.values())) < 1e-9
    dirs = {d: v[0] for d, v in sysm["directions"].items()}
    assert abs(mean(dirs.values()) - sysm["pooled"]) < 1e-9 and len(dirs) == 23
    p = pr["pooled"]
    ahead = sum(1 for v in pr["directions"].values() if v[1] > 0)
    params = f"{read_json(RES / 'params/comparators.json')['EuroLLM-1.7B-Instruct']['active_params_b']:.2f}"
    name = "EuroLLM-1.7B-Instruct"
    put("tab:summary", name, 1, params)
    put("tab:summary", name, 2, f(sysm["pooled"]))
    put("tab:summary", name, 3, f"{s(p['l2d2_minus_eu17'])} {interval(p['lower'], p['upper'])}")
    put("tab:sealed", name, 1, params)
    put("tab:sealed", name, 2, s(p["l2d2_minus_eu17"]))
    put("tab:sealed", f"{name} / interval", 2, interval(p["lower"], p["upper"]))
    put("tab:checks", name, 1, f"{sysm['requests_kept']:,}")
    put("tab:checks", name, 2, str(sysm["empty"]))
    put("tab:checks", name, 3, f"{sysm['cut']:,}")
    put("tab:checks", name, 4, f"{sysm['copied']:,}")
    put(
        "text:eurollm-1.7b",
        "final model minus EuroLLM-1.7B-Instruct, legal text",
        1,
        f"{f(p['l2d2_minus_eu17'])} ({f(p['lower'])} to {f(p['upper'])})",
    )
    put("text:eurollm-1.7b", "languages where the final model is ahead", 1, f"{ahead} of {len(pr['directions'])}")


def new_comparators(params: dict[str, str]) -> None:
    """EuroLLM-1.7B-Instruct (E17), NLLB-200-distilled-1.3B (NG13) and Tower-Plus-2B (TP2B, its 13 languages) on the
    sets the legal-text reads did not cover: formatted documents (not NG13), Tatoeba and model-written sentences,
    COMET-22 on every set they were read on, the output checks; then the counts and lists of the prose and abstract."""
    cmp_ = read_json(RES / "params/comparators.json")
    tp_params = f"{cmp_['Tower-Plus-2B']['active_params_b']:.1f}"
    e17_b = read_json(SEALED / "vs-eurollm-1.7b/summary.json")
    e17_c = read_json(SEALED / "vs-eurollm-1.7b/formatted/summary.json")["sets"]["C"]
    nllb = read_json(SEALED / "vs-nllb/summary.json")
    tp_b = read_json(SEALED / "vs-tower-plus-2b/legal/summary.json")
    tp_c = read_json(SEALED / "vs-tower-plus-2b/formatted/summary.json")["sets"]["C"]
    final_b = per_dir(SEALED / "final/per_direction.csv", None, "chrf")

    def d_paired(folder: str, system: str) -> dict[str, dict]:
        for p in read_json(SEALED / folder / "summary.json")["paired"]:
            if p["system"] == system:
                return {(r["set"], str(r["direction"])): r for r in p["rows"]}
        raise KeyError(system)

    d = {
        "E17": d_paired("vs-eurollm-1.7b/everyday", "EU17"),
        "NG13": d_paired("vs-nllb/everyday", "NG13"),
        "TP2B": d_paired("vs-tower-plus-2b/everyday", "TP2B"),
    }
    # Each D read also carries EuroLLM-9B, the reproduction of the published block: it must equal the stored one.
    e9_published = {
        (r["set"], str(r["direction"])): r
        for p in read_json(SEALED / "everyday-vs-systems/summary.json")["paired"]
        if p["system"] == "EU9B"
        for r in p["rows"]
    }
    for folder in ("vs-eurollm-1.7b/everyday", "vs-nllb/everyday", "vs-tower-plus-2b/everyday"):
        assert d_paired(folder, "EU9B") == e9_published, folder

    def d_all(sys_key: str, set_name: str) -> dict:
        rows = [r for (st, lab), r in d[sys_key].items() if st == set_name and lab.startswith("all directions")]
        assert len(rows) == 1 and rows[0]["pooled"], (sys_key, set_name)
        return rows[0]

    # TP2B on legal text, its 13 languages: the stored means equal the means of the stored directions.
    tp = tp_b["systems"]["TP2B"]
    tp_final13 = mean(final_b[f"en-{x}"] for x in tp["directions"])
    assert abs(tp_final13 - tp_b["systems"]["L2D2"]["pooled"]) < 1e-9
    assert abs(mean(v[0] for v in tp["directions"].values()) - tp["pooled"]) < 1e-9
    tpp = tp_b["paired"]["pooled"]
    assert abs((tp_b["systems"]["L2D2"]["pooled"] - tp["pooled"]) - tpp["l2d2_minus_tp2b"]) < 1e-9

    # Table 3 (tab:sealed)
    t = "tab:sealed"
    e17p = e17_b["paired"]["pooled"]
    cells = {
        "EuroLLM-1.7B-Instruct": {
            2: (e17p["l2d2_minus_eu17"], e17p["lower"], e17p["upper"]),
            3: tuple(e17_c["paired"]["EU17"][k] for k in ("difference", "lower", "upper")),
        },
        "NLLB-200-distilled-1.3B": {},
        "Tower-Plus-2B": {
            2: (tpp["l2d2_minus_tp2b"], tpp["lower"], tpp["upper"]),
            3: tuple(tp_c["paired"]["TP2B"][k] for k in ("difference", "lower", "upper")),
        },
    }
    for label, key in (
        ("EuroLLM-1.7B-Instruct", "E17"),
        ("NLLB-200-distilled-1.3B", "NG13"),
        ("Tower-Plus-2B", "TP2B"),
    ):
        for col, set_name in ((4, "D-real"), (5, "D-synth")):
            r = d_all(key, set_name)
            cells[label][col] = (r["difference"], r["quoted_lower"], r["quoted_upper"])
    put(t, "Tower-Plus-2B", 1, tp_params)
    for label, by_col in cells.items():
        for col, v in by_col.items():
            CHRF_CELLS[(label, col)] = v
            if (label, col) == ("EuroLLM-1.7B-Instruct", 2):
                continue  # put by eurollm_1_7b()
            put(t, label, col, s(v[0]))
            put(t, f"{label} / interval", col, interval(v[1], v[2]))
    nb = nllb["paired"]["pooled"]
    CHRF_CELLS[("NLLB-200-distilled-1.3B", 2)] = (nb["l2d2_minus_ng13"], nb["lower"], nb["upper"])

    # Table 1 (tab:summary), chrF++ of Tower-Plus-2B; COMET-22 column below.
    t = "tab:summary"
    put(t, "Tower-Plus-2B", 1, tp_params)
    put(t, "Tower-Plus-2B", 2, f"{f(tp['pooled'])} ({f(tp_final13)})")
    put(t, "Tower-Plus-2B", 3, f"{s(tpp['l2d2_minus_tp2b'])} {interval(tpp['lower'], tpp['upper'])}")

    # COMET-22 (Tables 1 and 4), from the per-segment scores, checked against the stored reads.
    seg = read_json(SEALED / "comet22/comet22_l2d2_sealed.json")
    with gzip.open(SEALED / "comet22/comet22_new_systems_sealed.json.gz", "rt", encoding="utf-8") as fh:
        seg.update(json.load(fh))
    stored = {(r["system"], r["set"]): r for r in read_json(SEALED / "comet22/comet22_new_systems_report.json")["rows"]}

    def by_direction(run: str) -> dict[str, float]:
        groups: dict[str, list[float]] = defaultdict(list)
        for key, v in seg[run].items():
            groups[key.rsplit("|", 1)[-1]].append(v)
        return {k: mean(v) for k, v in groups.items()}

    def comet(system: str, set_name: str) -> tuple[float, float, float]:
        mine, theirs = by_direction(f"L2D2.{set_name}"), by_direction(f"{system}.{set_name}")
        common = sorted(set(mine) & set(theirs))
        fa, fb = mean(mine[x] for x in common), mean(theirs[x] for x in common)
        r = stored[(system, set_name)]
        assert abs(fa - r["final"]) < 1e-9 and abs(fb - r["system_pooled"]) < 1e-9, (system, set_name)
        return fa, fb, fa - fb

    ci_lines = (SEALED / "comet22/comet22_intervals.txt").read_text(encoding="utf-8").splitlines()[2:]
    ci = {}
    for line in ci_lines:
        set_name, label, _k, _n, _fa, _fb, point, lo, hi, _ex = (x.strip() for x in line.split("|"))
        ci[(label, set_name)] = (point, float(lo), float(hi))
    d_ci = {
        (r["system"], r["set"]): r
        for r in read_json(SEALED / "comet22/comet22_d_intervals.json")
        if r["pool"] == "all directions"
    }
    sets_of = {
        "EU17": ("B", "C", "D-real", "D-synth"),
        "NG13": ("B", "D-real", "D-synth"),
        "TP2B": ("B", "C", "D-real", "D-synth"),
    }
    col_of = {"B": 1, "C": 2, "D-real": 3, "D-synth": 4}
    t = "tab:comet"
    for key, label in NEW_NAMES.items():
        for set_name in sets_of[key]:
            fa, fb, diff = comet(key, set_name)
            col = col_of[set_name]
            COMET_CELLS[(label, col)] = diff
            put(t, label, col, s(diff, 4))
            if set_name in ("B", "C"):
                point, lo, hi = ci[(label, set_name)]
                assert point == s(diff, 4), (key, set_name)
            else:
                r = d_ci[(key, set_name)]
                assert f"{r['difference']:+.4f}" == s(diff, 4) and r["final"] == round(fa, 4), (key, set_name)
                lo, hi = r["lower"], r["upper"]
            put(t, f"{label} / interval", col, interval(lo, hi, 4))
            if set_name == "B":
                tb = f(fb, 4) if key != "TP2B" else f"{f(fb, 4)} ({f(fa, 4)})"
                put("tab:summary", label, 4, tb)
    # EuroLLM-9B on the two sets of short sentences: its intervals, from the same script.
    for set_name in ("D-real", "D-synth"):
        r = d_ci[("E9", set_name)]
        assert f"{r['difference']:+.4f}" == s(COMET_CELLS[("EuroLLM-9B", col_of[set_name])], 4)
        put(t, "EuroLLM-9B / interval", col_of[set_name], interval(r["lower"], r["upper"], 4))
    comet_intervals = {(lab, col_of[st]): (lo, hi) for (lab, st), (_p, lo, hi) in ci.items()}
    for (key, st), r in d_ci.items():
        label = {"E9": "EuroLLM-9B", **NEW_NAMES}[key]
        comet_intervals[(label, col_of[st])] = (r["lower"], r["upper"])

    # Table 5 (tab:layout)
    put("tab:layout", "EuroLLM-1.7B-Instruct", 1, pct(e17_c["systems"]["EU17"]["gate_pass"]))
    put("tab:layout", "Tower-Plus-2B", 1, pct(tp_c["systems"]["TP2B"]["gate_pass"]))
    for c in (e17_c, tp_c):
        assert (
            c["systems"]["L2D2"]["gate_pass"]
            == read_json(SEALED / "vs-qwen-gemma/summary.json")["gate_c"]["L2D2"]["pass"]
        )

    # Table 6 (tab:mtga), new EU law columns.
    b_ng = per_dir(SEALED / "vs-nllb/per_direction.csv", "NG13", "chrf")
    b_e17 = per_dir(SEALED / "vs-eurollm-1.7b/per_direction.csv", "E17", "chrf")
    for label, dd in (("NLLB-200-distilled-1.3B", b_ng), ("EuroLLM-1.7B-Instruct", b_e17)):
        put("tab:mtga", label, 2, f(dd["en-mt"]))
        put("tab:mtga", label, 4, f(dd["en-ga"]))

    # Table B1 (tab:checks): NLLB-200-distilled-1.3B and Tower-Plus-2B counts; off-target column for four systems.
    t = "tab:checks"
    ng = nllb["systems"]["NG13"]
    ng_rows = [
        r
        for r in read_csv(SEALED / "vs-nllb/per_direction.csv")
        if r["system"] == "NG13" and r["set"] == "B" and r["direction"].startswith("en-")
    ]
    assert len(ng_rows) == 23
    put(t, "NLLB-200-distilled-1.3B", 1, f"{sum(int(r['items']) for r in ng_rows):,}")
    put(t, "NLLB-200-distilled-1.3B", 2, str(ng["empty"]))
    put(t, "NLLB-200-distilled-1.3B", 3, str(ng["cut"]))
    put(t, "NLLB-200-distilled-1.3B", 4, str(ng["copied"]))
    put(t, "Tower-Plus-2B", 1, f"{tp['requests_kept']:,}")
    put(t, "Tower-Plus-2B", 2, str(tp["empty"]))
    put(t, "Tower-Plus-2B", 3, str(tp["cut"]))
    put(t, "Tower-Plus-2B", 4, str(tp["copied"]))
    big = read_json(SEALED / "vs-qwen-gemma/summary.json")["sets"]["B"]
    for name in ("summary.json", "summary_tp2b.json"):
        off = read_json(SEALED / "off-target" / name)
        for gate_key, stored_key in (
            ("S2", "L2D2"),
            ("QW27", "QW"),
        ):  # S2: the final model's rows, under the gate's label
            g = off["gate"][gate_key]
            assert (
                g["reproduced"]
                and g["excess_off_vs_reference"] == big[stored_key]["langid"]["POOLED"]["excess_off_vs_reference"]
            )
        for key, label in (
            ("NG13", "NLLB-200-distilled-1.3B"),
            ("A2V", "OVH translation model"),
            ("EU17", "EuroLLM-1.7B-Instruct"),
            ("EU9B", "EuroLLM-9B"),
            ("TP2B", "Tower-Plus-2B"),
        ):
            if key in off["systems"]:
                put(t, label, 5, f"{f(100 * off['systems'][key]['excess_off_vs_reference'])} percent")

    # Prose of Section 3.
    e17 = e17_b["systems"]["E17"]
    n_b = e17["requests_kept"]
    final_cut = read_json(SEALED / "vs-ovh-eurollm/summary.json")["sets"]["B"]["systems"]["L2D2"]["cut"]
    put(
        "text:eurollm-1.7b",
        "cut at the token cap, legal text",
        1,
        f"{e17['cut']:,} of {n_b:,}, {f(100 * e17['cut'] / n_b, 1)} percent, against {final_cut}",
    )

    def ci_text(v: tuple[float, float, float], nd: int = 2, flip: bool = False) -> str:
        p, lo, hi = (-v[0], -v[2], -v[1]) if flip else v
        return f"{f(p, nd)} ({f(lo, nd)} to {f(hi, nd)})"

    def ci_signed(v: tuple[float, float, float]) -> str:
        return f"{s(v[0])} ({s(v[1])} to {s(v[2])})"

    for col, name in ((3, "formatted documents"), (4, "Tatoeba sentences"), (5, "model-written sentences")):
        put("text:eurollm-1.7b", f"lead on {name}", 1, ci_text(CHRF_CELLS[("EuroLLM-1.7B-Instruct", col)]))
    # Largest cut share on legal text of every system of Table B1 but EuroLLM-1.7B-Instruct.
    shares = []
    for v in read_json(SEALED / "vs-ovh-eurollm/summary.json")["sets"]["B"]["systems"].values():
        shares.append(v["cut"] / v["requests"])
    for key in ("QW", "GM"):
        rows = [
            r
            for r in read_csv(SEALED / "vs-qwen-gemma/per_direction.csv")
            if r["set"] == "B" and r["system"] == key and r["direction"] != "POOLED"
        ]
        shares.append(sum(int(r["cut"]) for r in rows) / big[key]["requests_after"])
    shares += [ng["cut"] / 104374, tp["cut"] / tp["requests_kept"]]
    assert sum(int(r["items"]) for r in ng_rows) == 104374
    put(
        "text:checks",
        "largest cut share on legal text, every system but EuroLLM-1.7B-Instruct",
        1,
        f"{f(100 * max(shares))} percent",
    )

    t = "text:nllb"
    for col, name in ((4, "Tatoeba sentences"), (5, "model-written sentences")):
        put(t, f"lead on {name}", 1, ci_text(CHRF_CELLS[("NLLB-200-distilled-1.3B", col)]))


    t = "text:tower"
    put(t, "legal text, final / Tower-Plus-2B, its 13 languages", 1, f"{f(tp_final13)} / {f(tp['pooled'])}")
    put(t, "legal text", 1, ci_signed(CHRF_CELLS[("Tower-Plus-2B", 2)]))
    put(t, "formatted documents", 1, ci_text(CHRF_CELLS[("Tower-Plus-2B", 3)]))
    put(t, "Tatoeba sentences", 1, ci_text(CHRF_CELLS[("Tower-Plus-2B", 4)]))
    put(t, "model-written sentences", 1, ci_signed(CHRF_CELLS[("Tower-Plus-2B", 5)]))
    r = d["TP2B"][("D-synth", "the languages into English (mt out)")]
    put(
        t,
        "model-written sentences into English, Tower-Plus-2B lead",
        1,
        ci_text((r["difference"], r["quoted_lower"], r["quoted_upper"]), flip=True),
    )
    for col, name in ((1, "legal text"), (2, "formatted documents")):
        lo, hi = comet_intervals[("Tower-Plus-2B", col)]
        put(t, f"COMET-22 lead on {name}", 1, ci_text((COMET_CELLS[("Tower-Plus-2B", col)], lo, hi), 4))
    lo, hi = comet_intervals[("Tower-Plus-2B", 4)]
    put(
        t,
        "COMET-22, model-written sentences, Tower-Plus-2B lead",
        1,
        ci_text((COMET_CELLS[("Tower-Plus-2B", 4)], lo, hi), 4, flip=True),
    )

    # COMET-22 paragraph: of the chrF++ differences of Table 3 whose interval excludes zero, how many have a COMET-22
    # difference of the same sign on the same set.
    shaded = [k for k, (_p, lo, hi) in CHRF_CELLS.items() if lo > 0 or hi < 0]
    same = sum(1 for k in shaded if (COMET_CELLS[(k[0], k[1] - 1)] > 0) == (CHRF_CELLS[k][1] > 0))
    put("text:comet", "COMET-22 points the same way as the shaded chrF++ differences", 1, f"{same} of {len(shaded)}")

    # Abstract and Section 1: which systems the final model is level with, ahead of, behind, on legal text.
    level, ahead, behind = [], [], []
    for label in (
        "NLLB-200-distilled-1.3B",
        "OVH translation model",
        "EuroLLM-1.7B-Instruct",
        "Tower-Plus-2B",
        "Gemma-4-26B-A4B",
        "EuroLLM-9B",
        "Qwen3.8-27B",
    ):
        _p, lo, hi = CHRF_CELLS[(label, 2)]
        (ahead if lo > 0 else behind if hi < 0 else level).append(label)
    put("text:abstract", "level on legal text, chrF++", 1, "; ".join(level))
    put("text:abstract", "ahead on legal text, chrF++", 1, "; ".join(ahead))
    put("text:abstract", "behind on legal text, chrF++", 1, "; ".join(behind) or "none")
    comet_up = [lab for (lab, col), (lo, _hi) in comet_intervals.items() if col == 1 and lo > 0]
    put(
        "text:abstract",
        "legal text, COMET-22 interval above zero",
        1,
        f"{len(comet_up)} of {len(level + ahead + behind)} systems",
    )


def stop_probe_text() -> None:
    for name, label in (("attempt2_dpo", "second attempt, DPO"), ("attempt3_masked_dpop", "third attempt")):
        pts = [json.loads(x) for x in (RES / f"stop-probe/{name}.probe.jsonl").read_text().splitlines() if x]
        probes = [p for p in pts if p["event"] == "probe"]
        put("fig:stop", label, 1, ", ".join(f"{p['step']}:{p['fail_count']}" for p in probes))
        put(
            "fig:stop",
            f"{label}, closing-token probability",
            1,
            f"{min(p['mean_p_end'] for p in probes):.3f} to {max(p['mean_p_end'] for p in probes):.3f}",
        )


def test_set_counts() -> None:
    prov = read_json(ROOT / "seals/eurlex_B_C_E.provenance.json")["set_counts"]
    t = "text:sets"
    put(t, "legal text: acts, passages", 1, f"{prov['B']['acts']}, {prov['B']['items']:,}")
    put(
        t,
        "formatted: acts with items, blocks",
        1,
        f"{prov['C']['acts'] - prov['C']['acts_without_items']}, {prov['C']['items']:,}",
    )
    lo = read_json(ROOT / "seals/eurlex_B_C_E.leave_out.json")
    dlo = read_json(ROOT / "seals/d_real_d_synth.leave_out.json")
    n_lo = sum(len(v) for v in lo.values())
    put(t, "left-out passages, legal sets", 1, str(n_lo))
    put(t, "left-out lines, model-written set", 1, str(sum(len(v) for v in dlo.values())))
    every = read_csv(SEALED / "everyday/per_direction.csv")
    real = {r["direction"]: int(r["items"]) for r in every if r["set"] == "D-real"}
    put(
        t,
        "Tatoeba pairs by language (into English)",
        1,
        ", ".join(f"{d[:2]} {real[d]:,}" for d in sorted(real) if d.endswith("-en")),
    )
    put(t, "Tatoeba pairs, total", 1, f"{sum(v for d, v in real.items() if d.endswith('-en')):,}")


def main() -> None:
    params = active_parameters()
    put(
        "text:params",
        "active per token without embedding and output layers, billions",
        1,
        params["ours_without_outer_b"],
    )
    sealed_tables(params)
    spend_tables()
    eurollm_1_7b()
    new_comparators(params)
    stop_probe_text()
    test_set_counts()
    with OUT.open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["table", "row", "column", "value"])
        for r in rows_out:
            w.writerow(r)
    print(f"wrote {OUT.relative_to(ROOT)}: {len(rows_out)} values")


if __name__ == "__main__":
    main()
