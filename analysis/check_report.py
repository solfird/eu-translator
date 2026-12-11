"""Compare the recomputed numbers with the numbers the report prints.

analysis/report_values.csv holds the report's values behind its claims (Tables 1, 3 to 7 and B1 without the rows of
our earlier runs and the design-set columns, and the numbers of the prose on NLLB-200, EuroLLM-1.7B-Instruct,
Tower-Plus-2B, COMET-22, the test sets, the parameters and the stop probe, and the claims of the abstract), taken
from the source of the PDF. results/report_numbers.csv is written by
analysis/recompute.py. This script:

1. checks that every recomputed value equals the report's value, character for character;
2. checks that every value of report_values.csv is recomputed, except one cell listed with the reason;
3. when pdftotext (poppler) is installed, checks that every number of report_values.csv appears in the text
   of eu-translator.pdf, so the expected values are the published ones (the points of Figure 3 are drawn,
   not printed, and the card: rows are numbers of the model card; both are left out of this check).

Exit 0 when every recomputed value matches and every number is found in the PDF; 1 otherwise.
Run from the repository root:
    uv run --no-project python analysis/check_report.py
"""

from __future__ import annotations

import csv
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOT_RECOMPUTED = {
    ("tab:spend", "Total with the reviews of the protocol and drafts by outside models", "1"): (
        "'under 500' includes reviews billed outside the ledgers"
    ),
}


def load(path: Path) -> dict[tuple[str, str, str], str]:
    with path.open(encoding="utf-8", newline="") as f:
        return {(r["table"], r["row"], r["column"]): r["value"] for r in csv.DictReader(f)}


def main() -> int:
    expected = load(ROOT / "analysis/report_values.csv")
    got = load(ROOT / "results/report_numbers.csv")
    bad = 0
    for key, value in sorted(got.items()):
        want = expected.get(key)
        if want is None:
            print(f"NOT IN REPORT VALUES {key}: {value}")
            bad += 1
        elif want != value:
            print(f"DIFFERS {key}: report {want!r}, recomputed {value!r}")
            bad += 1
    same = sum(1 for k, v in got.items() if expected.get(k) == v)
    print(f"{same} of {len(got)} recomputed values equal the report's")
    for key in sorted(k for k in expected if k not in got):
        if key in NOT_RECOMPUTED:
            print(f"not recomputed {key}: {NOT_RECOMPUTED[key]}")
        else:
            print(f"MISSING {key}: {expected[key]!r} is not recomputed")
            bad += 1

    pdftotext = shutil.which("pdftotext")
    if pdftotext is None:
        print("pdftotext not found: PDF check skipped")
    else:
        text = subprocess.run(
            [pdftotext, "-layout", str(ROOT / "eu-translator.pdf"), "-"], capture_output=True, text=True, check=True
        ).stdout
        text = text.replace("\u2212", "-").replace("\u2013", "-")
        found = set(re.findall(r"\d[\d,]*\.?\d*", text))
        absent = []
        for key, value in expected.items():
            if key[0].startswith("fig:") and "probability" not in key[1]:
                continue  # points of a figure, drawn, not printed as text
            if key[0].startswith("card:"):
                continue  # printed on the model card, not in the PDF
            for token in re.findall(r"\d[\d,]*\.?\d*", value.replace("~", "")):
                token = token.rstrip(",.")
                if token not in found and token.replace(",", "") not in found:
                    absent.append((key, token))
        print(f"PDF check: {len(absent)} numbers of report_values.csv not found in eu-translator.pdf")
        for key, token in absent:
            print(f"  NOT IN PDF {key}: {token}")
        bad += len(absent)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
