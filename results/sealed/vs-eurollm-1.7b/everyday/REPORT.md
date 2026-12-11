# The comparators on the sealed sets D-real and D-synth, and L2D2 minus each (PROTOCOL.md entries 107, 112, 114, 117, 118 and 177)

Leave-out list applied: yes. File `seals/d_real_d_synth.leave_out.json`, sha256 3b97ff91ad8070a2aaf8533e925d5a62937cae4fcd5bea1cc8ac18988436f523: 34 lines of D-synth, 782 rows. Row rule applied: yes. 326 rows with an empty, wrong-language or truncated reference (row flag unreliable_row or unreliable_both) outside the list were not requested, in either direction, and are in no score (item 417). D-real has no leave-out and no flagged row.

Systems: EuroLLM-9B (E9): 56,686 requests; EuroLLM-1.7B (E17): 56,686 requests. A comparator is requested only in the languages its documentation lists; a direction it does not cover is shown as not covered and is in no pooled figure of that system. Each system was read once on each set. S2 is read as L2D2: a failed row is refused (item 373).

Statistic: chrF++ (sacreBLEU, signature `nrefs:1|case:mixed|eff:yes|nc:6|nw:2|space:no|version:2.6.0`), one score per language and direction, the mean over the directions as the pooled score (entry 82), mt out. Interval: 95 percent, bootstrap with the cluster as the unit, 2,000 resamples, seed 20261123. D-real cluster: the contributor. D-synth cluster: the generation batch of 50 lines; the interval with the line as the cluster is printed beside it and the WIDER of the two is the one quoted, for each system and for L2D2 minus each system (entry 118 (a)). A cluster is drawn whole in every direction at once for a pooled mean. A failed, empty or truncated output of a comparator counts as wrong and no item is dropped (entry 108).

The paired difference L2D2 minus a system is on the directions both cover, pooled as the mean over them. No claim word is written: the read gives numbers and intervals.

## EuroLLM-9B (E9)

### Pooled (mean over the directions the system covers; mt out)

| Set | Pool | Directions | Mean chrF++ | 95 percent interval (quoted) | By cluster | By line | One corpus chrF++ over all items |
|---|---|---:|---:|---|---|---|---:|
| D-real | English into the language | 5 | 72.34 | 68.93 to 75.32 | 68.93 to 75.32 | - | 68.77 |
| D-real | the language into English | 5 | 74.78 | 71.58 to 77.67 | 71.58 to 77.67 | - | 71.01 |
| D-real | all directions | 10 | 73.56 | 70.40 to 76.34 | 70.40 to 76.34 | - | 69.83 |
| D-synth | English into the languages (mt out) | 22 | 69.34 | 68.88 to 69.85 | 68.88 to 69.85 | 68.89 to 69.80 | 69.57 |
| D-synth | the languages into English (mt out) | 22 | 74.27 | 73.49 to 75.04 | 73.49 to 75.04 | 73.51 to 75.02 | 74.27 |
| D-synth | all directions (mt out) | 44 | 71.80 | 71.25 to 72.41 | 71.25 to 72.41 | 71.25 to 72.36 | 71.89 |

### D-real per language (cluster = contributor)

| Language | English into the language | 95 percent interval (quoted) | The language into English | 95 percent interval (quoted) | Items | Note |
|---|---:|---|---:|---|---:|---|
| de | 71.08 | 62.90 to 76.37 | 72.85 | 65.60 to 77.48 | 2060 |  |
| es | 76.49 | 72.51 to 80.20 | 78.77 | 75.99 to 82.32 | 484 |  |
| fr | 64.55 | 53.65 to 75.94 | 66.78 | 54.37 to 77.97 | 3254 |  |
| it | 73.96 | 69.10 to 79.10 | 76.99 | 73.55 to 81.49 | 311 |  |
| nl | 75.62 | 71.54 to 80.61 | 78.49 | 75.18 to 82.24 | 457 |  |

### D-synth per language (cluster = generation batch of 50 lines; the wider of the interval by batch and by line is quoted)

| Language | English into the language | 95 percent interval (quoted) | The language into English | 95 percent interval (quoted) | Items | Note |
|---|---:|---|---:|---|---:|---|
| bg | 71.99 | 70.75 to 73.38 | 75.19 | 74.13 to 76.21 | 952 |  |
| cs | 63.11 | 62.00 to 64.15 | 72.82 | 71.80 to 73.79 | 952 |  |
| da | 73.78 | 72.92 to 74.66 | 77.09 | 76.08 to 78.11 | 950 |  |
| de | 74.19 | 73.14 to 75.21 | 74.99 | 73.93 to 76.06 | 955 |  |
| el | 70.13 | 69.12 to 71.15 | 77.40 | 76.29 to 78.48 | 954 |  |
| es | 80.79 | 79.91 to 81.64 | 80.28 | 79.33 to 81.20 | 944 |  |
| et | 63.69 | 62.66 to 64.72 | 66.85 | 65.45 to 68.22 | 945 |  |
| fi | 66.26 | 65.19 to 67.33 | 71.58 | 70.49 to 72.78 | 944 |  |
| fr | 79.04 | 78.07 to 79.99 | 77.69 | 76.77 to 78.60 | 953 |  |
| ga | 59.50 | 58.29 to 60.74 | 72.55 | 71.39 to 73.64 | 932 |  |
| hr | 60.75 | 59.75 to 61.75 | 74.48 | 73.50 to 75.47 | 947 |  |
| hu | 60.87 | 59.88 to 61.82 | 69.11 | 67.81 to 70.40 | 938 |  |
| it | 75.72 | 74.78 to 76.64 | 77.44 | 76.41 to 78.42 | 956 |  |
| lt | 65.32 | 64.41 to 66.19 | 68.92 | 67.88 to 69.90 | 953 |  |
| lv | 67.63 | 66.57 to 68.66 | 71.27 | 70.18 to 72.38 | 945 |  |
| nl | 70.55 | 69.70 to 71.41 | 76.14 | 75.19 to 77.06 | 947 |  |
| pl | 68.36 | 67.30 to 69.44 | 72.35 | 71.40 to 73.32 | 921 |  |
| pt | 74.94 | 73.98 to 75.88 | 79.02 | 78.02 to 80.07 | 954 |  |
| ro | 74.84 | 73.77 to 75.97 | 76.81 | 75.88 to 77.77 | 948 |  |
| sk | 65.67 | 64.65 to 66.77 | 71.86 | 70.92 to 72.84 | 954 |  |
| sl | 62.67 | 61.73 to 63.64 | 72.01 | 70.95 to 73.06 | 934 |  |
| sv | 75.76 | 74.56 to 76.91 | 77.97 | 77.02 to 78.91 | 954 |  |

### mt on D-synth (information only, no claim)

| Direction | Rows | chrF++ | 95 percent interval (quoted) |
|---|---:|---:|---|
| en-mt | 945 | 58.78 | 57.45 to 60.05 |
| mt-en | 945 | 69.57 | 68.12 to 71.02 |

mt is in no pooled figure. information only, no claim.

### Checks

| Set | Outputs | Failed | Empty | Cut off (token cap) | Copy of the source | Off-target (labelled) | Off-target above the reference | Not judged |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| D-real | 13132 | 0 | 0 | 3 | 42 | 0.40% | 0.23% | 18.80% |
| D-synth | 43554 | 0 | 0 | 10 | 95 | 0.53% | 0.51% | 9.01% |

Failed, empty and truncated outputs count as wrong and no item is dropped; they were D-real: 3 of 13132, D-synth: 10 of 43554 (the run is failed above 1 percent of a set-run, entry 118 (b)).

## EuroLLM-1.7B (E17)

### Pooled (mean over the directions the system covers; mt out)

| Set | Pool | Directions | Mean chrF++ | 95 percent interval (quoted) | By cluster | By line | One corpus chrF++ over all items |
|---|---|---:|---:|---|---|---|---:|
| D-real | English into the language | 5 | 65.57 | 62.50 to 68.52 | 62.50 to 68.52 | - | 62.51 |
| D-real | the language into English | 5 | 70.07 | 66.77 to 73.10 | 66.77 to 73.10 | - | 66.15 |
| D-real | all directions | 10 | 67.82 | 64.74 to 70.67 | 64.74 to 70.67 | - | 64.24 |
| D-synth | English into the languages (mt out) | 22 | 60.26 | 59.80 to 60.77 | 59.82 to 60.75 | 59.80 to 60.77 | 60.47 |
| D-synth | the languages into English (mt out) | 22 | 70.05 | 69.23 to 70.92 | 69.23 to 70.92 | 69.23 to 70.88 | 70.06 |
| D-synth | all directions (mt out) | 44 | 65.16 | 64.56 to 65.77 | 64.58 to 65.78 | 64.56 to 65.77 | 65.17 |

### D-real per language (cluster = contributor)

| Language | English into the language | 95 percent interval (quoted) | The language into English | 95 percent interval (quoted) | Items | Note |
|---|---:|---|---:|---|---:|---|
| de | 64.52 | 56.29 to 69.52 | 68.70 | 61.52 to 73.14 | 2060 |  |
| es | 69.65 | 65.80 to 72.82 | 74.31 | 71.63 to 77.96 | 484 |  |
| fr | 58.87 | 48.37 to 69.80 | 61.30 | 48.49 to 73.27 | 3254 |  |
| it | 66.00 | 62.79 to 71.32 | 71.25 | 67.57 to 76.52 | 311 |  |
| nl | 68.80 | 64.92 to 73.85 | 74.79 | 71.77 to 79.51 | 457 |  |

### D-synth per language (cluster = generation batch of 50 lines; the wider of the interval by batch and by line is quoted)

| Language | English into the language | 95 percent interval (quoted) | The language into English | 95 percent interval (quoted) | Items | Note |
|---|---:|---|---:|---|---:|---|
| bg | 63.94 | 63.01 to 64.98 | 70.74 | 69.69 to 71.84 | 952 |  |
| cs | 54.15 | 53.12 to 55.17 | 67.46 | 66.45 to 68.46 | 952 |  |
| da | 66.23 | 65.31 to 67.10 | 73.15 | 72.13 to 74.15 | 950 |  |
| de | 65.51 | 64.51 to 66.45 | 70.86 | 69.80 to 71.87 | 955 |  |
| el | 59.98 | 58.95 to 61.03 | 72.78 | 71.69 to 73.78 | 954 |  |
| es | 73.25 | 72.36 to 74.14 | 76.36 | 75.36 to 77.32 | 944 |  |
| et | 56.48 | 55.56 to 57.43 | 66.84 | 65.67 to 67.93 | 945 |  |
| fi | 56.19 | 55.08 to 57.29 | 66.89 | 65.92 to 67.94 | 944 |  |
| fr | 71.17 | 70.17 to 72.09 | 73.52 | 72.54 to 74.48 | 953 |  |
| ga | 45.97 | 45.04 to 46.85 | 65.38 | 63.72 to 66.95 | 932 |  |
| hr | 49.78 | 48.85 to 50.65 | 69.51 | 68.45 to 70.55 | 947 |  |
| hu | 50.67 | 49.78 to 51.55 | 64.53 | 63.16 to 65.84 | 938 |  |
| it | 66.44 | 65.48 to 67.40 | 72.95 | 71.97 to 73.90 | 956 |  |
| lt | 53.92 | 52.88 to 54.89 | 65.99 | 64.90 to 67.06 | 953 |  |
| lv | 59.61 | 58.62 to 60.61 | 68.14 | 67.05 to 69.28 | 945 |  |
| nl | 62.18 | 61.25 to 63.05 | 72.10 | 71.07 to 73.09 | 947 |  |
| pl | 57.62 | 56.62 to 58.63 | 68.12 | 67.04 to 69.17 | 921 |  |
| pt | 69.53 | 68.63 to 70.56 | 74.27 | 73.19 to 75.35 | 954 |  |
| ro | 66.33 | 65.29 to 67.36 | 72.92 | 71.91 to 73.91 | 948 |  |
| sk | 54.42 | 53.46 to 55.41 | 67.56 | 66.54 to 68.63 | 954 |  |
| sl | 55.36 | 54.39 to 56.31 | 67.57 | 66.49 to 68.68 | 934 |  |
| sv | 67.08 | 66.01 to 68.15 | 73.56 | 72.58 to 74.53 | 954 |  |

### mt on D-synth (information only, no claim)

| Direction | Rows | chrF++ | 95 percent interval (quoted) |
|---|---:|---:|---|
| en-mt | 945 | 46.14 | 45.30 to 47.01 |
| mt-en | 945 | 66.42 | 65.21 to 67.59 |

mt is in no pooled figure. information only, no claim.

### Checks

| Set | Outputs | Failed | Empty | Cut off (token cap) | Copy of the source | Off-target (labelled) | Off-target above the reference | Not judged |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| D-real | 13132 | 0 | 0 | 9 | 22 | 0.35% | 0.20% | 17.63% |
| D-synth | 43554 | 0 | 0 | 5 | 1 | 0.21% | 0.20% | 8.19% |

Failed, empty and truncated outputs count as wrong and no item is dropped; they were D-real: 9 of 13132, D-synth: 5 of 43554 (the run is failed above 1 percent of a set-run, entry 118 (b)).

## L2D2 minus each system

### L2D2 minus EuroLLM-9B (E9) (identical requests, the directions both cover, one draw shared)

| Set | Direction or pool | Directions | L2D2 chrF++ | System chrF++ | Difference | 95 percent interval (quoted) | By cluster | By line |
|---|---|---:|---:|---:|---:|---|---|---|
| D-real | English into the language (mean over directions) | 5 | 71.25 | 72.34 | -1.10 | -1.75 to -0.42 | -1.75 to -0.42 | - |
| D-real | all directions (mean over directions) | 10 | 72.33 | 73.56 | -1.23 | -1.71 to -0.65 | -1.71 to -0.65 | - |
| D-real | the language into English (mean over directions) | 5 | 73.41 | 74.78 | -1.37 | -2.02 to -0.54 | -2.02 to -0.54 | - |
| D-real | de-en | 1 | 72.39 | 72.85 | -0.47 | -1.98 to +1.22 | -1.98 to +1.22 | - |
| D-real | en-de | 1 | 69.53 | 71.08 | -1.54 | -2.59 to -0.52 | -2.59 to -0.52 | - |
| D-real | en-es | 1 | 75.81 | 76.49 | -0.68 | -1.35 to +0.11 | -1.35 to +0.11 | - |
| D-real | en-fr | 1 | 64.27 | 64.55 | -0.29 | -1.11 to +0.14 | -1.11 to +0.14 | - |
| D-real | en-it | 1 | 72.06 | 73.96 | -1.90 | -3.54 to -0.33 | -3.54 to -0.33 | - |
| D-real | en-nl | 1 | 74.56 | 75.62 | -1.06 | -3.36 to +1.61 | -3.36 to +1.61 | - |
| D-real | es-en | 1 | 77.48 | 78.77 | -1.29 | -2.82 to -0.09 | -2.82 to -0.09 | - |
| D-real | fr-en | 1 | 64.38 | 66.78 | -2.40 | -3.54 to +0.54 | -3.54 to +0.54 | - |
| D-real | it-en | 1 | 75.53 | 76.99 | -1.46 | -2.66 to -0.52 | -2.66 to -0.52 | - |
| D-real | nl-en | 1 | 77.28 | 78.49 | -1.22 | -2.81 to +0.86 | -2.81 to +0.86 | - |
| D-synth | English into the languages (mt out) (mean over directions) | 22 | 69.48 | 69.34 | +0.14 | -0.09 to +0.37 | -0.05 to +0.33 | -0.09 to +0.37 |
| D-synth | all directions (mt out) (mean over directions) | 44 | 71.40 | 71.80 | -0.40 | -0.57 to -0.22 | -0.52 to -0.28 | -0.57 to -0.22 |
| D-synth | the languages into English (mt out) (mean over directions) | 22 | 73.32 | 74.27 | -0.94 | -1.20 to -0.71 | -1.14 to -0.76 | -1.20 to -0.71 |
| D-synth | bg-en | 1 | 73.79 | 75.19 | -1.40 | -1.93 to -0.88 | -1.93 to -0.88 | -1.90 to -0.89 |
| D-synth | cs-en | 1 | 71.41 | 72.82 | -1.41 | -2.00 to -0.82 | -1.90 to -0.95 | -2.00 to -0.82 |
| D-synth | da-en | 1 | 76.61 | 77.09 | -0.48 | -1.14 to +0.11 | -1.14 to +0.11 | -1.00 to +0.01 |
| D-synth | de-en | 1 | 73.28 | 74.99 | -1.71 | -2.29 to -1.14 | -2.23 to -1.18 | -2.29 to -1.14 |
| D-synth | el-en | 1 | 76.06 | 77.40 | -1.34 | -1.87 to -0.80 | -1.67 to -1.03 | -1.87 to -0.80 |
| D-synth | en-bg | 1 | 71.78 | 71.99 | -0.21 | -1.37 to +1.06 | -1.37 to +1.06 | -1.09 to +0.71 |
| D-synth | en-cs | 1 | 64.69 | 63.11 | +1.58 | +0.62 to +2.61 | +0.78 to +2.39 | +0.62 to +2.61 |
| D-synth | en-da | 1 | 73.85 | 73.78 | +0.07 | -0.81 to +0.97 | -0.81 to +0.97 | -0.70 to +0.83 |
| D-synth | en-de | 1 | 71.50 | 74.19 | -2.70 | -3.60 to -1.78 | -3.42 to -1.95 | -3.60 to -1.78 |
| D-synth | en-el | 1 | 73.96 | 70.13 | +3.83 | +2.85 to +4.85 | +2.85 to +4.85 | +2.83 to +4.73 |
| D-synth | en-es | 1 | 78.62 | 80.79 | -2.17 | -2.95 to -1.37 | -2.86 to -1.54 | -2.95 to -1.37 |
| D-synth | en-et | 1 | 64.70 | 63.69 | +1.01 | +0.03 to +2.09 | +0.03 to +2.09 | +0.12 to +1.92 |
| D-synth | en-fi | 1 | 66.65 | 66.26 | +0.39 | -0.55 to +1.29 | -0.42 to +1.28 | -0.55 to +1.29 |
| D-synth | en-fr | 1 | 77.28 | 79.04 | -1.76 | -2.76 to -0.84 | -2.76 to -0.84 | -2.55 to -1.01 |
| D-synth | en-ga | 1 | 60.24 | 59.50 | +0.74 | -0.22 to +1.67 | -0.08 to +1.47 | -0.22 to +1.67 |
| D-synth | en-hr | 1 | 67.53 | 60.75 | +6.78 | +5.74 to +7.80 | +5.83 to +7.65 | +5.74 to +7.80 |
| D-synth | en-hu | 1 | 61.31 | 60.87 | +0.44 | -0.49 to +1.37 | -0.57 to +1.25 | -0.49 to +1.37 |
| D-synth | en-it | 1 | 72.74 | 75.72 | -2.98 | -3.79 to -2.20 | -3.58 to -2.39 | -3.79 to -2.20 |
| D-synth | en-lt | 1 | 65.98 | 65.32 | +0.66 | -0.23 to +1.58 | -0.00 to +1.30 | -0.23 to +1.58 |
| D-synth | en-lv | 1 | 67.81 | 67.63 | +0.18 | -0.78 to +1.20 | -0.78 to +1.20 | -0.74 to +1.09 |
| D-synth | en-nl | 1 | 69.51 | 70.55 | -1.04 | -1.87 to -0.26 | -1.80 to -0.28 | -1.87 to -0.26 |
| D-synth | en-pl | 1 | 66.51 | 68.36 | -1.85 | -2.91 to -0.84 | -2.57 to -1.04 | -2.91 to -0.84 |
| D-synth | en-pt | 1 | 74.30 | 74.94 | -0.64 | -1.56 to +0.29 | -1.56 to +0.29 | -1.49 to +0.27 |
| D-synth | en-ro | 1 | 75.22 | 74.84 | +0.37 | -0.72 to +1.39 | -0.72 to +1.39 | -0.51 to +1.22 |
| D-synth | en-sk | 1 | 65.12 | 65.67 | -0.56 | -1.52 to +0.47 | -1.31 to +0.24 | -1.52 to +0.47 |
| D-synth | en-sl | 1 | 65.44 | 62.67 | +2.76 | +1.73 to +3.74 | +1.81 to +3.68 | +1.73 to +3.74 |
| D-synth | en-sv | 1 | 73.87 | 75.76 | -1.88 | -2.69 to -1.10 | -2.61 to -1.17 | -2.69 to -1.10 |
| D-synth | es-en | 1 | 79.54 | 80.28 | -0.75 | -1.31 to -0.17 | -1.29 to -0.19 | -1.31 to -0.17 |
| D-synth | et-en | 1 | 69.47 | 66.85 | +2.62 | +1.52 to +3.74 | +1.57 to +3.75 | +1.52 to +3.74 |
| D-synth | fi-en | 1 | 69.83 | 71.58 | -1.75 | -2.58 to -0.92 | -2.58 to -0.92 | -2.36 to -1.11 |
| D-synth | fr-en | 1 | 76.07 | 77.69 | -1.63 | -2.20 to -1.04 | -2.20 to -1.04 | -2.13 to -1.10 |
| D-synth | ga-en | 1 | 69.59 | 72.55 | -2.96 | -3.67 to -2.29 | -3.67 to -2.29 | -3.62 to -2.34 |
| D-synth | hr-en | 1 | 74.14 | 74.48 | -0.35 | -0.85 to +0.19 | -0.86 to +0.06 | -0.85 to +0.19 |
| D-synth | hu-en | 1 | 68.18 | 69.11 | -0.94 | -1.55 to -0.35 | -1.48 to -0.40 | -1.55 to -0.35 |
| D-synth | it-en | 1 | 76.14 | 77.44 | -1.31 | -1.90 to -0.72 | -1.90 to -0.72 | -1.89 to -0.74 |
| D-synth | lt-en | 1 | 68.97 | 68.92 | +0.05 | -0.61 to +0.76 | -0.43 to +0.51 | -0.61 to +0.76 |
| D-synth | lv-en | 1 | 71.32 | 71.27 | +0.04 | -0.64 to +0.76 | -0.62 to +0.69 | -0.64 to +0.76 |
| D-synth | nl-en | 1 | 74.81 | 76.14 | -1.33 | -1.89 to -0.77 | -1.80 to -0.89 | -1.89 to -0.77 |
| D-synth | pl-en | 1 | 71.42 | 72.35 | -0.93 | -1.53 to -0.33 | -1.39 to -0.41 | -1.53 to -0.33 |
| D-synth | pt-en | 1 | 77.71 | 79.02 | -1.30 | -1.95 to -0.77 | -1.95 to -0.77 | -1.84 to -0.81 |
| D-synth | ro-en | 1 | 76.47 | 76.81 | -0.34 | -0.85 to +0.19 | -0.78 to +0.13 | -0.85 to +0.19 |
| D-synth | sk-en | 1 | 70.82 | 71.86 | -1.04 | -1.60 to -0.51 | -1.54 to -0.50 | -1.60 to -0.51 |
| D-synth | sl-en | 1 | 71.01 | 72.01 | -1.00 | -1.60 to -0.39 | -1.55 to -0.41 | -1.60 to -0.39 |
| D-synth | sv-en | 1 | 76.52 | 77.97 | -1.46 | -2.01 to -0.92 | -1.92 to -1.02 | -2.01 to -0.92 |

mt on D-synth (information only, no claim): en-mt -3.43 (-4.69 to -2.27); mt-en -10.87 (-12.18 to -9.29).

### L2D2 minus EuroLLM-1.7B (E17) (identical requests, the directions both cover, one draw shared)

| Set | Direction or pool | Directions | L2D2 chrF++ | System chrF++ | Difference | 95 percent interval (quoted) | By cluster | By line |
|---|---|---:|---:|---:|---:|---|---|---|
| D-real | English into the language (mean over directions) | 5 | 71.25 | 65.57 | +5.68 | +4.65 to +6.40 | +4.65 to +6.40 | - |
| D-real | all directions (mean over directions) | 10 | 72.33 | 67.82 | +4.51 | +3.77 to +5.02 | +3.77 to +5.02 | - |
| D-real | the language into English (mean over directions) | 5 | 73.41 | 70.07 | +3.34 | +2.59 to +4.02 | +2.59 to +4.02 | - |
| D-real | de-en | 1 | 72.39 | 68.70 | +3.69 | +2.35 to +5.60 | +2.35 to +5.60 | - |
| D-real | en-de | 1 | 69.53 | 64.52 | +5.01 | +4.18 to +6.01 | +4.18 to +6.01 | - |
| D-real | en-es | 1 | 75.81 | 69.65 | +6.16 | +4.72 to +7.53 | +4.72 to +7.53 | - |
| D-real | en-fr | 1 | 64.27 | 58.87 | +5.40 | +3.99 to +6.32 | +3.99 to +6.32 | - |
| D-real | en-it | 1 | 72.06 | 66.00 | +6.06 | +2.71 to +7.05 | +2.71 to +7.05 | - |
| D-real | en-nl | 1 | 74.56 | 68.80 | +5.76 | +3.86 to +8.51 | +3.86 to +8.51 | - |
| D-real | es-en | 1 | 77.48 | 74.31 | +3.17 | +1.61 to +4.27 | +1.61 to +4.27 | - |
| D-real | fr-en | 1 | 64.38 | 61.30 | +3.08 | +1.96 to +4.98 | +1.96 to +4.98 | - |
| D-real | it-en | 1 | 75.53 | 71.25 | +4.28 | +2.73 to +5.08 | +2.73 to +5.08 | - |
| D-real | nl-en | 1 | 77.28 | 74.79 | +2.48 | +0.90 to +3.92 | +0.90 to +3.92 | - |
| D-synth | English into the languages (mt out) (mean over directions) | 22 | 69.48 | 60.26 | +9.22 | +8.94 to +9.47 | +8.98 to +9.45 | +8.94 to +9.47 |
| D-synth | all directions (mt out) (mean over directions) | 44 | 71.40 | 65.16 | +6.24 | +6.04 to +6.45 | +6.11 to +6.39 | +6.04 to +6.45 |
| D-synth | the languages into English (mt out) (mean over directions) | 22 | 73.32 | 70.05 | +3.27 | +2.99 to +3.56 | +3.02 to +3.52 | +2.99 to +3.56 |
| D-synth | bg-en | 1 | 73.79 | 70.74 | +3.05 | +2.43 to +3.68 | +2.43 to +3.68 | +2.50 to +3.65 |
| D-synth | cs-en | 1 | 71.41 | 67.46 | +3.95 | +3.17 to +4.68 | +3.17 to +4.68 | +3.29 to +4.60 |
| D-synth | da-en | 1 | 76.61 | 73.15 | +3.46 | +2.85 to +4.07 | +2.85 to +4.07 | +2.92 to +4.03 |
| D-synth | de-en | 1 | 73.28 | 70.86 | +2.42 | +1.82 to +3.07 | +1.82 to +3.07 | +1.82 to +3.02 |
| D-synth | el-en | 1 | 76.06 | 72.78 | +3.29 | +2.67 to +3.90 | +2.73 to +3.79 | +2.67 to +3.90 |
| D-synth | en-bg | 1 | 71.78 | 63.94 | +7.85 | +6.96 to +8.81 | +6.92 to +8.70 | +6.96 to +8.81 |
| D-synth | en-cs | 1 | 64.69 | 54.15 | +10.54 | +9.56 to +11.56 | +9.63 to +11.50 | +9.56 to +11.56 |
| D-synth | en-da | 1 | 73.85 | 66.23 | +7.62 | +6.79 to +8.48 | +6.79 to +8.48 | +6.81 to +8.45 |
| D-synth | en-de | 1 | 71.50 | 65.51 | +5.99 | +5.05 to +6.99 | +5.05 to +6.99 | +5.08 to +6.94 |
| D-synth | en-el | 1 | 73.96 | 59.98 | +13.98 | +12.98 to +14.90 | +13.20 to +14.74 | +12.98 to +14.90 |
| D-synth | en-es | 1 | 78.62 | 73.25 | +5.37 | +4.57 to +6.19 | +4.65 to +6.11 | +4.57 to +6.19 |
| D-synth | en-et | 1 | 64.70 | 56.48 | +8.22 | +7.26 to +9.17 | +7.51 to +8.93 | +7.26 to +9.17 |
| D-synth | en-fi | 1 | 66.65 | 56.19 | +10.46 | +9.45 to +11.46 | +9.45 to +11.46 | +9.52 to +11.39 |
| D-synth | en-fr | 1 | 77.28 | 71.17 | +6.11 | +5.19 to +7.02 | +5.19 to +7.02 | +5.26 to +6.96 |
| D-synth | en-ga | 1 | 60.24 | 45.97 | +14.27 | +13.34 to +15.22 | +13.46 to +15.09 | +13.34 to +15.22 |
| D-synth | en-hr | 1 | 67.53 | 49.78 | +17.75 | +16.77 to +18.76 | +16.97 to +18.51 | +16.77 to +18.76 |
| D-synth | en-hu | 1 | 61.31 | 50.67 | +10.64 | +9.73 to +11.59 | +9.94 to +11.34 | +9.73 to +11.59 |
| D-synth | en-it | 1 | 72.74 | 66.44 | +6.29 | +5.41 to +7.19 | +5.49 to +6.99 | +5.41 to +7.19 |
| D-synth | en-lt | 1 | 65.98 | 53.92 | +12.06 | +11.04 to +13.12 | +11.04 to +13.12 | +11.11 to +13.02 |
| D-synth | en-lv | 1 | 67.81 | 59.61 | +8.20 | +7.06 to +9.50 | +7.06 to +9.50 | +7.28 to +9.09 |
| D-synth | en-nl | 1 | 69.51 | 62.18 | +7.34 | +6.41 to +8.24 | +6.41 to +8.24 | +6.45 to +8.20 |
| D-synth | en-pl | 1 | 66.51 | 57.62 | +8.89 | +7.56 to +10.05 | +7.56 to +10.05 | +7.81 to +9.97 |
| D-synth | en-pt | 1 | 74.30 | 69.53 | +4.77 | +3.91 to +5.63 | +3.93 to +5.65 | +3.91 to +5.63 |
| D-synth | en-ro | 1 | 75.22 | 66.33 | +8.88 | +7.87 to +9.87 | +7.87 to +9.87 | +7.91 to +9.83 |
| D-synth | en-sk | 1 | 65.12 | 54.42 | +10.70 | +9.68 to +11.72 | +9.96 to +11.30 | +9.68 to +11.72 |
| D-synth | en-sl | 1 | 65.44 | 55.36 | +10.08 | +9.06 to +11.11 | +9.17 to +10.97 | +9.06 to +11.11 |
| D-synth | en-sv | 1 | 73.87 | 67.08 | +6.80 | +5.94 to +7.67 | +5.97 to +7.57 | +5.94 to +7.67 |
| D-synth | es-en | 1 | 79.54 | 76.36 | +3.17 | +2.57 to +3.79 | +2.70 to +3.64 | +2.57 to +3.79 |
| D-synth | et-en | 1 | 69.47 | 66.84 | +2.63 | +1.96 to +3.29 | +2.03 to +3.23 | +1.96 to +3.29 |
| D-synth | fi-en | 1 | 69.83 | 66.89 | +2.93 | +2.27 to +3.58 | +2.50 to +3.39 | +2.27 to +3.58 |
| D-synth | fr-en | 1 | 76.07 | 73.52 | +2.55 | +1.98 to +3.09 | +1.97 to +3.09 | +1.98 to +3.09 |
| D-synth | ga-en | 1 | 69.59 | 65.38 | +4.21 | +3.16 to +5.30 | +3.16 to +5.30 | +3.41 to +5.08 |
| D-synth | hr-en | 1 | 74.14 | 69.51 | +4.63 | +3.97 to +5.37 | +4.08 to +5.07 | +3.97 to +5.37 |
| D-synth | hu-en | 1 | 68.18 | 64.53 | +3.65 | +2.97 to +4.29 | +3.01 to +4.20 | +2.97 to +4.29 |
| D-synth | it-en | 1 | 76.14 | 72.95 | +3.19 | +2.64 to +3.79 | +2.66 to +3.71 | +2.64 to +3.79 |
| D-synth | lt-en | 1 | 68.97 | 65.99 | +2.98 | +2.34 to +3.65 | +2.35 to +3.59 | +2.34 to +3.65 |
| D-synth | lv-en | 1 | 71.32 | 68.14 | +3.17 | +2.38 to +4.01 | +2.38 to +4.01 | +2.47 to +3.90 |
| D-synth | nl-en | 1 | 74.81 | 72.10 | +2.71 | +2.14 to +3.29 | +2.31 to +3.11 | +2.14 to +3.29 |
| D-synth | pl-en | 1 | 71.42 | 68.12 | +3.30 | +2.69 to +3.93 | +2.86 to +3.77 | +2.69 to +3.93 |
| D-synth | pt-en | 1 | 77.71 | 74.27 | +3.44 | +2.80 to +4.11 | +2.80 to +4.11 | +2.84 to +4.09 |
| D-synth | ro-en | 1 | 76.47 | 72.92 | +3.56 | +2.95 to +4.16 | +3.12 to +4.03 | +2.95 to +4.16 |
| D-synth | sk-en | 1 | 70.82 | 67.56 | +3.26 | +2.61 to +3.87 | +2.66 to +3.83 | +2.61 to +3.87 |
| D-synth | sl-en | 1 | 71.01 | 67.57 | +3.44 | +2.82 to +4.09 | +2.89 to +3.93 | +2.82 to +4.09 |
| D-synth | sv-en | 1 | 76.52 | 73.56 | +2.96 | +2.40 to +3.53 | +2.53 to +3.38 | +2.40 to +3.53 |

mt on D-synth (information only, no claim): en-mt +9.21 (+8.33 to +10.14); mt-en -7.72 (-8.63 to -6.80).

## Coverage and deviations (item 414 and item 419)

Scored on real conversational text: de, es, fr, it, nl. Not tested on real conversational text: the 18 other languages. D-synth has 995 lines, not the 1,000 of section 3; WMT26 is absent. D-synth is read in both directions (item 450); its references are the generator's translations, so for the language into English the English side is the line the generator was given.
