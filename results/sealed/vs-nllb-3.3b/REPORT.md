# NLLB-200 on English into Irish, set B (PROTOCOL entries 180 and 181)

Read once, through `study/l2/sealed_nllb/read_nllb_ga.py`, on 2026-12-11, at the owner's request. The final model is fixed; no training decision depends on this read.

| System | en-ga chrF++ | Final model minus system, 95% interval (paired bootstrap by act, 2,000 resamples, seed 20261123) |
|---|---|---|
| Final model (Solfird-Translate-EU-7A1B) | 67.93 | |
| NLLB-200-distilled-1.3B | 66.87 | +1.07 (+0.37 to +1.77) |
| NLLB-200-3.3B | 69.27 | -1.33 (-1.93 to -0.72) |
| EuroLLM-9B (earlier read, reproduced exactly) | 66.22 | +1.72 (+1.21 to +2.19) |

Decoding: fp16, beam 4, length penalty 1.0, source eng_Latn, target gle_Latn. 4,557 rows each, 0 failed; no source over 512 tokens (longest 337); outputs cut at the token cap: 7 (1.3B), 2 (3.3B).
The first 3.3B run failed (185 rows out of GPU memory, above the 1 percent line); it was rerun with a smaller batch budget, same decoding, as entry 181 records before any score was read. Its files are kept in the salvaged pod folder under `failed-run-1/`.

Spend: pod sealed-nllb-ga, RTX PRO 4500 at 0.72 USD/h, uptime about 0.77 h, about 0.55 USD (estimate from uptime; billing API showed 0.00 at teardown).
Outputs: `results/l2/pod-2026-12-11/sealed-nllb-ga/results/gsota/`.
