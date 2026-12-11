# Qwen3.8-27B and Gemma-4-26B-A4B against L2D2 on the sealed sets (PROTOCOL.md entries 109 and 177, items 426, 427 and 651)

Leave-out list applied: yes. File `seals/eurlex_B_C_E.leave_out.json`, sha256 2b695188b2a90c7da29f9ee7c4fb97a9d5de5bae5480895a3b9b5f8cfa9d7649, 35 blocks (B 19 blocks, C 14 blocks, E 2 blocks). The blocks are out of every score, every count and every check, in all target languages.

Order of reading: Qwen3.8-27B and Gemma-4-26B-A4B were read first (entry 109); L2D2 after (entry 177, item 651). Each system is read once on each set. E is English into French only, so its mean over directions is the one direction en-fr.
Statistic: chrF++ (sacreBLEU, signature `nrefs:1|case:mixed|eff:yes|nc:6|nw:2|space:no|version:2.6.0`), one score per direction, the mean over the directions as the pooled score (item 321). Interval: 95 percent, bootstrap with the act as the unit, 2,000 resamples, seed 20261123; an act is drawn whole in every direction at once for the pooled mean. A paired difference is L2D2 minus the model on the items and the directions both cover, with the same acts drawn for both. This report states numbers only.

## Results by system

| Set | System | Directions | Acts | Items | Requests | chrF++ (mean over directions) | 95 percent interval | One corpus chrF++ over all items |
|---|---|---|---|---|---|---|---|---|
| B | L2D2 | 23 | 314 | 4538 | 104374 | 72.52 | 71.92 to 73.12 | 72.67 |
| B | Qwen3.8-27B | 23 | 314 | 4538 | 104374 | 69.68 | 69.17 to 70.21 | 69.88 |
| B | Gemma-4-26B-A4B | 23 | 314 | 4538 | 104374 | 65.83 | 65.40 to 66.28 | 66.03 |
| C | L2D2 | 23 | 335 | 2087 | 41179 | 73.18 | 72.47 to 73.91 | 73.26 |
| C | Qwen3.8-27B | 23 | 335 | 2087 | 41179 | 72.45 | 71.73 to 73.21 | 72.51 |
| C | Gemma-4-26B-A4B | 23 | 335 | 2087 | 41179 | 64.41 | 63.87 to 64.97 | 64.35 |
| E | L2D2 | 1 | 31 | 429 | 429 | 73.90 | 71.39 to 76.41 | 73.90 |
| E | Qwen3.8-27B | 1 | 31 | 429 | 429 | 76.78 | 73.66 to 79.70 | 76.78 |
| E | Gemma-4-26B-A4B | 1 | 31 | 429 | 429 | 73.88 | 71.02 to 76.47 | 73.88 |

Qwen3.8-27B: release 2026-08-05, after the evaluation cutoff; exposure to May to July 2026 text cannot be excluded (item 413).

Acts, items and requests are counted after the leave-out. Left out: B 19 of 4557 items (437 requests); C 14 of 2101 items (223 requests); E 2 of 431 items (2 requests).

## L2D2 minus the model (paired, on the directions both cover)

| Set | Model | Directions | Acts | L2D2 | Model | L2D2 minus the model | 95 percent interval | Directions with L2D2 above the model | Directions with an interval that excludes zero |
|---|---|---|---|---|---|---|---|---|---|
| B | Qwen3.8-27B | 23 | 314 | 72.52 | 69.68 | +2.83 | +2.56 to +3.06 | 20 of 23 | 21 |
| B | Gemma-4-26B-A4B | 23 | 314 | 72.52 | 65.83 | +6.69 | +6.36 to +7.00 | 22 of 23 | 23 |
| C | Qwen3.8-27B | 23 | 335 | 73.18 | 72.45 | +0.73 | +0.45 to +1.01 | 14 of 23 | 19 |
| C | Gemma-4-26B-A4B | 23 | 335 | 73.18 | 64.41 | +8.77 | +8.14 to +9.41 | 23 of 23 | 23 |
| E | Qwen3.8-27B | 1 | 31 | 73.90 | 76.78 | -2.88 | -3.84 to -1.72 | 0 of 1 | 1 |
| E | Gemma-4-26B-A4B | 1 | 31 | 73.90 | 73.88 | +0.02 | -0.72 to +1.05 | 1 of 1 | 0 |

Qwen3.8-27B: release 2026-08-05, after the evaluation cutoff; exposure to May to July 2026 text cannot be excluded (item 413).

## Format gate of C

| System | Requests | Output passes the gate | Human reference passes the gate |
|---|---|---|---|
| L2D2 | 41179 | 89.43% | 100.00% |
| Qwen3.8-27B | 41179 | 95.13% | 100.00% |
| Gemma-4-26B-A4B | 41179 | 73.67% | 100.00% |

Qwen3.8-27B: release 2026-08-05, after the evaluation cutoff; exposure to May to July 2026 text cannot be excluded (item 413).

The C5a gate with the enclosure check (the rule of item 109 of the amendment log), computed on the items that stay after the leave-out, the output and the human reference, pooled over the languages.

## Checks (item 340's report, every set)

| Set | System | Outputs | Empty | Cut off (token cap) | Copy of the source | Failed rows (counted as wrong) | Off-target (labelled) | Off-target above the reference |
|---|---|---|---|---|---|---|---|---|
| B | L2D2 | 104374 | 0 | 133 | 718 | 0 | 2.38% | 0.40% |
| B | Qwen3.8-27B | 104374 | 0 | 14 | 593 | 0 | 2.14% | 0.43% |
| B | Gemma-4-26B-A4B | 104374 | 0 | 248 | 1443 | 0 | 2.32% | 0.76% |
| C | L2D2 | 41179 | 0 | 176 | 238 | 0 | 3.41% | 0.68% |
| C | Qwen3.8-27B | 41179 | 0 | 55 | 96 | 0 | 3.11% | 0.70% |
| C | Gemma-4-26B-A4B | 41179 | 0 | 201 | 166 | 0 | 4.92% | 2.02% |
| E | L2D2 | 429 | 0 | 0 | 3 | 0 | 1.25% | 0.25% |
| E | Qwen3.8-27B | 429 | 0 | 0 | 0 | 0 | 1.25% | 0.50% |
| E | Gemma-4-26B-A4B | 429 | 0 | 0 | 0 | 0 | 1.26% | 0.51% |

Qwen3.8-27B: release 2026-08-05, after the evaluation cutoff; exposure to May to July 2026 text cannot be excluded (item 413).

Cut off: the server stopped at the token cap. Copy of the source: the output equals the English source after whitespace is normalised. A failed row of a model is an empty output and is counted in Empty and in Failed rows. Off-target: the language rule of item 112 (pycld2, floor 80, py3langid for an unknown), share of the judged outputs in the wrong language; the last column counts the outputs off target where the human reference is not.

## Per direction, set B (acts and items after the leave-out)

| Direction | Acts | Items | L2D2 | Qwen3.8-27B | Gemma-4-26B-A4B | L2D2 minus Qwen3.8-27B (95 percent) | L2D2 minus Gemma-4-26B-A4B (95 percent) |
|---|---|---|---|---|---|---|---|
| en-bg | 314 | 4538 | 74.95 | 70.57 | 68.49 | +4.38 (+3.93 to +4.82) | +6.46 (+5.93 to +6.99) |
| en-cs | 314 | 4538 | 72.92 | 69.06 | 64.88 | +3.86 (+3.24 to +4.42) | +8.04 (+7.44 to +8.62) |
| en-da | 314 | 4538 | 75.59 | 72.31 | 72.41 | +3.29 (+2.94 to +3.62) | +3.18 (+2.85 to +3.53) |
| en-de | 314 | 4538 | 71.99 | 71.83 | 70.98 | +0.15 (-0.16 to +0.46) | +1.01 (+0.64 to +1.39) |
| en-el | 314 | 4538 | 74.17 | 67.87 | 64.52 | +6.29 (+5.81 to +6.77) | +9.65 (+9.06 to +10.26) |
| en-es | 314 | 4538 | 79.79 | 79.12 | 79.20 | +0.67 (+0.35 to +0.99) | +0.58 (+0.30 to +0.88) |
| en-et | 314 | 4538 | 65.75 | 61.80 | 55.61 | +3.95 (+3.18 to +4.54) | +10.14 (+9.29 to +10.89) |
| en-fi | 314 | 4538 | 65.46 | 61.45 | 59.78 | +4.01 (+3.59 to +4.40) | +5.68 (+5.16 to +6.17) |
| en-fr | 314 | 4538 | 75.01 | 78.40 | 75.45 | -3.39 (-3.74 to -3.02) | -0.44 (-0.69 to -0.19) |
| en-ga | 314 | 4538 | 67.93 | 55.22 | 44.77 | +12.72 (+12.09 to +13.35) | +23.17 (+22.23 to +24.05) |
| en-hr | 314 | 4538 | 72.82 | 69.34 | 66.60 | +3.48 (+3.16 to +3.81) | +6.22 (+5.71 to +6.75) |
| en-hu | 314 | 4538 | 63.55 | 61.08 | 56.41 | +2.46 (+2.03 to +2.89) | +7.14 (+6.64 to +7.64) |
| en-it | 314 | 4538 | 75.96 | 76.90 | 73.19 | -0.94 (-1.31 to -0.58) | +2.77 (+2.41 to +3.13) |
| en-lt | 314 | 4538 | 67.51 | 64.60 | 57.11 | +2.91 (+2.32 to +3.42) | +10.40 (+9.84 to +10.95) |
| en-lv | 314 | 4538 | 69.57 | 65.98 | 58.61 | +3.59 (+3.19 to +4.00) | +10.95 (+10.37 to +11.55) |
| en-mt | 314 | 4538 | 71.17 | 73.91 | 61.07 | -2.74 (-3.41 to -2.15) | +10.10 (+9.24 to +10.90) |
| en-nl | 314 | 4538 | 75.62 | 73.39 | 71.75 | +2.23 (+1.92 to +2.56) | +3.87 (+3.48 to +4.24) |
| en-pl | 314 | 4538 | 71.15 | 70.58 | 69.92 | +0.57 (-0.12 to +1.13) | +1.23 (+0.47 to +1.85) |
| en-pt | 314 | 4538 | 77.71 | 75.85 | 73.27 | +1.86 (+1.58 to +2.14) | +4.44 (+4.14 to +4.72) |
| en-ro | 314 | 4538 | 78.65 | 75.66 | 73.11 | +2.99 (+2.70 to +3.29) | +5.55 (+5.14 to +5.94) |
| en-sk | 314 | 4538 | 72.92 | 68.39 | 63.64 | +4.53 (+4.16 to +4.91) | +9.28 (+8.82 to +9.77) |
| en-sl | 314 | 4538 | 73.19 | 67.84 | 61.68 | +5.34 (+4.85 to +5.83) | +11.51 (+10.88 to +12.10) |
| en-sv | 314 | 4538 | 74.52 | 71.60 | 71.61 | +2.92 (+2.31 to +3.43) | +2.91 (+2.33 to +3.45) |

Qwen3.8-27B: release 2026-08-05, after the evaluation cutoff; exposure to May to July 2026 text cannot be excluded (item 413).

## Per direction, set C (acts and items after the leave-out)

| Direction | Acts | Items | L2D2 | Qwen3.8-27B | Gemma-4-26B-A4B | L2D2 minus Qwen3.8-27B (95 percent) | L2D2 minus Gemma-4-26B-A4B (95 percent) |
|---|---|---|---|---|---|---|---|
| en-bg | 331 | 1820 | 75.28 | 71.94 | 66.51 | +3.35 (+2.87 to +3.81) | +8.77 (+7.97 to +9.61) |
| en-cs | 331 | 1794 | 72.52 | 72.34 | 65.21 | +0.18 (-0.52 to +0.86) | +7.31 (+6.19 to +8.45) |
| en-da | 331 | 1821 | 76.84 | 74.44 | 65.60 | +2.39 (+1.79 to +3.08) | +11.24 (+9.98 to +12.55) |
| en-de | 330 | 1811 | 72.43 | 74.52 | 65.52 | -2.09 (-2.78 to -1.47) | +6.91 (+5.69 to +8.16) |
| en-el | 331 | 1819 | 73.95 | 70.16 | 61.28 | +3.79 (+2.88 to +4.62) | +12.66 (+11.28 to +14.11) |
| en-es | 329 | 1719 | 80.12 | 80.95 | 76.95 | -0.84 (-1.31 to -0.41) | +3.17 (+2.35 to +4.03) |
| en-et | 330 | 1788 | 65.40 | 65.49 | 57.50 | -0.10 (-1.01 to +0.76) | +7.90 (+6.72 to +9.06) |
| en-fi | 332 | 1783 | 65.29 | 65.68 | 61.35 | -0.39 (-1.39 to +0.60) | +3.94 (+2.77 to +5.04) |
| en-fr | 329 | 1755 | 76.13 | 80.50 | 74.13 | -4.36 (-4.88 to -3.84) | +2.00 (+1.21 to +2.74) |
| en-ga | 333 | 1969 | 68.87 | 59.27 | 44.94 | +9.60 (+8.64 to +10.46) | +23.93 (+22.44 to +25.40) |
| en-hr | 333 | 1826 | 73.03 | 72.47 | 62.53 | +0.56 (-0.18 to +1.19) | +10.50 (+9.19 to +11.87) |
| en-hu | 332 | 1778 | 64.42 | 63.32 | 57.90 | +1.10 (+0.40 to +1.82) | +6.52 (+5.65 to +7.39) |
| en-it | 330 | 1777 | 76.79 | 78.89 | 74.25 | -2.10 (-2.55 to -1.65) | +2.54 (+1.98 to +3.07) |
| en-lt | 327 | 1791 | 68.75 | 67.29 | 53.72 | +1.47 (+0.65 to +2.33) | +15.04 (+13.70 to +16.39) |
| en-lv | 314 | 1500 | 70.52 | 69.55 | 58.94 | +0.96 (+0.04 to +1.92) | +11.57 (+9.81 to +13.82) |
| en-mt | 334 | 1966 | 71.46 | 75.46 | 62.82 | -4.00 (-4.66 to -3.37) | +8.65 (+7.68 to +9.63) |
| en-nl | 331 | 1803 | 75.45 | 74.95 | 68.51 | +0.50 (+0.02 to +0.97) | +6.94 (+6.00 to +7.94) |
| en-pl | 332 | 1814 | 73.29 | 73.92 | 65.74 | -0.63 (-1.29 to -0.02) | +7.55 (+6.35 to +8.70) |
| en-pt | 331 | 1752 | 78.59 | 78.98 | 71.56 | -0.39 (-0.76 to -0.02) | +7.03 (+6.25 to +7.83) |
| en-ro | 332 | 1816 | 79.75 | 78.62 | 70.36 | +1.13 (+0.60 to +1.65) | +9.39 (+8.40 to +10.42) |
| en-sk | 332 | 1811 | 73.95 | 71.93 | 64.93 | +2.02 (+1.37 to +2.63) | +9.02 (+8.17 to +9.88) |
| en-sl | 330 | 1831 | 74.46 | 71.38 | 64.09 | +3.08 (+2.46 to +3.65) | +10.36 (+9.58 to +11.12) |
| en-sv | 326 | 1635 | 75.89 | 74.37 | 67.02 | +1.53 (+0.83 to +2.28) | +8.87 (+7.60 to +10.25) |

Qwen3.8-27B: release 2026-08-05, after the evaluation cutoff; exposure to May to July 2026 text cannot be excluded (item 413).

## Per direction, set E (acts and items after the leave-out)

| Direction | Acts | Items | L2D2 | Qwen3.8-27B | Gemma-4-26B-A4B | L2D2 minus Qwen3.8-27B (95 percent) | L2D2 minus Gemma-4-26B-A4B (95 percent) |
|---|---|---|---|---|---|---|---|
| en-fr | 31 | 429 | 73.90 | 76.78 | 73.88 | -2.88 (-3.84 to -1.72) | +0.02 (-0.72 to +1.05) |

Qwen3.8-27B: release 2026-08-05, after the evaluation cutoff; exposure to May to July 2026 text cannot be excluded (item 413).
