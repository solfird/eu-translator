# The comparators on the sealed sets D-real and D-synth, and L2D2 minus each (PROTOCOL.md entries 107, 112, 114, 117, 118 and 177)

Leave-out list applied: yes. File `seals/d_real_d_synth.leave_out.json`, sha256 3b97ff91ad8070a2aaf8533e925d5a62937cae4fcd5bea1cc8ac18988436f523: 34 lines of D-synth, 782 rows. Row rule applied: yes. 326 rows with an empty, wrong-language or truncated reference (row flag unreliable_row or unreliable_both) outside the list were not requested, in either direction, and are in no score (item 417). D-real has no leave-out and no flagged row.

Systems: EuroLLM-9B (E9): 56,686 requests; Tower-Plus-2B (TP): 37,764 requests. A comparator is requested only in the languages its documentation lists; a direction it does not cover is shown as not covered and is in no pooled figure of that system. Each system was read once on each set. S2 is read as L2D2: a failed row is refused (item 373).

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

## Tower-Plus-2B (TP)

### Pooled (mean over the directions the system covers; mt out)

| Set | Pool | Directions | Mean chrF++ | 95 percent interval (quoted) | By cluster | By line | One corpus chrF++ over all items |
|---|---|---:|---:|---|---|---|---:|
| D-real | English into the language | 5 | 70.22 | 66.83 to 73.26 | 66.83 to 73.26 | - | 66.36 |
| D-real | the language into English | 5 | 73.42 | 70.10 to 76.33 | 70.10 to 76.33 | - | 69.80 |
| D-real | all directions | 10 | 71.82 | 68.59 to 74.71 | 68.59 to 74.71 | - | 68.00 |
| D-synth | English into the languages (mt out) | 13 | 70.72 | 70.18 to 71.27 | 70.18 to 71.27 | 70.23 to 71.24 | 70.94 |
| D-synth | the languages into English (mt out) | 13 | 75.34 | 74.52 to 76.18 | 74.52 to 76.18 | 74.60 to 76.10 | 75.35 |
| D-synth | all directions (mt out) | 26 | 73.03 | 72.41 to 73.70 | 72.41 to 73.70 | 72.48 to 73.59 | 73.10 |

### D-real per language (cluster = contributor)

| Language | English into the language | 95 percent interval (quoted) | The language into English | 95 percent interval (quoted) | Items | Note |
|---|---:|---|---:|---|---:|---|
| de | 68.55 | 60.67 to 73.83 | 73.14 | 66.48 to 76.97 | 2060 |  |
| es | 74.70 | 70.55 to 78.42 | 76.89 | 73.45 to 80.74 | 484 |  |
| fr | 62.04 | 50.70 to 73.75 | 64.63 | 52.08 to 76.52 | 3254 |  |
| it | 71.79 | 67.52 to 76.39 | 75.39 | 71.63 to 79.95 | 311 |  |
| nl | 74.02 | 71.18 to 79.74 | 77.03 | 73.73 to 80.53 | 457 |  |

### D-synth per language (cluster = generation batch of 50 lines; the wider of the interval by batch and by line is quoted)

| Language | English into the language | 95 percent interval (quoted) | The language into English | 95 percent interval (quoted) | Items | Note |
|---|---:|---|---:|---|---:|---|
| bg | not covered |  | not covered |  |  | not covered: no request, in no pooled figure |
| cs | 63.35 | 62.14 to 64.46 | 72.27 | 71.25 to 73.27 | 952 |  |
| da | 73.69 | 72.78 to 74.60 | 77.63 | 76.58 to 78.75 | 950 |  |
| de | 71.64 | 70.71 to 72.55 | 74.40 | 73.39 to 75.46 | 955 |  |
| el | not covered |  | not covered |  |  | not covered: no request, in no pooled figure |
| es | 78.84 | 77.89 to 79.71 | 79.65 | 78.69 to 80.63 | 944 |  |
| et | not covered |  | not covered |  |  | not covered: no request, in no pooled figure |
| fi | 65.21 | 64.13 to 66.37 | 71.41 | 70.09 to 72.79 | 944 |  |
| fr | 76.50 | 75.51 to 77.39 | 77.02 | 76.08 to 77.96 | 953 |  |
| ga | not covered |  | not covered |  |  | not covered: no request, in no pooled figure |
| hr | not covered |  | not covered |  |  | not covered: no request, in no pooled figure |
| hu | 59.63 | 58.44 to 60.73 | 68.97 | 67.82 to 70.11 | 938 |  |
| it | 72.24 | 71.33 to 73.17 | 76.54 | 75.54 to 77.55 | 956 |  |
| lt | not covered |  | not covered |  |  | not covered: no request, in no pooled figure |
| lv | not covered |  | not covered |  |  | not covered: no request, in no pooled figure |
| nl | 70.06 | 69.23 to 70.90 | 75.62 | 74.62 to 76.57 | 947 |  |
| pl | 65.83 | 64.77 to 66.87 | 72.41 | 71.41 to 73.44 | 921 |  |
| pt | 74.80 | 73.89 to 75.80 | 78.73 | 77.82 to 79.72 | 954 |  |
| ro | 73.37 | 72.45 to 74.32 | 77.04 | 76.07 to 77.97 | 948 |  |
| sk | not covered |  | not covered |  |  | not covered: no request, in no pooled figure |
| sl | not covered |  | not covered |  |  | not covered: no request, in no pooled figure |
| sv | 74.18 | 73.04 to 75.27 | 77.66 | 76.65 to 78.65 | 954 |  |

### mt on D-synth (information only, no claim)

mt is not covered by this system on D-synth: nothing to print.

### Checks

| Set | Outputs | Failed | Empty | Cut off (token cap) | Copy of the source | Off-target (labelled) | Off-target above the reference | Not judged |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| D-real | 13132 | 0 | 0 | 0 | 18 | 0.33% | 0.18% | 18.60% |
| D-synth | 24632 | 0 | 0 | 1 | 1 | 0.11% | 0.11% | 8.20% |

Failed, empty and truncated outputs count as wrong and no item is dropped; they were D-real: 0 of 13132, D-synth: 1 of 24632 (the run is failed above 1 percent of a set-run, entry 118 (b)).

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

### L2D2 minus Tower-Plus-2B (TP) (identical requests, the directions both cover, one draw shared)

| Set | Direction or pool | Directions | L2D2 chrF++ | System chrF++ | Difference | 95 percent interval (quoted) | By cluster | By line |
|---|---|---:|---:|---:|---:|---|---|---|
| D-real | English into the language (mean over directions) | 5 | 71.25 | 70.22 | +1.02 | +0.42 to +1.44 | +0.42 to +1.44 | - |
| D-real | all directions (mean over directions) | 10 | 72.33 | 71.82 | +0.51 | +0.20 to +0.81 | +0.20 to +0.81 | - |
| D-real | the language into English (mean over directions) | 5 | 73.41 | 73.42 | -0.00 | -0.54 to +0.71 | -0.54 to +0.71 | - |
| D-real | de-en | 1 | 72.39 | 73.14 | -0.75 | -1.48 to -0.04 | -1.48 to -0.04 | - |
| D-real | en-de | 1 | 69.53 | 68.55 | +0.98 | -0.23 to +2.08 | -0.23 to +2.08 | - |
| D-real | en-es | 1 | 75.81 | 74.70 | +1.10 | +0.30 to +1.87 | +0.30 to +1.87 | - |
| D-real | en-fr | 1 | 64.27 | 62.04 | +2.23 | +0.89 to +2.93 | +0.89 to +2.93 | - |
| D-real | en-it | 1 | 72.06 | 71.79 | +0.27 | -0.70 to +1.18 | -0.70 to +1.18 | - |
| D-real | en-nl | 1 | 74.56 | 74.02 | +0.54 | -1.44 to +1.59 | -1.44 to +1.59 | - |
| D-real | es-en | 1 | 77.48 | 76.89 | +0.59 | -0.77 to +1.93 | -0.77 to +1.93 | - |
| D-real | fr-en | 1 | 64.38 | 64.63 | -0.25 | -1.21 to +1.57 | -1.21 to +1.57 | - |
| D-real | it-en | 1 | 75.53 | 75.39 | +0.15 | -0.85 to +1.36 | -0.85 to +1.36 | - |
| D-real | nl-en | 1 | 77.28 | 77.03 | +0.25 | -1.25 to +2.37 | -1.25 to +2.37 | - |
| D-synth | English into the languages (mt out) (mean over directions) | 13 | 71.23 | 70.72 | +0.52 | +0.26 to +0.76 | +0.33 to +0.72 | +0.26 to +0.76 |
| D-synth | all directions (mt out) (mean over directions) | 26 | 72.85 | 73.03 | -0.18 | -0.39 to +0.02 | -0.39 to +0.02 | -0.38 to +0.03 |
| D-synth | the languages into English (mt out) (mean over directions) | 13 | 74.46 | 75.34 | -0.88 | -1.24 to -0.57 | -1.24 to -0.57 | -1.18 to -0.56 |
| D-synth | cs-en | 1 | 71.41 | 72.27 | -0.87 | -1.62 to -0.20 | -1.62 to -0.20 | -1.51 to -0.22 |
| D-synth | da-en | 1 | 76.61 | 77.63 | -1.02 | -1.67 to -0.40 | -1.67 to -0.40 | -1.54 to -0.50 |
| D-synth | de-en | 1 | 73.28 | 74.40 | -1.12 | -1.71 to -0.48 | -1.71 to -0.48 | -1.71 to -0.49 |
| D-synth | en-cs | 1 | 64.69 | 63.35 | +1.34 | +0.45 to +2.26 | +0.64 to +2.00 | +0.45 to +2.26 |
| D-synth | en-da | 1 | 73.85 | 73.69 | +0.16 | -0.56 to +0.90 | -0.50 to +0.86 | -0.56 to +0.90 |
| D-synth | en-de | 1 | 71.50 | 71.64 | -0.14 | -1.05 to +0.83 | -1.05 to +0.83 | -1.01 to +0.77 |
| D-synth | en-es | 1 | 78.62 | 78.84 | -0.22 | -0.93 to +0.47 | -0.83 to +0.33 | -0.93 to +0.47 |
| D-synth | en-fi | 1 | 66.65 | 65.21 | +1.45 | +0.46 to +2.37 | +0.68 to +2.38 | +0.46 to +2.37 |
| D-synth | en-fr | 1 | 77.28 | 76.50 | +0.78 | +0.04 to +1.53 | +0.18 to +1.45 | +0.04 to +1.53 |
| D-synth | en-hu | 1 | 61.31 | 59.63 | +1.68 | +0.80 to +2.61 | +0.80 to +2.61 | +0.79 to +2.56 |
| D-synth | en-it | 1 | 72.74 | 72.24 | +0.50 | -0.31 to +1.24 | -0.13 to +1.11 | -0.31 to +1.24 |
| D-synth | en-nl | 1 | 69.51 | 70.06 | -0.54 | -1.33 to +0.23 | -1.33 to +0.23 | -1.32 to +0.20 |
| D-synth | en-pl | 1 | 66.51 | 65.83 | +0.68 | -0.26 to +1.61 | -0.04 to +1.41 | -0.26 to +1.61 |
| D-synth | en-pt | 1 | 74.30 | 74.80 | -0.50 | -1.32 to +0.22 | -1.32 to +0.22 | -1.22 to +0.24 |
| D-synth | en-ro | 1 | 75.22 | 73.37 | +1.84 | +0.96 to +2.72 | +1.18 to +2.52 | +0.96 to +2.72 |
| D-synth | en-sv | 1 | 73.87 | 74.18 | -0.31 | -1.05 to +0.45 | -1.08 to +0.41 | -1.05 to +0.45 |
| D-synth | es-en | 1 | 79.54 | 79.65 | -0.12 | -0.72 to +0.50 | -0.73 to +0.48 | -0.72 to +0.50 |
| D-synth | fi-en | 1 | 69.83 | 71.41 | -1.58 | -2.24 to -0.92 | -2.18 to -0.95 | -2.24 to -0.92 |
| D-synth | fr-en | 1 | 76.07 | 77.02 | -0.95 | -1.71 to -0.25 | -1.71 to -0.25 | -1.55 to -0.37 |
| D-synth | hu-en | 1 | 68.18 | 68.97 | -0.80 | -1.47 to -0.18 | -1.37 to -0.22 | -1.47 to -0.18 |
| D-synth | it-en | 1 | 76.14 | 76.54 | -0.41 | -0.99 to +0.21 | -0.96 to +0.15 | -0.99 to +0.21 |
| D-synth | nl-en | 1 | 74.81 | 75.62 | -0.81 | -1.36 to -0.26 | -1.18 to -0.41 | -1.36 to -0.26 |
| D-synth | pl-en | 1 | 71.42 | 72.41 | -0.99 | -1.62 to -0.33 | -1.40 to -0.61 | -1.62 to -0.33 |
| D-synth | pt-en | 1 | 77.71 | 78.73 | -1.02 | -1.60 to -0.46 | -1.60 to -0.46 | -1.59 to -0.45 |
| D-synth | ro-en | 1 | 76.47 | 77.04 | -0.56 | -1.19 to +0.06 | -1.19 to +0.06 | -1.16 to +0.03 |
| D-synth | sv-en | 1 | 76.52 | 77.66 | -1.15 | -1.73 to -0.58 | -1.75 to -0.60 | -1.73 to -0.58 |

## Coverage and deviations (item 414 and item 419)

Scored on real conversational text: de, es, fr, it, nl. Not tested on real conversational text: the 18 other languages. D-synth has 995 lines, not the 1,000 of section 3; WMT26 is absent. D-synth is read in both directions (item 450); its references are the generator's translations, so for the language into English the English side is the line the generator was given.
