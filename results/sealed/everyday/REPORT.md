# L2D2 on the sealed sets D-real and D-synth (PROTOCOL.md entries 107, 112 and 114)

Leave-out list applied: yes. File `seals/d_real_d_synth.leave_out.json`, sha256 3b97ff91ad8070a2aaf8533e925d5a62937cae4fcd5bea1cc8ac18988436f523: 34 lines of D-synth, 782 rows, in all 23 languages (item 416). Row rule applied: yes. 326 rows with an empty, wrong-language or truncated reference (row flag unreliable_row or unreliable_both) outside the list were not requested, in either direction, and are in no score (item 417). D-real has no leave-out and no flagged row.

Requests sent and scored: D-real 13,132 (both directions of 6,566 pairs), D-synth 43,554 (both directions, 22,885 rows in the file). The reader rebuilt these counts from the set files, the list and the row rule and they equal the provenance's and the marker's.

System: S2 in the rows (L2D2: the stack S2.l2d2.stack, the stage-1 adapter and the stage-2 adapter of L2-DPO2, run `l2d2.sd` of the pod). One read of each set.
Statistic: chrF++ (sacreBLEU, signature `nrefs:1|case:mixed|eff:yes|nc:6|nw:2|space:no|version:2.6.0`), one score per language and direction, the mean over the directions as the pooled score (entry 82), mt out. Interval: 95 percent, bootstrap with the cluster as the unit, 2,000 resamples, seed 20261123. D-real cluster: the contributor. D-synth cluster: the generation batch of 50 lines (section 3); the interval with the line as the cluster is printed beside it and the WIDER of the two is the one quoted (item 451). A cluster is drawn whole in every direction at once for a pooled mean.

## Pooled

| Set | Pool | Directions | Mean chrF++ | 95 percent interval (quoted) | By cluster | By line | One corpus chrF++ over all items |
|---|---|---:|---:|---|---|---|---:|
| D-real | English into the language | 5 | 71.25 | 67.85 to 74.14 | 67.85 to 74.14 | - | 67.89 |
| D-real | the language into English | 5 | 73.41 | 70.32 to 76.32 | 70.32 to 76.32 | - | 69.49 |
| D-real | all ten directions | 10 | 72.33 | 69.16 to 75.11 | 69.16 to 75.11 | - | 68.65 |
| D-synth | English into the 22 languages (mt out) | 22 | 69.48 | 69.00 to 70.01 | 69.00 to 70.01 | 69.00 to 69.95 | 69.65 |
| D-synth | the 22 languages into English (mt out) | 22 | 73.32 | 72.57 to 74.11 | 72.58 to 74.06 | 72.57 to 74.11 | 73.33 |
| D-synth | all 44 directions (mt out) | 44 | 71.40 | 70.84 to 71.97 | 70.87 to 71.98 | 70.84 to 71.97 | 71.46 |

## D-real per language (both directions; cluster = contributor)

| Language | Pairs | Contributors | English into the language | 95 percent interval | The language into English | 95 percent interval | Note |
|---|---:|---:|---:|---|---:|---|---|
| de | 2060 | 37 | 69.53 | 61.02 to 74.66 | 72.39 | 66.02 to 75.91 |  |
| es | 484 | 26 | 75.81 | 71.95 to 79.43 | 77.48 | 74.53 to 80.88 |  |
| fr | 3254 | 35 | 64.27 | 53.01 to 75.95 | 64.38 | 53.00 to 75.60 |  |
| it | 311 | 11 | 72.06 | 67.69 to 76.30 | 75.53 | 71.18 to 80.80 | at the floor: 311 pairs after the cap, floor 300 |
| nl | 457 | 18 | 74.56 | 72.25 to 78.56 | 77.28 | 74.07 to 82.07 |  |

## D-synth per language, English into the language (cluster = generation batch of 50 lines)

| Language | Rows scored | Lines | Batches | chrF++ | 95 percent interval (quoted) | By batch | By line | Gate chrF++ | Gate threshold | Gate margin | Note |
|---|---:|---:|---:|---:|---|---|---|---:|---:|---:|---|
| bg | 952 | 952 | 20 | 71.78 | 70.87 to 72.81 | 70.94 to 72.55 | 70.87 to 72.81 | 64.78 | 55.9 | +8.88 |  |
| cs | 952 | 952 | 20 | 64.69 | 63.55 to 65.83 | 63.55 to 65.83 | 63.63 to 65.74 | 57.93 | 50.3 | +7.63 |  |
| da | 950 | 950 | 20 | 73.85 | 72.97 to 74.75 | 73.04 to 74.78 | 72.97 to 74.75 | 67.65 | 60.7 | +6.95 |  |
| de | 955 | 955 | 20 | 71.50 | 70.60 to 72.47 | 70.60 to 72.47 | 70.58 to 72.44 | 66.17 | 56.2 | +9.97 |  |
| el | 954 | 954 | 20 | 73.96 | 73.01 to 74.91 | 73.10 to 74.82 | 73.01 to 74.91 | 53.73 | 45.1 | +8.63 |  |
| es | 944 | 944 | 20 | 78.62 | 77.79 to 79.44 | 77.88 to 79.32 | 77.79 to 79.44 | 53.65 | 48.0 | +5.65 |  |
| et | 945 | 945 | 20 | 64.70 | 63.79 to 65.55 | 63.93 to 65.43 | 63.79 to 65.55 | 57.27 | 54.9 | +2.37 |  |
| fi | 944 | 944 | 20 | 66.65 | 65.62 to 67.66 | 65.62 to 67.66 | 65.61 to 67.62 | 57.63 | 46.6 | +11.03 |  |
| fr | 953 | 953 | 20 | 77.28 | 76.37 to 78.17 | 76.58 to 77.93 | 76.37 to 78.17 | 70.99 | 63.6 | +7.39 |  |
| ga | 932 | 932 | 20 | 60.24 | 59.11 to 61.42 | 59.11 to 61.42 | 59.25 to 61.25 | 56.12 | 56.0 | +0.12 | narrow margin, above its bar |
| hr | 947 | 947 | 20 | 67.53 | 66.58 to 68.46 | 66.74 to 68.27 | 66.58 to 68.46 | 57.58 | 48.8 | +8.78 |  |
| hu | 938 | 938 | 20 | 61.31 | 60.33 to 62.25 | 60.36 to 62.27 | 60.33 to 62.25 | 56.86 | 45.4 | +11.46 |  |
| it | 956 | 956 | 20 | 72.74 | 71.79 to 73.70 | 72.05 to 73.36 | 71.79 to 73.70 | 56.84 | 51.0 | +5.84 |  |
| lt | 953 | 953 | 20 | 65.98 | 65.06 to 66.95 | 65.21 to 66.79 | 65.06 to 66.95 | 56.17 | 53.6 | +2.57 |  |
| lv | 945 | 945 | 20 | 67.81 | 66.77 to 68.92 | 66.77 to 68.92 | 66.86 to 68.74 | 58.38 | 55.7 | +2.68 |  |
| nl | 947 | 947 | 20 | 69.51 | 68.65 to 70.43 | 68.69 to 70.32 | 68.65 to 70.43 | 55.93 | 49.0 | +6.93 |  |
| pl | 921 | 921 | 20 | 66.51 | 65.21 to 67.84 | 65.21 to 67.84 | 65.49 to 67.52 | 50.79 | 43.5 | +7.29 |  |
| pt | 954 | 954 | 20 | 74.30 | 73.38 to 75.21 | 73.66 to 74.87 | 73.38 to 75.21 | 67.68 | 62.8 | +4.88 |  |
| ro | 948 | 948 | 20 | 75.22 | 74.28 to 76.17 | 74.39 to 75.97 | 74.28 to 76.17 | 63.28 | 56.2 | +7.08 |  |
| sk | 954 | 954 | 20 | 65.12 | 63.92 to 66.32 | 63.92 to 66.32 | 64.16 to 66.14 | 58.71 | 49.7 | +9.01 |  |
| sl | 934 | 934 | 20 | 65.44 | 64.47 to 66.44 | 64.54 to 66.40 | 64.47 to 66.44 | 58.26 | 48.7 | +9.56 |  |
| sv | 954 | 954 | 20 | 73.87 | 72.88 to 74.90 | 72.88 to 74.90 | 72.90 to 74.83 | 69.36 | 60.8 | +8.56 |  |

## D-synth per language, the language into English (cluster = generation batch of 50 lines)

| Language | Rows scored | Lines | Batches | chrF++ | 95 percent interval (quoted) | By batch | By line | Gate chrF++ | Gate threshold | Gate margin | Note |
|---|---:|---:|---:|---:|---|---|---|---:|---:|---:|---|
| bg | 952 | 952 | 20 | 73.79 | 72.77 to 74.82 | 72.82 to 74.76 | 72.77 to 74.82 | 64.78 | 55.9 | +8.88 |  |
| cs | 952 | 952 | 20 | 71.41 | 70.46 to 72.41 | 70.59 to 72.18 | 70.46 to 72.41 | 57.93 | 50.3 | +7.63 |  |
| da | 950 | 950 | 20 | 76.61 | 75.63 to 77.56 | 75.70 to 77.49 | 75.63 to 77.56 | 67.65 | 60.7 | +6.95 |  |
| de | 955 | 955 | 20 | 73.28 | 72.26 to 74.27 | 72.38 to 74.19 | 72.26 to 74.27 | 66.17 | 56.2 | +9.97 |  |
| el | 954 | 954 | 20 | 76.06 | 74.95 to 77.20 | 74.95 to 77.20 | 75.00 to 77.09 | 53.73 | 45.1 | +8.63 |  |
| es | 944 | 944 | 20 | 79.54 | 78.61 to 80.42 | 78.70 to 80.43 | 78.61 to 80.42 | 53.65 | 48.0 | +5.65 |  |
| et | 945 | 945 | 20 | 69.47 | 68.32 to 70.51 | 68.32 to 70.51 | 68.39 to 70.51 | 57.27 | 54.9 | +2.37 |  |
| fi | 944 | 944 | 20 | 69.83 | 68.68 to 71.02 | 68.68 to 71.02 | 68.89 to 70.77 | 57.63 | 46.6 | +11.03 |  |
| fr | 953 | 953 | 20 | 76.07 | 75.10 to 77.00 | 75.28 to 76.83 | 75.10 to 77.00 | 70.99 | 63.6 | +7.39 |  |
| ga | 932 | 932 | 20 | 69.59 | 68.46 to 70.68 | 68.46 to 70.68 | 68.49 to 70.65 | 56.12 | 56.0 | +0.12 | narrow margin, above its bar |
| hr | 947 | 947 | 20 | 74.14 | 73.15 to 75.13 | 73.26 to 75.03 | 73.15 to 75.13 | 57.58 | 48.8 | +8.78 |  |
| hu | 938 | 938 | 20 | 68.18 | 67.01 to 69.32 | 67.01 to 69.32 | 67.14 to 69.19 | 56.86 | 45.4 | +11.46 |  |
| it | 956 | 956 | 20 | 76.14 | 75.24 to 77.08 | 75.25 to 77.07 | 75.24 to 77.08 | 56.84 | 51.0 | +5.84 |  |
| lt | 953 | 953 | 20 | 68.97 | 67.87 to 69.93 | 67.87 to 69.93 | 67.99 to 69.91 | 56.17 | 53.6 | +2.57 |  |
| lv | 945 | 945 | 20 | 71.32 | 70.37 to 72.34 | 70.44 to 72.21 | 70.37 to 72.34 | 58.38 | 55.7 | +2.68 |  |
| nl | 947 | 947 | 20 | 74.81 | 73.84 to 75.76 | 73.90 to 75.69 | 73.84 to 75.76 | 55.93 | 49.0 | +6.93 |  |
| pl | 921 | 921 | 20 | 71.42 | 70.45 to 72.42 | 70.42 to 72.35 | 70.45 to 72.42 | 50.79 | 43.5 | +7.29 |  |
| pt | 954 | 954 | 20 | 77.71 | 76.72 to 78.73 | 76.72 to 78.73 | 76.78 to 78.63 | 67.68 | 62.8 | +4.88 |  |
| ro | 948 | 948 | 20 | 76.47 | 75.51 to 77.44 | 75.49 to 77.39 | 75.51 to 77.44 | 63.28 | 56.2 | +7.08 |  |
| sk | 954 | 954 | 20 | 70.82 | 69.89 to 71.80 | 70.07 to 71.56 | 69.89 to 71.80 | 58.71 | 49.7 | +9.01 |  |
| sl | 934 | 934 | 20 | 71.01 | 70.01 to 72.01 | 70.15 to 71.87 | 70.01 to 72.01 | 58.26 | 48.7 | +9.56 |  |
| sv | 954 | 954 | 20 | 76.52 | 75.56 to 77.48 | 75.66 to 77.29 | 75.56 to 77.48 | 69.36 | 60.8 | +8.56 |  |

## mt on D-synth (information only, no claim)

Maltese is below its gate bar on D-synth; its rows are scored and printed here only. information only, no claim. mt is in no pooled figure above.

| Direction | Rows | Batches | chrF++ | 95 percent interval (quoted) | By batch | By line |
|---|---:|---:|---:|---|---|---|
| en-mt | 945 | 20 | 55.35 | 54.28 to 56.40 | 54.28 to 56.40 | 54.40 to 56.35 |
| mt-en | 945 | 20 | 58.70 | 57.42 to 59.97 | 57.42 to 59.97 | 57.55 to 59.92 |

## Checks (item 340's report, every set)

| Set | Outputs | Empty | Cut off (token cap) | Copy of the source | Off-target (labelled) | Off-target above the reference | Not judged (short or unknown) |
|---|---:|---:|---:|---:|---:|---:|---:|
| D-real | 13132 | 0 | 0 | 18 | 0.34% | 0.17% | 19.75% |
| D-synth | 43554 | 0 | 6 | 1 | 0.19% | 0.18% | 8.57% |

Cut off: the server stopped at the token cap (finish reason length). Copy of the source: the output equals the source after whitespace is normalised. Off-target: the language rule of item 112 (pycld2, floor 80 letters, py3langid for an unknown); short sentences fall under the floor, where the script and closed-class word rule decides or the output is not judged, so the third column is stated beside the rate.

Per direction (set, direction, outputs, empty, cut off, copy, off-target labelled): see `per_direction.csv`.

## Coverage and deviations (item 414 and item 419)

Scored on real conversational text: de, es, fr, it, nl. Not tested on real conversational text: the 18 other languages, among them cs and et (no WMT26 file exists). D-synth has 995 lines, not the 1,000 of section 3; the validation set V-D of section 3 was never drawn; WMT26 is absent. D-synth is read in both directions (item 450); its references are the generator's translations, so for the language into English the English side is the line the generator was given.
