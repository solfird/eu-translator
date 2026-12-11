# L2D2 on the sealed sets (PROTOCOL.md items 373 to 378)

Leave-out list applied: yes. File `seals/eurlex_B_C_E.leave_out.json`, sha256 2b695188b2a90c7da29f9ee7c4fb97a9d5de5bae5480895a3b9b5f8cfa9d7649, 35 blocks (B 19 blocks, C 14 blocks, E 2 blocks). The blocks are out of every score, every count and every check, in all target languages.

System: S2 in the rows (L2D2: the stack S2.l2d2.stack, the stage-1 adapter and the stage-2 adapter of L2-DPO2, run of the pod). One read of each set.
Statistic: chrF++ (sacreBLEU, signature `nrefs:1|case:mixed|eff:yes|nc:6|nw:2|space:no|version:2.6.0`), one score per direction, the mean over the directions as the pooled score (item 321). Interval: 95 percent, bootstrap with the act as the unit, 2,000 resamples, seed 20261123. An act is drawn whole in every direction at once for the pooled mean.

## Results

| Set | Directions | Acts | Items | Requests | chrF++ (mean over directions) | 95 percent interval | One corpus chrF++ over all items |
|---|---:|---:|---:|---:|---:|---|---:|
| B | 23 | 314 | 4538 | 104374 | 72.52 | 71.92 to 73.12 | 72.67 |
| C | 23 | 335 | 2087 | 41179 | 73.18 | 72.47 to 73.91 | 73.26 |
| E | 1 | 31 | 429 | 429 | 73.90 | 71.39 to 76.41 | 73.90 |

Acts, items and requests are counted after the leave-out. Left out: B 19 of 4557 items (437 requests); C 14 of 2101 items (223 requests); E 2 of 431 items (2 requests).

## Against the design sets (description only)

The design numbers are L2D2's own: V-B 72.86 (23 directions) and FLORES+ dev 60.48 (46 directions), both mean over directions (item 368). E holds en-fr only.

| Set | chrF++ | Minus V-B 72.86 | Minus FLORES+ dev 60.48 |
|---|---:|---:|---:|
| B | 72.52 | -0.34 | +12.04 |
| C | 73.18 | +0.32 | +12.70 |
| E | 73.90 | +1.04 | +13.42 |

## Checks (item 340's report, every set)

| Set | Outputs | Empty | Cut off (token cap) | Copy of the source | Failed rows | Off-target (labelled) | Off-target above the reference |
|---|---:|---:|---:|---:|---:|---:|---:|
| B | 104374 | 0 | 133 | 718 | 0 | 2.38% | 0.40% |
| C | 41179 | 0 | 176 | 238 | 0 | 3.41% | 0.68% |
| E | 429 | 0 | 0 | 3 | 0 | 1.25% | 0.25% |

Cut off: the server stopped at the token cap (finish reason length). Copy of the source: the output equals the English source after whitespace is normalised. Off-target: the language rule of item 112 (pycld2, floor 80, py3langid for an unknown), share of the judged outputs in the wrong language; the second column counts the outputs off target where the human reference is not.

## Per direction (acts and items after the leave-out)

| Set | Direction | Acts | Items | chrF++ | 95 percent interval |
|---|---|---:|---:|---:|---|
| B | en-bg | 314 | 4538 | 74.95 | 74.05 to 75.78 |
| B | en-cs | 314 | 4538 | 72.92 | 72.07 to 73.76 |
| B | en-da | 314 | 4538 | 75.59 | 75.02 to 76.18 |
| B | en-de | 314 | 4538 | 71.99 | 71.24 to 72.72 |
| B | en-el | 314 | 4538 | 74.17 | 73.41 to 74.90 |
| B | en-es | 314 | 4538 | 79.79 | 79.23 to 80.32 |
| B | en-et | 314 | 4538 | 65.75 | 64.72 to 66.67 |
| B | en-fi | 314 | 4538 | 65.46 | 64.76 to 66.18 |
| B | en-fr | 314 | 4538 | 75.01 | 74.39 to 75.67 |
| B | en-ga | 314 | 4538 | 67.93 | 67.13 to 68.71 |
| B | en-hr | 314 | 4538 | 72.82 | 72.14 to 73.54 |
| B | en-hu | 314 | 4538 | 63.55 | 62.88 to 64.20 |
| B | en-it | 314 | 4538 | 75.96 | 75.33 to 76.57 |
| B | en-lt | 314 | 4538 | 67.51 | 66.61 to 68.35 |
| B | en-lv | 314 | 4538 | 69.57 | 68.81 to 70.27 |
| B | en-mt | 314 | 4538 | 71.17 | 70.23 to 72.03 |
| B | en-nl | 314 | 4538 | 75.62 | 74.84 to 76.39 |
| B | en-pl | 314 | 4538 | 71.15 | 70.21 to 72.03 |
| B | en-pt | 314 | 4538 | 77.71 | 77.11 to 78.27 |
| B | en-ro | 314 | 4538 | 78.65 | 78.01 to 79.28 |
| B | en-sk | 314 | 4538 | 72.92 | 72.15 to 73.72 |
| B | en-sl | 314 | 4538 | 73.19 | 72.46 to 73.89 |
| B | en-sv | 314 | 4538 | 74.52 | 73.64 to 75.37 |
| C | en-bg | 331 | 1820 | 75.28 | 73.23 to 76.99 |
| C | en-cs | 331 | 1794 | 72.52 | 71.42 to 73.64 |
| C | en-da | 331 | 1821 | 76.84 | 76.04 to 77.63 |
| C | en-de | 330 | 1811 | 72.43 | 71.49 to 73.40 |
| C | en-el | 331 | 1819 | 73.95 | 72.55 to 75.14 |
| C | en-es | 329 | 1719 | 80.12 | 79.16 to 81.01 |
| C | en-et | 330 | 1788 | 65.40 | 64.26 to 66.50 |
| C | en-fi | 332 | 1783 | 65.29 | 64.08 to 66.49 |
| C | en-fr | 329 | 1755 | 76.13 | 75.35 to 76.94 |
| C | en-ga | 333 | 1969 | 68.87 | 67.77 to 69.87 |
| C | en-hr | 333 | 1826 | 73.03 | 71.96 to 74.18 |
| C | en-hu | 332 | 1778 | 64.42 | 63.47 to 65.37 |
| C | en-it | 330 | 1777 | 76.79 | 75.95 to 77.58 |
| C | en-lt | 327 | 1791 | 68.75 | 67.64 to 69.84 |
| C | en-lv | 314 | 1500 | 70.52 | 69.36 to 71.70 |
| C | en-mt | 334 | 1966 | 71.46 | 70.55 to 72.35 |
| C | en-nl | 331 | 1803 | 75.45 | 74.56 to 76.36 |
| C | en-pl | 332 | 1814 | 73.29 | 72.33 to 74.19 |
| C | en-pt | 331 | 1752 | 78.59 | 77.73 to 79.44 |
| C | en-ro | 332 | 1816 | 79.75 | 78.96 to 80.53 |
| C | en-sk | 332 | 1811 | 73.95 | 72.93 to 74.90 |
| C | en-sl | 330 | 1831 | 74.46 | 73.56 to 75.34 |
| C | en-sv | 326 | 1635 | 75.89 | 74.87 to 76.94 |
| E | en-fr | 31 | 429 | 73.90 | 71.39 to 76.41 |
