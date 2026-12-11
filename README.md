<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/solfird-ai-on-dark.svg">
  <img src="assets/solfird-ai-on-light.svg" alt="Solfird AI" width="240">
</picture>

# An Open 1B-Active Translator for All 24 EU Languages, Tested on New EU Law, for Under 500 USD

Solfird AI Technical Report 2026-06 · December 2026 · Julien Simon

[Report (PDF, 20 pages)](eu-translator.pdf) · [Model](https://huggingface.co/solfird/Solfird-Translate-EU-7A1B) · [Demo](https://huggingface.co/spaces/solfird/Solfird-Translate-EU) · DOI [10.5281/zenodo.25104046](https://doi.org/10.5281/zenodo.25104046) (all versions: [10.5281/zenodo.25104045](https://doi.org/10.5281/zenodo.25104045)) · version 1.0

## The result

Solfird-Translate-EU-7A1B translates between English and each of the 23 other official EU languages, Maltese and Irish included, with about 1 billion active parameters per token. On EU legislation published on or after 1 May 2026, English into 23 languages, it is level with EuroLLM-9B, OVH's translation model, Meta's NLLB-200-distilled-1.3B and, on its 13 languages, Unbabel's Tower-Plus-2B, 2.83 chrF++ ahead of Qwen3.8-27B, 6.69 ahead of Gemma-4-26B-A4B and 9.05 ahead of EuroLLM-1.7B-Instruct, and its COMET-22 is higher than that of each of the seven other systems, every interval above zero. A small lab can build a translator for every official EU language on an open base model for under 500 USD of compute and model calls, failed runs included.

The question: what does a small lab get from an open base model when it spends on data and on evaluation? The model is built on OVH's open base model, OVHaiLLM/Olala-v1.0-mini-7A1B-base, with continued pretraining on Maltese and Irish and post-training for translation. It is tested on four sealed test sets of text published after a fixed cutoff, each read once per finished model, against seven other systems on the same sentences (NLLB-200-distilled-1.3B on every set except the formatted documents, which it cannot translate with their markup).

![chrF++ on new EU legislation, English into all 23 languages, against active parameters per token on a log scale: final model 72.52 at about 1.5 billion active parameters counted with the embedding and output layers, NLLB-200-distilled-1.3B 71.98 at 1.3 billion, EuroLLM-9B 72.71 at 9.2 billion, Gemma-4-26B-A4B 65.83 at 3.8 billion, Qwen3.8-27B 69.68 at 27.8 billion, EuroLLM-1.7B-Instruct 63.47 at 1.7 billion](figures/fig_score_size.png)

*Figure 1 of the report. Mean chrF++ over the 23 directions out of English on the sealed set of new EU legislation (vertical axis) against active parameters per token, counted with the embedding and output layers, log scale (horizontal axis). Blue dot: the final model; orange rings: the other systems. OVH's translation model and Tower-Plus-2B cover 11 and 13 of the 23 languages, so they are not drawn.*

## Main results

| Result | Value | Basis |
|---|---|---|
| New EU legislation, English into 23, chrF++ | Final model 72.52 (71.92 to 73.12); EuroLLM-9B 72.71; NLLB-200-distilled-1.3B 71.98; Qwen3.8-27B 69.68; Gemma-4-26B-A4B 65.83; Tower-Plus-2B on its 13 languages 73.66 (final model on the same 13: 73.69) | Measured, sealed set |
| Same, final model minus each system | EuroLLM-9B -0.19 (-0.46 to +0.03), NLLB-200-distilled-1.3B +0.54 (-0.01 to +1.10), OVH's translation model on its 11 languages +0.11 (-0.05 to +0.26), Tower-Plus-2B on its 13 languages +0.02 (-0.22 to +0.22), Qwen3.8-27B +2.83 (+2.56 to +3.06), Gemma-4-26B-A4B +6.69 (+6.36 to +7.00) | Measured, paired bootstrap over acts |
| EuroLLM-1.7B-Instruct on the same set, English into 23 | 63.47 (62.91 to 64.01); final model minus it +9.05 (+8.79 to +9.30), ahead in all 23 languages; on the other sealed sets +17.60 (+16.88 to +18.30) on formatted documents, +4.51 (+3.77 to +5.02) on Tatoeba sentences, +6.24 (+6.04 to +6.45) on model-written sentences | Measured, paired bootstrap over acts, Tatoeba contributors, or batches or lines |
| COMET-22, new EU legislation, 22 languages | Final model 0.9079, ahead of each of the seven other systems, each interval above zero: OVH's translation model on its 11 languages +0.0015 (+0.0007 to +0.0022), Tower-Plus-2B on its 13 languages +0.0013 (+0.0006 to +0.0019), EuroLLM-9B +0.0026 (+0.0017 to +0.0034), Qwen3.8-27B +0.0055 (+0.0047 to +0.0063), NLLB-200-distilled-1.3B +0.0114 (+0.0098 to +0.0130), Gemma-4-26B-A4B +0.0227 (+0.0217 to +0.0237), EuroLLM-1.7B-Instruct +0.0360 (+0.0348 to +0.0373) | Measured, paired bootstrap over acts |
| New EU legislation into Maltese and into Irish, chrF++ | Maltese: final model 71.17, EuroLLM-9B 77.80, Qwen3.8-27B 73.91, Gemma-4-26B-A4B 61.07. Irish: final model 67.93, EuroLLM-9B 66.22, Qwen3.8-27B 55.22, Gemma-4-26B-A4B 44.77 | Measured, sealed set |
| Everyday sentences, Tatoeba, against OVH's translation model | +0.61 (+0.22 to +1.09) | Measured, sealed set |
| Short sentences against the two translation models, chrF++ | NLLB-200-distilled-1.3B: Tatoeba +1.62 (+1.02 to +2.21), model-written +3.97 (+3.41 to +4.53). Tower-Plus-2B, its 13 languages: Tatoeba +0.51 (+0.20 to +0.81), model-written -0.18 (-0.39 to +0.02), and Tower-Plus-2B ahead into English by 0.88 (0.57 to 1.24) | Measured, paired bootstrap over Tatoeba contributors, or batches or lines |
| Stop probe of the preference stage | DPO: 12 to 47 failing rows of 1,000 in 200 steps, run stopped; closing tokens masked with the DPOP penalty: 12 to 17 by step 250, 17 to step 600 | Measured, held-out training rows |
| Cost of the whole study | 493.13 USD on the ledgers, under 500 USD with the outside reviews | Ledgers |

Intervals are 95 percent paired bootstrap intervals, 2,000 resamples of whole acts, Tatoeba contributors, or batches or lines of the model-written set (the wider interval), seed 20261123. "Level" means the interval of the difference includes zero. Every system is read on the languages its documentation lists; OVH's translation model covers 11 of the 23 and Tower-Plus-2B 13. Each model is one training run, so the intervals cover the choice of sentences, not run-to-run variation.

## Reproduce the numbers and the figures

This repository holds what it takes to check the report's claims. No model, GPU, network access or test text is needed: the scripts read the stored result files. You need Python 3.12 or later and [`uv`](https://docs.astral.sh/uv/). `pdftotext` (poppler) is optional: with it, the check also confirms that every expected number is printed in the PDF.

```sh
uv run --no-project python analysis/recompute.py
uv run --no-project python analysis/check_report.py
uv run --no-project --with matplotlib==3.10.7 python analysis/fig_score_size.py
uv run --no-project --with matplotlib==3.10.7 python analysis/fig1_stop_probe.py
uv run --no-project --with numpy python analysis/comet_intervals.py
uv run --no-project --with numpy python analysis/comet_d_intervals.py
(cd code && uv run --python 3.12 pytest -q)
git diff --stat results/ figures/
```

The last command must print nothing. `recompute.py` rewrites [`results/report_numbers.csv`](results/report_numbers.csv), the 256 values behind the claims, and `check_report.py` compares each with [`analysis/report_values.csv`](analysis/report_values.csv), the same values as the report prints them; it exits 0 when all match. The figure scripts rebuild `figures/` byte for byte: the PNG and PDF files equal the figures of the report. The COMET-22 table is recomputed from the per-segment scores; `comet_intervals.py` rewrites the 13 paired COMET-22 intervals on the two EU sets and `comet_d_intervals.py` the 24 on the two sets of short sentences, which `recompute.py` then reads. The tests in `code/` cover the chrF++ scoring, the bootstrap and the layout check that produced the stored results.

## What is in this repository

| Path | Content |
|---|---|
| [`eu-translator.pdf`](eu-translator.pdf) | The report |
| [`results/sealed/`](results/sealed) | The reads of the sealed test sets for the final model and the seven other systems: per-direction chrF++, paired differences with intervals, output counts, layout checks, per-item language identification, the off-target rates of Table B1, per-segment COMET-22. Start with each folder's `REPORT.md` or `summary.json` |
| [`results/stop-probe/`](results/stop-probe) | The stop-probe readings of the two DPO attempts, by training step |
| [`results/spend/`](results/spend) | Every spend item of the ledgers, classified into the four categories of the cost table; [`README.md`](results/spend/README.md) explains the item names |
| [`results/params/`](results/params) | The base model's configuration and tensor list, which give the active-parameter count, and the published sizes of the other systems |
| [`results/report_numbers.csv`](results/report_numbers.csv) | The claim values as `analysis/recompute.py` computes them |
| [`seals/`](seals) | Seal records of the test sets: file hashes, counts, cutoffs, audit counts and the item numbers left out of every score (35 passages of the legal sets, with their act numbers, and 2 lines of the model-written set) |
| [`analysis/`](analysis) | The script that recomputes the claims, the check against the report, the two COMET-22 interval scripts and the two figure scripts |
| [`code/`](code) | The chrF++ scoring, bootstrap statistics and layout-check modules of the study, with their tests |
| [`figures/`](figures) | The data figures of the report |

### Names in the result files

The result files keep the study's working names. Final model: `L2D2`. OVH's translation model: `A2` or `A2V`. EuroLLM-9B: `E9` or `EU9B`. EuroLLM-1.7B-Instruct: `E17` or `EU17`. Tower-Plus-2B: `TP2B`. Qwen3.8-27B: `QW` or `QW27`. Gemma-4-26B-A4B: `GM` or `GM26`. NLLB-200-distilled-1.3B: `NG13`. Sets: `B` legal text, `C` formatted documents, `D-real` Tatoeba sentences, `D-synth` model-written sentences. Some stored reports, written by the scoring runs, also show rows for our earlier models (`L1` for Run 2, `S2` for Run 1); no claim rests on them and their result files are not included. One exception: in `results/sealed/off-target/`, the gate label `S2` holds the final model's rows (its file equals `results/sealed/final/langid/cld2_outputs_B.csv`). "Entry" and "item" numbers in the files refer to the study's protocol log, which is not released.

Comments in `code/` cite `PROTOCOL.md`: that is the study's internal log, not part of this repository; the rules it fixes are stated in the report's method. Every interval in the report uses 2,000 resamples with seed 20261123, as each `summary.json` records; the 10,000 in `stats.py` is a default the report does not use.

### What was changed from the files of the study

The files are copies of the study's result files, with these changes. One JSON file named an absolute path of the working repository; that path now starts with `<working repository>/`. In `results/sealed/vs-eurollm-1.7b/summary.json`, two paths of the working repository were replaced by the matching folders of this repository; that read has no `REPORT.md` here. `results/stop-probe/` holds only the probe events (and the stop event) of the two trainer logs. The per-segment COMET-22 scores of the other systems are compressed with gzip and hold only the systems of the claims. The language-identification files of the Run 1 model were removed from `results/sealed/everyday-vs-systems/langid/`. In `seals/`, the provenance and seal files had internal file paths of the working repository replaced by `<working repository file>` or a bare file name, and one sentence naming a private copy of the model-written set shortened; the leave-out lists are unchanged and keep the hashes the result files cite, while the edited seal and provenance files no longer match the hashes of their originals. The study also read a small French set, which the report does not use: its rows, keys and language-identification files were removed from the result data files, while the stored `REPORT.md` and `REPORT.txt` files are left as the scoring runs wrote them and still show it; the seal and leave-out files cover it with the two EU sets and are unchanged. The later reads of EuroLLM-1.7B-Instruct, NLLB-200-distilled-1.3B and Tower-Plus-2B were copied the same way: in `results/sealed/vs-tower-plus-2b/legal/summary.json` two paths of the working repository were replaced by the matching files of this repository, and in `results/sealed/off-target/summary.json` and `summary_tp2b.json` the path of the reference file likewise; the language-identification files of EuroLLM-9B that these reads also hold are not copied again, since they equal those of `everyday-vs-systems/langid/`; the per-segment COMET-22 scores of the three systems, from five scoring runs, are merged into one gzip file. `results/sealed/comet22/d_clusters.json` was written for this repository from the seal files of the two sets of short sentences: for each item number it holds only the resampling cluster (a coded Tatoeba contributor or the generation batch) and the line, which the intervals of those sets need. Per-item files that hold model outputs are not copied (see below).

## Where each result comes from

Section, table and figure numbers are those of the report.

| Claim | Section | Evidence |
|---|---|---|
| Final model against each system on new EU law, chrF++ and COMET-22 | 1, 3, Tables 1 and 3 | [`results/sealed/final/`](results/sealed/final), [`vs-ovh-eurollm/REPORT.md`](results/sealed/vs-ovh-eurollm/REPORT.md), [`vs-qwen-gemma/REPORT.md`](results/sealed/vs-qwen-gemma/REPORT.md), [`vs-nllb/summary.json`](results/sealed/vs-nllb/summary.json), [`comet22/REPORT.txt`](results/sealed/comet22/REPORT.txt) |
| EuroLLM-1.7B-Instruct on new EU law, overall and per language, and its output checks | 1, 3, Tables 1, 3 and 6, Table B1 | [`vs-eurollm-1.7b/summary.json`](results/sealed/vs-eurollm-1.7b/summary.json), [`vs-eurollm-1.7b/paired.csv`](results/sealed/vs-eurollm-1.7b/paired.csv), [`vs-eurollm-1.7b/per_direction.csv`](results/sealed/vs-eurollm-1.7b/per_direction.csv) |
| EuroLLM-1.7B-Instruct on formatted documents (chrF++ and layout kept), Tatoeba and model-written sentences | 3, Tables 3 and 5 | [`vs-eurollm-1.7b/formatted/`](results/sealed/vs-eurollm-1.7b/formatted), [`vs-eurollm-1.7b/everyday/`](results/sealed/vs-eurollm-1.7b/everyday) |
| Tower-Plus-2B on its 13 languages: new EU law, formatted documents (chrF++ and layout kept), Tatoeba and model-written sentences, output checks | 1, 3, Tables 1, 3, 5 and B1 | [`vs-tower-plus-2b/legal/`](results/sealed/vs-tower-plus-2b/legal), [`vs-tower-plus-2b/formatted/`](results/sealed/vs-tower-plus-2b/formatted), [`vs-tower-plus-2b/everyday/`](results/sealed/vs-tower-plus-2b/everyday) |
| NLLB-200 per language, the Croatian check and NLLB-200-3.3B | 3, Table 6 | [`vs-nllb/paired.csv`](results/sealed/vs-nllb/paired.csv), [`vs-nllb/per_direction.csv`](results/sealed/vs-nllb/per_direction.csv), [`vs-nllb/croatian-check/summary.json`](results/sealed/vs-nllb/croatian-check/summary.json), [`vs-nllb-3.3b/REPORT.md`](results/sealed/vs-nllb-3.3b/REPORT.md) |
| NLLB-200-distilled-1.3B on Tatoeba and model-written sentences, Maltese included, and its output checks | 3, Table 3, Table B1 | [`vs-nllb/everyday/`](results/sealed/vs-nllb/everyday), [`vs-nllb/summary.json`](results/sealed/vs-nllb/summary.json) |
| The other sealed sets: formatted documents, Tatoeba and model-written sentences | 3, Table 3 | [`vs-ovh-eurollm/REPORT.md`](results/sealed/vs-ovh-eurollm/REPORT.md), [`vs-qwen-gemma/REPORT.md`](results/sealed/vs-qwen-gemma/REPORT.md), [`everyday/REPORT.md`](results/sealed/everyday/REPORT.md), [`everyday-vs-systems/REPORT.md`](results/sealed/everyday-vs-systems/REPORT.md) |
| COMET-22 on the sealed sets, with paired intervals | 1, 3, Tables 1 and 4 | [`comet22_intervals.txt`](results/sealed/comet22/comet22_intervals.txt) and [`analysis/comet_intervals.py`](analysis/comet_intervals.py) for the two EU sets, [`comet22_d_intervals.json`](results/sealed/comet22/comet22_d_intervals.json), [`d_clusters.json`](results/sealed/comet22/d_clusters.json) and [`analysis/comet_d_intervals.py`](analysis/comet_d_intervals.py) for the two sets of short sentences, [`comet22_l2d2_sealed.json`](results/sealed/comet22/comet22_l2d2_sealed.json), [`comet22_other_systems_sealed.json.gz`](results/sealed/comet22/comet22_other_systems_sealed.json.gz), [`comet22_new_systems_sealed.json.gz`](results/sealed/comet22/comet22_new_systems_sealed.json.gz), [`comet22_sealed_report.json`](results/sealed/comet22/comet22_sealed_report.json), [`comet22_new_systems_report.json`](results/sealed/comet22/comet22_new_systems_report.json) |
| Layout kept on formatted documents | 3, Table 5 | [`vs-qwen-gemma/gate_c.csv`](results/sealed/vs-qwen-gemma/gate_c.csv), [`vs-ovh-eurollm/gate.csv`](results/sealed/vs-ovh-eurollm/gate.csv), [`vs-eurollm-1.7b/formatted/gate.csv`](results/sealed/vs-eurollm-1.7b/formatted/gate.csv), [`vs-tower-plus-2b/formatted/gate.csv`](results/sealed/vs-tower-plus-2b/formatted/gate.csv) |
| Maltese and Irish on new EU law | 3.1, Table 6 | [`final/per_direction.csv`](results/sealed/final/per_direction.csv), [`vs-ovh-eurollm/per_direction.csv`](results/sealed/vs-ovh-eurollm/per_direction.csv), [`vs-qwen-gemma/per_direction.csv`](results/sealed/vs-qwen-gemma/per_direction.csv), [`vs-nllb/per_direction.csv`](results/sealed/vs-nllb/per_direction.csv), [`vs-eurollm-1.7b/per_direction.csv`](results/sealed/vs-eurollm-1.7b/per_direction.csv) |
| Under 500 USD | 3.2, Table 7 | [`results/spend/spend_classification.csv`](results/spend/spend_classification.csv) |
| Active parameters per token | 1, 3, Tables 1 and 3, Figure 1 | [`results/params/`](results/params), [`analysis/fig_score_size.py`](analysis/fig_score_size.py) |
| Test sets sealed by date, audited, with passages left out | 4 | [`seals/`](seals) |
| Stop probe: the failure and its fix reproduced on translation pairs | 6, Figure 2 | [`results/stop-probe/`](results/stop-probe), [`analysis/fig1_stop_probe.py`](analysis/fig1_stop_probe.py) |
| Output checks on new legal text | Appendix B, Table B1 | [`vs-ovh-eurollm/summary.json`](results/sealed/vs-ovh-eurollm/summary.json), [`vs-qwen-gemma/summary.json`](results/sealed/vs-qwen-gemma/summary.json), [`vs-nllb/summary.json`](results/sealed/vs-nllb/summary.json), [`vs-eurollm-1.7b/summary.json`](results/sealed/vs-eurollm-1.7b/summary.json), [`vs-tower-plus-2b/legal/summary.json`](results/sealed/vs-tower-plus-2b/legal/summary.json); the off-target rates of NLLB-200-distilled-1.3B, OVH's translation model, EuroLLM-1.7B-Instruct, EuroLLM-9B and Tower-Plus-2B in [`off-target/`](results/sealed/off-target) |

## What you cannot reproduce from this repository

- **The training and the runs before the final model.** The training code, the training data, the configurations and the training logs are not released, nor are the results of Run 1 and Run 2 and of the design sets that chose between runs (Tables 8 to 13 and Appendix A of the report). The report describes each run; the model weights are on [Hugging Face](https://huggingface.co/solfird/Solfird-Translate-EU-7A1B).
- **The scoring from the texts.** The test sets are not released, and neither are the model outputs on them. The per-item files hold item numbers, act numbers, languages, language identification and COMET-22 scores. The chrF++ scores and their intervals are stored as the scoring runs wrote them; recomputing them needs the texts. The EU acts are public on EUR-Lex: the act number is part of every item number (`B:32026D1138:41` is passage 41 of act 32026D1138). The Tatoeba sentences are public on tatoeba.org. The model-written set (995 lines and their translations) is not released. The code in [`code/`](code) is the scoring code that produced the stored chrF++ scores, intervals and layout checks.
- **The model calls.** The comparator outputs and the COMET-22 scores are stored as scores, so no number needs a paid call to check.

## Limits

The sealed sets cover EU legal text, formatted EU documents and two sets of everyday sentences, all in English or out of English. Each result comes from one training run, so the intervals cover the choice of sentences, not run-to-run variation. Qwen3.8-27B was released in August 2026 and may have seen some of the test text, which can only raise its score. The references of the model-written sentences are a model's translations. See Sections 3 and 4 of the report.

## Corrections

Found an error? [Open an issue](https://github.com/solfird/eu-translator/issues). A correction is a new release of this repository, and its release notes say what changed.

## Cite

```bibtex
@techreport{simon2026eutranslator,
  author      = {Simon, Julien},
  title       = {{An Open 1B-Active Translator for All 24 EU Languages, Tested on New EU Law, for Under 500 USD}},
  institution = {Solfird AI},
  number      = {2026-06},
  year        = {2026},
  month       = dec,
  doi         = {10.5281/zenodo.25104046},
  url         = {https://github.com/solfird/eu-translator},
}
```

GitHub's "Cite this repository" button gives the same reference from [`CITATION.cff`](CITATION.cff).

## Licenses

- The report, the figures and the data: CC BY 4.0, with the exceptions listed in [`LICENSE-DATA.md`](LICENSE-DATA.md).
- The code: Apache 2.0, in [`LICENSE`](LICENSE).
- The Solfird AI name and logo in `assets/` are not under these licenses.

This work was self-funded and performed in full independence.

Contact: julien@solfird.ai.
