# The comparators on the sealed sets D-real and D-synth, and L2D2 minus each (PROTOCOL.md entries 107, 112, 114, 117, 118 and 177)

Leave-out list applied: yes. File `seals/d_real_d_synth.leave_out.json`, sha256 3b97ff91ad8070a2aaf8533e925d5a62937cae4fcd5bea1cc8ac18988436f523: 34 lines of D-synth, 782 rows. Row rule applied: yes. 326 rows with an empty, wrong-language or truncated reference (row flag unreliable_row or unreliable_both) outside the list were not requested, in either direction, and are in no score (item 417). D-real has no leave-out and no flagged row.

Systems: OVH translate (A2): 33,992 requests; EuroLLM-9B (E9): 56,686 requests; S2: 56,686 requests; Qwen3.8-27B (QW): 56,686 requests; Gemma-4-26B-A4B (GM): 56,686 requests. A comparator is requested only in the languages its documentation lists; a direction it does not cover is shown as not covered and is in no pooled figure of that system. Each system was read once on each set. S2 is read as L2D2: a failed row is refused (item 373).

Statistic: chrF++ (sacreBLEU, signature `nrefs:1|case:mixed|eff:yes|nc:6|nw:2|space:no|version:2.6.0`), one score per language and direction, the mean over the directions as the pooled score (entry 82), mt out. Interval: 95 percent, bootstrap with the cluster as the unit, 2,000 resamples, seed 20261123. D-real cluster: the contributor. D-synth cluster: the generation batch of 50 lines; the interval with the line as the cluster is printed beside it and the WIDER of the two is the one quoted, for each system and for L2D2 minus each system (entry 118 (a)). A cluster is drawn whole in every direction at once for a pooled mean. A failed, empty or truncated output of a comparator counts as wrong and no item is dropped (entry 108).

The paired difference L2D2 minus a system is on the directions both cover, pooled as the mean over them. No claim word is written: the read gives numbers and intervals.

## OVH translate (A2)

### Pooled (mean over the directions the system covers; mt out)

| Set | Pool | Directions | Mean chrF++ | 95 percent interval (quoted) | By cluster | By line | One corpus chrF++ over all items |
|---|---|---:|---:|---|---|---|---:|
| D-real | English into the language | 5 | 70.55 | 67.11 to 73.56 | 67.11 to 73.56 | - | 67.01 |
| D-real | the language into English | 5 | 72.89 | 69.61 to 75.81 | 69.61 to 75.81 | - | 68.76 |
| D-real | all directions | 10 | 71.72 | 68.44 to 74.59 | 68.44 to 74.59 | - | 67.85 |
| D-synth | English into the languages (mt out) | 11 | 71.01 | 70.48 to 71.52 | 70.50 to 71.54 | 70.48 to 71.52 | 71.21 |
| D-synth | the languages into English (mt out) | 11 | 75.00 | 74.24 to 75.72 | 74.30 to 75.76 | 74.24 to 75.72 | 75.01 |
| D-synth | all directions (mt out) | 22 | 73.00 | 72.45 to 73.62 | 72.45 to 73.62 | 72.44 to 73.55 | 73.07 |

### D-real per language (cluster = contributor)

| Language | English into the language | 95 percent interval (quoted) | The language into English | 95 percent interval (quoted) | Items | Note |
|---|---:|---|---:|---|---:|---|
| de | 68.99 | 60.66 to 74.67 | 70.93 | 63.99 to 75.53 | 2060 |  |
| es | 75.34 | 71.50 to 79.08 | 76.80 | 73.82 to 80.23 | 484 |  |
| fr | 63.02 | 51.48 to 75.04 | 64.03 | 51.73 to 75.85 | 3254 |  |
| it | 71.00 | 66.81 to 75.27 | 74.71 | 70.87 to 78.98 | 311 |  |
| nl | 74.40 | 71.48 to 79.49 | 77.96 | 74.84 to 81.80 | 457 |  |

### D-synth per language (cluster = generation batch of 50 lines; the wider of the interval by batch and by line is quoted)

| Language | English into the language | 95 percent interval (quoted) | The language into English | 95 percent interval (quoted) | Items | Note |
|---|---:|---|---:|---|---:|---|
| bg | not covered |  | not covered |  |  | not covered: no request, in no pooled figure |
| cs | 63.28 | 62.09 to 64.54 | 70.94 | 69.73 to 71.98 | 952 |  |
| da | 71.32 | 70.37 to 72.29 | 77.03 | 76.02 to 77.99 | 950 |  |
| de | 71.74 | 70.78 to 72.70 | 73.48 | 72.37 to 74.61 | 955 |  |
| el | not covered |  | not covered |  |  | not covered: no request, in no pooled figure |
| es | 79.69 | 78.78 to 80.53 | 79.18 | 78.29 to 80.05 | 944 |  |
| et | not covered |  | not covered |  |  | not covered: no request, in no pooled figure |
| fi | 65.43 | 64.46 to 66.38 | 70.38 | 69.30 to 71.49 | 944 |  |
| fr | 76.80 | 75.85 to 77.71 | 76.01 | 74.62 to 77.19 | 953 |  |
| ga | not covered |  | not covered |  |  | not covered: no request, in no pooled figure |
| hr | not covered |  | not covered |  |  | not covered: no request, in no pooled figure |
| hu | not covered |  | not covered |  |  | not covered: no request, in no pooled figure |
| it | 72.91 | 72.00 to 73.80 | 76.24 | 75.34 to 77.22 | 956 |  |
| lt | not covered |  | not covered |  |  | not covered: no request, in no pooled figure |
| lv | not covered |  | not covered |  |  | not covered: no request, in no pooled figure |
| nl | 68.97 | 68.12 to 69.83 | 74.68 | 73.66 to 75.63 | 947 |  |
| pl | 66.86 | 65.88 to 67.95 | 71.89 | 70.88 to 72.86 | 921 |  |
| pt | 70.86 | 69.83 to 71.92 | 78.43 | 77.52 to 79.31 | 954 |  |
| ro | not covered |  | not covered |  |  | not covered: no request, in no pooled figure |
| sk | not covered |  | not covered |  |  | not covered: no request, in no pooled figure |
| sl | not covered |  | not covered |  |  | not covered: no request, in no pooled figure |
| sv | 73.19 | 71.91 to 74.45 | 76.73 | 75.73 to 77.69 | 954 |  |

### mt on D-synth (information only, no claim)

mt is not covered by this system on D-synth: nothing to print.

### Checks

| Set | Outputs | Failed | Empty | Cut off (token cap) | Copy of the source | Off-target (labelled) | Off-target above the reference | Not judged |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| D-real | 13132 | 0 | 15 | 15 | 42 | 0.39% | 0.21% | 19.34% |
| D-synth | 20860 | 0 | 19 | 20 | 1 | 0.09% | 0.08% | 8.32% |

Failed, empty and truncated outputs count as wrong and no item is dropped; they were D-real: 15 of 13132, D-synth: 20 of 20860 (the run is failed above 1 percent of a set-run, entry 118 (b)).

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

## S2

### Pooled (mean over the directions the system covers; mt out)

| Set | Pool | Directions | Mean chrF++ | 95 percent interval (quoted) | By cluster | By line | One corpus chrF++ over all items |
|---|---|---:|---:|---|---|---|---:|
| D-real | English into the language | 5 | 70.44 | 67.10 to 73.37 | 67.10 to 73.37 | - | 66.87 |
| D-real | the language into English | 5 | 73.46 | 70.40 to 76.44 | 70.40 to 76.44 | - | 69.45 |
| D-real | all directions | 10 | 71.95 | 68.84 to 74.84 | 68.84 to 74.84 | - | 68.10 |
| D-synth | English into the languages (mt out) | 22 | 68.42 | 67.96 to 68.92 | 67.96 to 68.92 | 67.95 to 68.89 | 68.58 |
| D-synth | the languages into English (mt out) | 22 | 73.07 | 72.23 to 73.92 | 72.23 to 73.92 | 72.29 to 73.86 | 73.07 |
| D-synth | all directions (mt out) | 44 | 70.74 | 70.16 to 71.36 | 70.16 to 71.36 | 70.18 to 71.31 | 70.79 |

### D-real per language (cluster = contributor)

| Language | English into the language | 95 percent interval (quoted) | The language into English | 95 percent interval (quoted) | Items | Note |
|---|---:|---|---:|---|---:|---|
| de | 68.84 | 60.37 to 74.49 | 71.79 | 65.48 to 75.61 | 2060 |  |
| es | 75.35 | 71.85 to 78.69 | 77.46 | 74.69 to 80.83 | 484 |  |
| fr | 62.87 | 51.40 to 74.78 | 64.72 | 53.32 to 75.89 | 3254 |  |
| it | 71.12 | 67.55 to 74.78 | 76.60 | 72.30 to 82.42 | 311 |  |
| nl | 74.00 | 71.25 to 78.54 | 76.71 | 73.77 to 81.39 | 457 |  |

### D-synth per language (cluster = generation batch of 50 lines; the wider of the interval by batch and by line is quoted)

| Language | English into the language | 95 percent interval (quoted) | The language into English | 95 percent interval (quoted) | Items | Note |
|---|---:|---|---:|---|---:|---|
| bg | 71.71 | 70.74 to 72.72 | 73.63 | 72.56 to 74.66 | 952 |  |
| cs | 63.56 | 62.43 to 64.70 | 70.92 | 69.88 to 71.89 | 952 |  |
| da | 72.61 | 71.64 to 73.57 | 75.83 | 74.81 to 76.83 | 950 |  |
| de | 71.16 | 70.19 to 72.12 | 73.00 | 71.88 to 74.31 | 955 |  |
| el | 74.39 | 73.50 to 75.26 | 75.93 | 74.75 to 77.08 | 954 |  |
| es | 78.66 | 77.77 to 79.52 | 79.16 | 78.23 to 80.02 | 944 |  |
| et | 64.70 | 63.79 to 65.63 | 69.31 | 68.28 to 70.42 | 945 |  |
| fi | 65.27 | 64.19 to 66.33 | 69.89 | 68.81 to 71.04 | 944 |  |
| fr | 76.92 | 75.96 to 77.82 | 75.74 | 74.79 to 76.69 | 953 |  |
| ga | 56.01 | 54.81 to 57.16 | 70.14 | 69.02 to 71.23 | 932 |  |
| hr | 65.59 | 64.64 to 66.54 | 74.01 | 73.00 to 75.02 | 947 |  |
| hu | 59.98 | 58.96 to 60.97 | 67.93 | 66.41 to 69.46 | 938 |  |
| it | 71.48 | 70.50 to 72.38 | 75.53 | 74.52 to 76.54 | 956 |  |
| lt | 64.01 | 63.02 to 65.02 | 68.42 | 67.45 to 69.40 | 953 |  |
| lv | 66.72 | 65.75 to 67.70 | 70.89 | 69.94 to 71.93 | 945 |  |
| nl | 68.38 | 67.35 to 69.41 | 74.25 | 73.23 to 75.21 | 947 |  |
| pl | 65.41 | 64.14 to 66.77 | 71.07 | 70.07 to 72.06 | 921 |  |
| pt | 73.35 | 72.39 to 74.29 | 77.66 | 76.51 to 78.89 | 954 |  |
| ro | 73.89 | 73.00 to 74.79 | 76.37 | 75.32 to 77.33 | 948 |  |
| sk | 63.91 | 62.62 to 65.02 | 70.83 | 69.89 to 71.80 | 954 |  |
| sl | 65.16 | 64.19 to 66.15 | 70.62 | 69.62 to 71.64 | 934 |  |
| sv | 72.41 | 71.28 to 73.60 | 76.29 | 75.32 to 77.29 | 954 |  |

### mt on D-synth (information only, no claim)

| Direction | Rows | chrF++ | 95 percent interval (quoted) |
|---|---:|---:|---|
| en-mt | 945 | 34.00 | 33.10 to 34.83 |
| mt-en | 945 | 36.99 | 35.66 to 38.22 |

mt is in no pooled figure. information only, no claim.

### Checks

| Set | Outputs | Failed | Empty | Cut off (token cap) | Copy of the source | Off-target (labelled) | Off-target above the reference | Not judged |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| D-real | 13132 | 0 (a failed row is refused) | 0 | 0 | 47 | 0.46% | 0.26% | 20.09% |
| D-synth | 43554 | 0 (a failed row is refused) | 0 | 31 | 4 | 0.17% | 0.16% | 8.58% |

## Qwen3.8-27B (QW)

### Pooled (mean over the directions the system covers; mt out)

| Set | Pool | Directions | Mean chrF++ | 95 percent interval (quoted) | By cluster | By line | One corpus chrF++ over all items |
|---|---|---:|---:|---|---|---|---:|
| D-real | English into the language | 5 | 72.16 | 69.19 to 74.92 | 69.19 to 74.92 | - | 69.12 |
| D-real | the language into English | 5 | 75.08 | 72.09 to 77.67 | 72.09 to 77.67 | - | 71.21 |
| D-real | all directions | 10 | 73.62 | 70.70 to 76.19 | 70.70 to 76.19 | - | 70.12 |
| D-synth | English into the languages (mt out) | 22 | 68.78 | 68.34 to 69.22 | 68.36 to 69.21 | 68.34 to 69.22 | 68.95 |
| D-synth | the languages into English (mt out) | 22 | 75.71 | 74.91 to 76.49 | 74.91 to 76.49 | 74.98 to 76.46 | 75.72 |
| D-synth | all directions (mt out) | 44 | 72.25 | 71.68 to 72.83 | 71.68 to 72.83 | 71.72 to 72.79 | 72.28 |

### D-real per language (cluster = contributor)

| Language | English into the language | 95 percent interval (quoted) | The language into English | 95 percent interval (quoted) | Items | Note |
|---|---:|---|---:|---|---:|---|
| de | 71.18 | 63.49 to 75.92 | 73.17 | 66.49 to 77.45 | 2060 |  |
| es | 76.42 | 71.91 to 80.54 | 78.72 | 76.08 to 82.46 | 484 |  |
| fr | 65.46 | 55.60 to 75.67 | 66.86 | 55.38 to 77.28 | 3254 |  |
| it | 73.50 | 69.85 to 76.97 | 77.45 | 74.43 to 80.20 | 311 |  |
| nl | 74.26 | 70.43 to 80.10 | 79.18 | 75.86 to 82.78 | 457 |  |

### D-synth per language (cluster = generation batch of 50 lines; the wider of the interval by batch and by line is quoted)

| Language | English into the language | 95 percent interval (quoted) | The language into English | 95 percent interval (quoted) | Items | Note |
|---|---:|---|---:|---|---:|---|
| bg | 71.28 | 70.42 to 72.20 | 76.21 | 75.22 to 77.18 | 952 |  |
| cs | 63.64 | 62.39 to 64.76 | 73.59 | 72.53 to 74.51 | 952 |  |
| da | 72.38 | 71.50 to 73.27 | 78.34 | 77.27 to 79.34 | 950 |  |
| de | 74.50 | 73.60 to 75.41 | 76.16 | 75.24 to 77.12 | 955 |  |
| el | 71.43 | 70.42 to 72.41 | 78.11 | 77.20 to 79.10 | 954 |  |
| es | 81.21 | 80.40 to 82.03 | 80.77 | 79.77 to 81.67 | 944 |  |
| et | 61.50 | 60.59 to 62.42 | 71.89 | 70.91 to 72.91 | 945 |  |
| fi | 64.47 | 63.51 to 65.40 | 73.20 | 72.18 to 74.32 | 944 |  |
| fr | 76.80 | 75.91 to 77.70 | 77.85 | 76.95 to 78.73 | 953 |  |
| ga | 50.77 | 49.82 to 51.67 | 72.36 | 71.11 to 73.61 | 932 |  |
| hr | 66.59 | 65.67 to 67.54 | 76.56 | 75.62 to 77.47 | 947 |  |
| hu | 61.73 | 60.85 to 62.70 | 70.65 | 69.28 to 72.03 | 938 |  |
| it | 75.89 | 74.92 to 76.78 | 78.69 | 77.45 to 79.86 | 956 |  |
| lt | 64.74 | 63.81 to 65.67 | 72.58 | 71.45 to 73.62 | 953 |  |
| lv | 65.67 | 64.69 to 66.60 | 74.11 | 73.19 to 75.09 | 945 |  |
| nl | 70.55 | 69.69 to 71.38 | 76.92 | 75.89 to 77.90 | 947 |  |
| pl | 69.63 | 68.61 to 70.70 | 74.45 | 73.38 to 75.46 | 921 |  |
| pt | 77.63 | 76.70 to 78.52 | 79.64 | 78.71 to 80.59 | 954 |  |
| ro | 73.56 | 72.66 to 74.47 | 78.06 | 77.03 to 78.97 | 948 |  |
| sk | 62.92 | 61.88 to 63.94 | 74.10 | 73.09 to 75.04 | 954 |  |
| sl | 63.65 | 62.79 to 64.59 | 73.41 | 72.42 to 74.37 | 934 |  |
| sv | 72.65 | 71.54 to 73.72 | 77.99 | 77.05 to 78.91 | 954 |  |

### mt on D-synth (information only, no claim)

| Direction | Rows | chrF++ | 95 percent interval (quoted) |
|---|---:|---:|---|
| en-mt | 945 | 51.73 | 50.76 to 52.71 |
| mt-en | 945 | 74.34 | 73.28 to 75.37 |

mt is in no pooled figure. information only, no claim.

### Checks

| Set | Outputs | Failed | Empty | Cut off (token cap) | Copy of the source | Off-target (labelled) | Off-target above the reference | Not judged |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| D-real | 13132 | 0 | 0 | 0 | 8 | 0.32% | 0.15% | 18.79% |
| D-synth | 43554 | 0 | 0 | 5 | 2 | 0.12% | 0.10% | 8.88% |

Failed, empty and truncated outputs count as wrong and no item is dropped; they were D-real: 0 of 13132, D-synth: 5 of 43554 (the run is failed above 1 percent of a set-run, entry 118 (b)).

Note (item 413): release 2026-08-05, after the evaluation cutoff; exposure to May to July 2026 text cannot be excluded.

## Gemma-4-26B-A4B (GM)

### Pooled (mean over the directions the system covers; mt out)

| Set | Pool | Directions | Mean chrF++ | 95 percent interval (quoted) | By cluster | By line | One corpus chrF++ over all items |
|---|---|---:|---:|---|---|---|---:|
| D-real | English into the language | 5 | 75.06 | 71.79 to 77.84 | 71.79 to 77.84 | - | 72.02 |
| D-real | the language into English | 5 | 76.07 | 72.86 to 78.71 | 72.86 to 78.71 | - | 72.46 |
| D-real | all directions | 10 | 75.57 | 72.51 to 78.14 | 72.51 to 78.14 | - | 72.24 |
| D-synth | English into the languages (mt out) | 22 | 70.63 | 70.12 to 71.15 | 70.12 to 71.15 | 70.20 to 71.09 | 70.84 |
| D-synth | the languages into English (mt out) | 22 | 75.81 | 75.11 to 76.52 | 75.10 to 76.50 | 75.11 to 76.52 | 75.82 |
| D-synth | all directions (mt out) | 44 | 73.22 | 72.70 to 73.79 | 72.70 to 73.79 | 72.70 to 73.75 | 73.28 |

### D-real per language (cluster = contributor)

| Language | English into the language | 95 percent interval (quoted) | The language into English | 95 percent interval (quoted) | Items | Note |
|---|---:|---|---:|---|---:|---|
| de | 73.56 | 65.19 to 78.96 | 74.45 | 67.32 to 79.01 | 2060 |  |
| es | 78.74 | 74.47 to 83.05 | 79.42 | 76.83 to 82.73 | 484 |  |
| fr | 68.76 | 58.73 to 79.25 | 68.30 | 55.96 to 78.63 | 3254 |  |
| it | 76.56 | 72.38 to 80.45 | 79.00 | 74.42 to 82.11 | 311 |  |
| nl | 77.67 | 73.38 to 81.81 | 79.19 | 75.50 to 82.72 | 457 |  |

### D-synth per language (cluster = generation batch of 50 lines; the wider of the interval by batch and by line is quoted)

| Language | English into the language | 95 percent interval (quoted) | The language into English | 95 percent interval (quoted) | Items | Note |
|---|---:|---|---:|---|---:|---|
| bg | 74.30 | 73.37 to 75.22 | 76.91 | 75.95 to 77.92 | 952 |  |
| cs | 65.33 | 64.19 to 66.38 | 73.71 | 72.78 to 74.68 | 952 |  |
| da | 77.43 | 76.55 to 78.29 | 79.13 | 78.21 to 80.03 | 950 |  |
| de | 78.04 | 76.86 to 79.21 | 77.03 | 76.09 to 77.95 | 955 |  |
| el | 74.49 | 73.49 to 75.36 | 78.40 | 77.40 to 79.40 | 954 |  |
| es | 83.62 | 82.81 to 84.38 | 81.47 | 80.60 to 82.33 | 944 |  |
| et | 57.04 | 55.83 to 58.11 | 71.91 | 70.88 to 72.90 | 945 |  |
| fi | 70.00 | 69.05 to 71.05 | 73.45 | 72.42 to 74.53 | 944 |  |
| fr | 81.98 | 81.16 to 82.81 | 78.73 | 77.86 to 79.58 | 953 |  |
| ga | 48.24 | 47.22 to 49.29 | 68.04 | 66.91 to 69.14 | 932 |  |
| hr | 69.91 | 68.75 to 70.97 | 76.41 | 75.45 to 77.33 | 947 |  |
| hu | 60.91 | 59.82 to 61.99 | 70.60 | 69.27 to 71.87 | 938 |  |
| it | 78.40 | 77.48 to 79.27 | 79.02 | 77.97 to 80.03 | 956 |  |
| lt | 62.21 | 61.27 to 63.17 | 71.64 | 70.52 to 72.66 | 953 |  |
| lv | 61.93 | 60.88 to 62.95 | 73.29 | 72.32 to 74.32 | 945 |  |
| nl | 74.73 | 73.84 to 75.63 | 78.07 | 77.07 to 79.00 | 947 |  |
| pl | 72.23 | 71.22 to 73.24 | 75.03 | 74.15 to 75.93 | 921 |  |
| pt | 80.62 | 79.72 to 81.48 | 80.52 | 79.53 to 81.57 | 954 |  |
| ro | 77.41 | 76.56 to 78.29 | 78.16 | 77.19 to 79.05 | 948 |  |
| sk | 64.18 | 63.10 to 65.23 | 73.60 | 72.70 to 74.58 | 954 |  |
| sl | 62.42 | 61.03 to 63.76 | 73.82 | 72.70 to 74.94 | 934 |  |
| sv | 78.53 | 77.49 to 79.54 | 78.88 | 78.00 to 79.77 | 954 |  |

### mt on D-synth (information only, no claim)

| Direction | Rows | chrF++ | 95 percent interval (quoted) |
|---|---:|---:|---|
| en-mt | 945 | 46.86 | 45.77 to 47.85 |
| mt-en | 945 | 71.56 | 70.43 to 72.65 |

mt is in no pooled figure. information only, no claim.

### Checks

| Set | Outputs | Failed | Empty | Cut off (token cap) | Copy of the source | Off-target (labelled) | Off-target above the reference | Not judged |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| D-real | 13132 | 0 | 0 | 0 | 7 | 0.29% | 0.14% | 18.53% |
| D-synth | 43554 | 0 | 0 | 34 | 1 | 0.17% | 0.15% | 8.80% |

Failed, empty and truncated outputs count as wrong and no item is dropped; they were D-real: 0 of 13132, D-synth: 34 of 43554 (the run is failed above 1 percent of a set-run, entry 118 (b)).

## L2D2 minus each system

### L2D2 minus OVH translate (A2) (identical requests, the directions both cover, one draw shared)

| Set | Direction or pool | Directions | L2D2 chrF++ | System chrF++ | Difference | 95 percent interval (quoted) | By cluster | By line |
|---|---|---:|---:|---:|---:|---|---|---|
| D-real | English into the language (mean over directions) | 5 | 71.25 | 70.55 | +0.70 | +0.13 to +1.27 | +0.13 to +1.27 | - |
| D-real | all directions (mean over directions) | 10 | 72.33 | 71.72 | +0.61 | +0.22 to +1.09 | +0.22 to +1.09 | - |
| D-real | the language into English (mean over directions) | 5 | 73.41 | 72.89 | +0.53 | +0.03 to +1.15 | +0.03 to +1.15 | - |
| D-real | de-en | 1 | 72.39 | 70.93 | +1.45 | +0.09 to +2.98 | +0.09 to +2.98 | - |
| D-real | en-de | 1 | 69.53 | 68.99 | +0.54 | -0.65 to +2.17 | -0.65 to +2.17 | - |
| D-real | en-es | 1 | 75.81 | 75.34 | +0.47 | -0.97 to +1.44 | -0.97 to +1.44 | - |
| D-real | en-fr | 1 | 64.27 | 63.02 | +1.25 | +0.44 to +2.78 | +0.44 to +2.78 | - |
| D-real | en-it | 1 | 72.06 | 71.00 | +1.06 | +0.16 to +1.78 | +0.16 to +1.78 | - |
| D-real | en-nl | 1 | 74.56 | 74.40 | +0.15 | -1.51 to +1.53 | -1.51 to +1.53 | - |
| D-real | es-en | 1 | 77.48 | 76.80 | +0.68 | +0.01 to +1.32 | +0.01 to +1.32 | - |
| D-real | fr-en | 1 | 64.38 | 64.03 | +0.35 | -0.43 to +1.79 | -0.43 to +1.79 | - |
| D-real | it-en | 1 | 75.53 | 74.71 | +0.83 | +0.10 to +1.79 | +0.10 to +1.79 | - |
| D-real | nl-en | 1 | 77.28 | 77.96 | -0.68 | -2.10 to +1.42 | -2.10 to +1.42 | - |
| D-synth | English into the languages (mt out) (mean over directions) | 11 | 71.78 | 71.01 | +0.77 | +0.52 to +1.01 | +0.61 to +0.93 | +0.52 to +1.01 |
| D-synth | all directions (mt out) (mean over directions) | 22 | 73.31 | 73.00 | +0.31 | +0.12 to +0.50 | +0.14 to +0.49 | +0.12 to +0.50 |
| D-synth | the languages into English (mt out) (mean over directions) | 11 | 74.85 | 75.00 | -0.15 | -0.41 to +0.12 | -0.41 to +0.12 | -0.40 to +0.09 |
| D-synth | cs-en | 1 | 71.41 | 70.94 | +0.47 | -0.22 to +1.28 | -0.22 to +1.28 | -0.17 to +1.12 |
| D-synth | da-en | 1 | 76.61 | 77.03 | -0.42 | -0.92 to +0.05 | -0.83 to +0.08 | -0.92 to +0.05 |
| D-synth | de-en | 1 | 73.28 | 73.48 | -0.20 | -0.77 to +0.40 | -0.58 to +0.22 | -0.77 to +0.40 |
| D-synth | en-cs | 1 | 64.69 | 63.28 | +1.41 | +0.59 to +2.24 | +0.86 to +1.95 | +0.59 to +2.24 |
| D-synth | en-da | 1 | 73.85 | 71.32 | +2.54 | +1.81 to +3.26 | +1.90 to +3.15 | +1.81 to +3.26 |
| D-synth | en-de | 1 | 71.50 | 71.74 | -0.25 | -1.09 to +0.59 | -1.09 to +0.59 | -1.05 to +0.58 |
| D-synth | en-es | 1 | 78.62 | 79.69 | -1.06 | -1.76 to -0.38 | -1.76 to -0.38 | -1.76 to -0.39 |
| D-synth | en-fi | 1 | 66.65 | 65.43 | +1.22 | +0.38 to +2.04 | +0.42 to +1.97 | +0.38 to +2.04 |
| D-synth | en-fr | 1 | 77.28 | 76.80 | +0.48 | -0.21 to +1.16 | -0.20 to +1.16 | -0.21 to +1.16 |
| D-synth | en-it | 1 | 72.74 | 72.91 | -0.17 | -0.84 to +0.50 | -0.67 to +0.37 | -0.84 to +0.50 |
| D-synth | en-nl | 1 | 69.51 | 68.97 | +0.54 | -0.15 to +1.22 | -0.04 to +1.21 | -0.15 to +1.22 |
| D-synth | en-pl | 1 | 66.51 | 66.86 | -0.35 | -1.18 to +0.44 | -1.04 to +0.37 | -1.18 to +0.44 |
| D-synth | en-pt | 1 | 74.30 | 70.86 | +3.44 | +2.61 to +4.28 | +2.72 to +4.13 | +2.61 to +4.28 |
| D-synth | en-sv | 1 | 73.87 | 73.19 | +0.68 | -0.03 to +1.43 | +0.05 to +1.29 | -0.03 to +1.43 |
| D-synth | es-en | 1 | 79.54 | 79.18 | +0.36 | -0.16 to +0.84 | -0.10 to +0.87 | -0.16 to +0.84 |
| D-synth | fi-en | 1 | 69.83 | 70.38 | -0.55 | -1.16 to +0.03 | -1.16 to +0.03 | -1.11 to +0.03 |
| D-synth | fr-en | 1 | 76.07 | 76.01 | +0.06 | -0.90 to +1.26 | -0.90 to +1.26 | -0.77 to +1.16 |
| D-synth | it-en | 1 | 76.14 | 76.24 | -0.10 | -0.58 to +0.38 | -0.57 to +0.37 | -0.58 to +0.38 |
| D-synth | nl-en | 1 | 74.81 | 74.68 | +0.13 | -0.35 to +0.64 | -0.30 to +0.57 | -0.35 to +0.64 |
| D-synth | pl-en | 1 | 71.42 | 71.89 | -0.47 | -1.10 to +0.24 | -1.05 to +0.08 | -1.10 to +0.24 |
| D-synth | pt-en | 1 | 77.71 | 78.43 | -0.71 | -1.27 to -0.15 | -1.27 to -0.15 | -1.19 to -0.23 |
| D-synth | sv-en | 1 | 76.52 | 76.73 | -0.21 | -0.71 to +0.33 | -0.64 to +0.18 | -0.71 to +0.33 |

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

### L2D2 minus S2 (identical requests, the directions both cover, one draw shared)

| Set | Direction or pool | Directions | L2D2 chrF++ | System chrF++ | Difference | 95 percent interval (quoted) | By cluster | By line |
|---|---|---:|---:|---:|---:|---|---|---|
| D-real | English into the language (mean over directions) | 5 | 71.25 | 70.44 | +0.81 | +0.31 to +1.26 | +0.31 to +1.26 | - |
| D-real | all directions (mean over directions) | 10 | 72.33 | 71.95 | +0.38 | -0.06 to +0.69 | -0.06 to +0.69 | - |
| D-real | the language into English (mean over directions) | 5 | 73.41 | 73.46 | -0.05 | -0.48 to +0.25 | -0.48 to +0.25 | - |
| D-real | de-en | 1 | 72.39 | 71.79 | +0.60 | +0.06 to +1.12 | +0.06 to +1.12 | - |
| D-real | en-de | 1 | 69.53 | 68.84 | +0.69 | -0.30 to +2.05 | -0.30 to +2.05 | - |
| D-real | en-es | 1 | 75.81 | 75.35 | +0.45 | -0.53 to +1.39 | -0.53 to +1.39 | - |
| D-real | en-fr | 1 | 64.27 | 62.87 | +1.40 | +0.72 to +2.00 | +0.72 to +2.00 | - |
| D-real | en-it | 1 | 72.06 | 71.12 | +0.93 | -0.08 to +1.86 | -0.08 to +1.86 | - |
| D-real | en-nl | 1 | 74.56 | 74.00 | +0.56 | -0.76 to +1.62 | -0.76 to +1.62 | - |
| D-real | es-en | 1 | 77.48 | 77.46 | +0.02 | -0.54 to +0.51 | -0.54 to +0.51 | - |
| D-real | fr-en | 1 | 64.38 | 64.72 | -0.34 | -0.52 to -0.01 | -0.52 to -0.01 | - |
| D-real | it-en | 1 | 75.53 | 76.60 | -1.07 | -2.41 to -0.25 | -2.41 to -0.25 | - |
| D-real | nl-en | 1 | 77.28 | 76.71 | +0.57 | -0.72 to +1.46 | -0.72 to +1.46 | - |
| D-synth | English into the languages (mt out) (mean over directions) | 22 | 69.48 | 68.42 | +1.06 | +0.89 to +1.24 | +0.90 to +1.21 | +0.89 to +1.24 |
| D-synth | all directions (mt out) (mean over directions) | 44 | 71.40 | 70.74 | +0.66 | +0.54 to +0.79 | +0.55 to +0.77 | +0.54 to +0.79 |
| D-synth | the languages into English (mt out) (mean over directions) | 22 | 73.32 | 73.07 | +0.26 | +0.08 to +0.45 | +0.08 to +0.45 | +0.10 to +0.42 |
| D-synth | bg-en | 1 | 73.79 | 73.63 | +0.17 | -0.42 to +0.71 | -0.42 to +0.71 | -0.27 to +0.60 |
| D-synth | cs-en | 1 | 71.41 | 70.92 | +0.49 | -0.05 to +1.05 | -0.05 to +1.05 | -0.03 to +1.01 |
| D-synth | da-en | 1 | 76.61 | 75.83 | +0.78 | +0.32 to +1.25 | +0.34 to +1.20 | +0.32 to +1.25 |
| D-synth | de-en | 1 | 73.28 | 73.00 | +0.28 | -0.35 to +0.89 | -0.35 to +0.89 | -0.18 to +0.73 |
| D-synth | el-en | 1 | 76.06 | 75.93 | +0.14 | -0.29 to +0.57 | -0.17 to +0.44 | -0.29 to +0.57 |
| D-synth | en-bg | 1 | 71.78 | 71.71 | +0.08 | -0.57 to +0.73 | -0.35 to +0.46 | -0.57 to +0.73 |
| D-synth | en-cs | 1 | 64.69 | 63.56 | +1.13 | +0.39 to +1.92 | +0.39 to +1.92 | +0.42 to +1.83 |
| D-synth | en-da | 1 | 73.85 | 72.61 | +1.24 | +0.60 to +1.82 | +0.60 to +1.82 | +0.65 to +1.85 |
| D-synth | en-de | 1 | 71.50 | 71.16 | +0.34 | -0.45 to +1.11 | -0.45 to +1.11 | -0.37 to +1.06 |
| D-synth | en-el | 1 | 73.96 | 74.39 | -0.43 | -1.08 to +0.22 | -1.04 to +0.21 | -1.08 to +0.22 |
| D-synth | en-es | 1 | 78.62 | 78.66 | -0.03 | -0.61 to +0.56 | -0.56 to +0.48 | -0.61 to +0.56 |
| D-synth | en-et | 1 | 64.70 | 64.70 | +0.00 | -0.75 to +0.75 | -0.75 to +0.75 | -0.68 to +0.67 |
| D-synth | en-fi | 1 | 66.65 | 65.27 | +1.39 | +0.56 to +2.19 | +0.56 to +2.19 | +0.61 to +2.19 |
| D-synth | en-fr | 1 | 77.28 | 76.92 | +0.36 | -0.19 to +0.94 | -0.11 to +0.81 | -0.19 to +0.94 |
| D-synth | en-ga | 1 | 60.24 | 56.01 | +4.23 | +3.46 to +5.01 | +3.53 to +4.90 | +3.46 to +5.01 |
| D-synth | en-hr | 1 | 67.53 | 65.59 | +1.94 | +1.21 to +2.67 | +1.21 to +2.67 | +1.23 to +2.66 |
| D-synth | en-hu | 1 | 61.31 | 59.98 | +1.33 | +0.54 to +2.08 | +0.73 to +1.89 | +0.54 to +2.08 |
| D-synth | en-it | 1 | 72.74 | 71.48 | +1.25 | +0.64 to +1.86 | +0.69 to +1.81 | +0.64 to +1.86 |
| D-synth | en-lt | 1 | 65.98 | 64.01 | +1.98 | +1.12 to +2.86 | +1.13 to +2.84 | +1.12 to +2.86 |
| D-synth | en-lv | 1 | 67.81 | 66.72 | +1.10 | +0.32 to +1.86 | +0.32 to +1.86 | +0.41 to +1.75 |
| D-synth | en-nl | 1 | 69.51 | 68.38 | +1.14 | +0.37 to +2.09 | +0.37 to +2.09 | +0.34 to +1.98 |
| D-synth | en-pl | 1 | 66.51 | 65.41 | +1.09 | +0.35 to +1.87 | +0.35 to +1.87 | +0.36 to +1.84 |
| D-synth | en-pt | 1 | 74.30 | 73.35 | +0.95 | +0.22 to +1.65 | +0.22 to +1.65 | +0.30 to +1.64 |
| D-synth | en-ro | 1 | 75.22 | 73.89 | +1.33 | +0.58 to +2.12 | +0.58 to +2.12 | +0.61 to +2.00 |
| D-synth | en-sk | 1 | 65.12 | 63.91 | +1.21 | +0.47 to +2.02 | +0.49 to +1.96 | +0.47 to +2.02 |
| D-synth | en-sl | 1 | 65.44 | 65.16 | +0.28 | -0.43 to +0.97 | -0.37 to +1.02 | -0.43 to +0.97 |
| D-synth | en-sv | 1 | 73.87 | 72.41 | +1.46 | +0.84 to +2.12 | +0.91 to +2.00 | +0.84 to +2.12 |
| D-synth | es-en | 1 | 79.54 | 79.16 | +0.37 | -0.07 to +0.82 | -0.07 to +0.82 | -0.07 to +0.81 |
| D-synth | et-en | 1 | 69.47 | 69.31 | +0.15 | -0.32 to +0.61 | -0.24 to +0.55 | -0.32 to +0.61 |
| D-synth | fi-en | 1 | 69.83 | 69.89 | -0.06 | -0.64 to +0.48 | -0.64 to +0.48 | -0.57 to +0.43 |
| D-synth | fr-en | 1 | 76.07 | 75.74 | +0.32 | -0.08 to +0.77 | -0.08 to +0.77 | -0.08 to +0.74 |
| D-synth | ga-en | 1 | 69.59 | 70.14 | -0.55 | -1.05 to -0.05 | -0.92 to -0.14 | -1.05 to -0.05 |
| D-synth | hr-en | 1 | 74.14 | 74.01 | +0.13 | -0.33 to +0.60 | -0.33 to +0.60 | -0.31 to +0.57 |
| D-synth | hu-en | 1 | 68.18 | 67.93 | +0.24 | -0.29 to +0.75 | -0.25 to +0.74 | -0.29 to +0.75 |
| D-synth | it-en | 1 | 76.14 | 75.53 | +0.61 | +0.17 to +1.06 | +0.28 to +0.92 | +0.17 to +1.06 |
| D-synth | lt-en | 1 | 68.97 | 68.42 | +0.54 | +0.01 to +1.12 | +0.02 to +1.01 | +0.01 to +1.12 |
| D-synth | lv-en | 1 | 71.32 | 70.89 | +0.43 | -0.07 to +0.97 | -0.07 to +0.97 | -0.05 to +0.93 |
| D-synth | nl-en | 1 | 74.81 | 74.25 | +0.56 | +0.10 to +1.04 | +0.19 to +0.91 | +0.10 to +1.04 |
| D-synth | pl-en | 1 | 71.42 | 71.07 | +0.35 | -0.14 to +0.83 | +0.00 to +0.67 | -0.14 to +0.83 |
| D-synth | pt-en | 1 | 77.71 | 77.66 | +0.05 | -0.53 to +0.66 | -0.53 to +0.66 | -0.35 to +0.46 |
| D-synth | ro-en | 1 | 76.47 | 76.37 | +0.11 | -0.32 to +0.55 | -0.32 to +0.55 | -0.27 to +0.52 |
| D-synth | sk-en | 1 | 70.82 | 70.83 | -0.01 | -0.47 to +0.46 | -0.46 to +0.44 | -0.47 to +0.46 |
| D-synth | sl-en | 1 | 71.01 | 70.62 | +0.39 | -0.06 to +0.84 | -0.02 to +0.79 | -0.06 to +0.84 |
| D-synth | sv-en | 1 | 76.52 | 76.29 | +0.22 | -0.21 to +0.67 | -0.20 to +0.64 | -0.21 to +0.67 |

mt on D-synth (information only, no claim): en-mt +21.35 (+20.42 to +22.31); mt-en +21.72 (+20.65 to +22.95).

### L2D2 minus Qwen3.8-27B (QW) (identical requests, the directions both cover, one draw shared)

| Set | Direction or pool | Directions | L2D2 chrF++ | System chrF++ | Difference | 95 percent interval (quoted) | By cluster | By line |
|---|---|---:|---:|---:|---:|---|---|---|
| D-real | English into the language (mean over directions) | 5 | 71.25 | 72.16 | -0.92 | -1.82 to -0.13 | -1.82 to -0.13 | - |
| D-real | all directions (mean over directions) | 10 | 72.33 | 73.62 | -1.29 | -1.96 to -0.64 | -1.96 to -0.64 | - |
| D-real | the language into English (mean over directions) | 5 | 73.41 | 75.08 | -1.66 | -2.47 to -0.79 | -2.47 to -0.79 | - |
| D-real | de-en | 1 | 72.39 | 73.17 | -0.78 | -1.89 to +0.50 | -1.89 to +0.50 | - |
| D-real | en-de | 1 | 69.53 | 71.18 | -1.64 | -3.11 to -0.88 | -3.11 to -0.88 | - |
| D-real | en-es | 1 | 75.81 | 76.42 | -0.61 | -2.71 to +1.69 | -2.71 to +1.69 | - |
| D-real | en-fr | 1 | 64.27 | 65.46 | -1.19 | -2.63 to +0.27 | -2.63 to +0.27 | - |
| D-real | en-it | 1 | 72.06 | 73.50 | -1.44 | -2.69 to -0.30 | -2.69 to -0.30 | - |
| D-real | en-nl | 1 | 74.56 | 74.26 | +0.30 | -2.50 to +2.95 | -2.50 to +2.95 | - |
| D-real | es-en | 1 | 77.48 | 78.72 | -1.24 | -2.98 to -0.09 | -2.98 to -0.09 | - |
| D-real | fr-en | 1 | 64.38 | 66.86 | -2.48 | -3.91 to +0.13 | -3.91 to +0.13 | - |
| D-real | it-en | 1 | 75.53 | 77.45 | -1.92 | -4.33 to +0.74 | -4.33 to +0.74 | - |
| D-real | nl-en | 1 | 77.28 | 79.18 | -1.90 | -3.35 to -0.11 | -3.35 to -0.11 | - |
| D-synth | English into the languages (mt out) (mean over directions) | 22 | 69.48 | 68.78 | +0.70 | +0.46 to +0.96 | +0.46 to +0.96 | +0.47 to +0.94 |
| D-synth | all directions (mt out) (mean over directions) | 44 | 71.40 | 72.25 | -0.84 | -1.09 to -0.59 | -1.06 to -0.61 | -1.09 to -0.59 |
| D-synth | the languages into English (mt out) (mean over directions) | 22 | 73.32 | 75.71 | -2.39 | -2.78 to -1.99 | -2.72 to -2.04 | -2.78 to -1.99 |
| D-synth | bg-en | 1 | 73.79 | 76.21 | -2.41 | -3.00 to -1.77 | -3.00 to -1.77 | -3.02 to -1.79 |
| D-synth | cs-en | 1 | 71.41 | 73.59 | -2.19 | -2.92 to -1.48 | -2.92 to -1.48 | -2.88 to -1.51 |
| D-synth | da-en | 1 | 76.61 | 78.34 | -1.73 | -2.39 to -1.08 | -2.39 to -1.08 | -2.39 to -1.08 |
| D-synth | de-en | 1 | 73.28 | 76.16 | -2.88 | -3.56 to -2.15 | -3.53 to -2.24 | -3.56 to -2.15 |
| D-synth | el-en | 1 | 76.06 | 78.11 | -2.05 | -2.73 to -1.38 | -2.60 to -1.54 | -2.73 to -1.38 |
| D-synth | en-bg | 1 | 71.78 | 71.28 | +0.50 | -0.38 to +1.36 | -0.38 to +1.36 | -0.35 to +1.32 |
| D-synth | en-cs | 1 | 64.69 | 63.64 | +1.05 | +0.10 to +2.00 | +0.28 to +1.89 | +0.10 to +2.00 |
| D-synth | en-da | 1 | 73.85 | 72.38 | +1.47 | +0.67 to +2.32 | +0.67 to +2.32 | +0.65 to +2.26 |
| D-synth | en-de | 1 | 71.50 | 74.50 | -3.00 | -3.86 to -2.07 | -3.76 to -2.23 | -3.86 to -2.07 |
| D-synth | en-el | 1 | 73.96 | 71.43 | +2.53 | +1.60 to +3.45 | +1.67 to +3.45 | +1.60 to +3.45 |
| D-synth | en-es | 1 | 78.62 | 81.21 | -2.59 | -3.39 to -1.82 | -3.14 to -2.01 | -3.39 to -1.82 |
| D-synth | en-et | 1 | 64.70 | 61.50 | +3.20 | +2.14 to +4.35 | +2.14 to +4.35 | +2.34 to +4.10 |
| D-synth | en-fi | 1 | 66.65 | 64.47 | +2.18 | +1.16 to +3.14 | +1.30 to +3.09 | +1.16 to +3.14 |
| D-synth | en-fr | 1 | 77.28 | 76.80 | +0.48 | -0.48 to +1.39 | -0.48 to +1.39 | -0.41 to +1.33 |
| D-synth | en-ga | 1 | 60.24 | 50.77 | +9.47 | +8.66 to +10.33 | +8.67 to +10.28 | +8.66 to +10.33 |
| D-synth | en-hr | 1 | 67.53 | 66.59 | +0.94 | -0.15 to +2.00 | -0.15 to +2.00 | -0.01 to +1.90 |
| D-synth | en-hu | 1 | 61.31 | 61.73 | -0.43 | -1.36 to +0.49 | -0.98 to +0.18 | -1.36 to +0.49 |
| D-synth | en-it | 1 | 72.74 | 75.89 | -3.16 | -4.24 to -2.10 | -4.24 to -2.10 | -4.04 to -2.30 |
| D-synth | en-lt | 1 | 65.98 | 64.74 | +1.25 | +0.16 to +2.39 | +0.16 to +2.39 | +0.30 to +2.20 |
| D-synth | en-lv | 1 | 67.81 | 65.67 | +2.14 | +1.14 to +3.28 | +1.14 to +3.28 | +1.26 to +3.00 |
| D-synth | en-nl | 1 | 69.51 | 70.55 | -1.04 | -2.00 to -0.20 | -2.00 to -0.20 | -1.86 to -0.18 |
| D-synth | en-pl | 1 | 66.51 | 69.63 | -3.12 | -4.18 to -2.06 | -4.14 to -2.11 | -4.18 to -2.06 |
| D-synth | en-pt | 1 | 74.30 | 77.63 | -3.33 | -4.18 to -2.39 | -3.98 to -2.77 | -4.18 to -2.39 |
| D-synth | en-ro | 1 | 75.22 | 73.56 | +1.65 | +0.72 to +2.54 | +0.91 to +2.41 | +0.72 to +2.54 |
| D-synth | en-sk | 1 | 65.12 | 62.92 | +2.20 | +1.07 to +3.32 | +1.07 to +3.32 | +1.18 to +3.27 |
| D-synth | en-sl | 1 | 65.44 | 63.65 | +1.78 | +0.85 to +2.70 | +1.01 to +2.55 | +0.85 to +2.70 |
| D-synth | en-sv | 1 | 73.87 | 72.65 | +1.22 | +0.36 to +2.07 | +0.39 to +2.02 | +0.36 to +2.07 |
| D-synth | es-en | 1 | 79.54 | 80.77 | -1.23 | -1.89 to -0.59 | -1.67 to -0.75 | -1.89 to -0.59 |
| D-synth | et-en | 1 | 69.47 | 71.89 | -2.42 | -3.14 to -1.71 | -3.05 to -1.88 | -3.14 to -1.71 |
| D-synth | fi-en | 1 | 69.83 | 73.20 | -3.37 | -4.08 to -2.60 | -4.08 to -2.60 | -4.07 to -2.61 |
| D-synth | fr-en | 1 | 76.07 | 77.85 | -1.79 | -2.64 to -0.99 | -2.64 to -0.99 | -2.37 to -1.17 |
| D-synth | ga-en | 1 | 69.59 | 72.36 | -2.77 | -3.50 to -2.01 | -3.45 to -2.10 | -3.50 to -2.01 |
| D-synth | hr-en | 1 | 74.14 | 76.56 | -2.42 | -3.16 to -1.73 | -3.16 to -1.73 | -3.07 to -1.72 |
| D-synth | hu-en | 1 | 68.18 | 70.65 | -2.48 | -3.30 to -1.57 | -3.30 to -1.57 | -3.21 to -1.74 |
| D-synth | it-en | 1 | 76.14 | 78.69 | -2.56 | -3.35 to -1.77 | -3.35 to -1.77 | -3.21 to -1.87 |
| D-synth | lt-en | 1 | 68.97 | 72.58 | -3.62 | -4.30 to -2.91 | -4.29 to -2.94 | -4.30 to -2.91 |
| D-synth | lv-en | 1 | 71.32 | 74.11 | -2.79 | -3.47 to -2.09 | -3.47 to -2.09 | -3.48 to -2.10 |
| D-synth | nl-en | 1 | 74.81 | 76.92 | -2.11 | -2.71 to -1.51 | -2.62 to -1.61 | -2.71 to -1.51 |
| D-synth | pl-en | 1 | 71.42 | 74.45 | -3.03 | -3.75 to -2.30 | -3.74 to -2.34 | -3.75 to -2.30 |
| D-synth | pt-en | 1 | 77.71 | 79.64 | -1.93 | -2.57 to -1.26 | -2.59 to -1.29 | -2.57 to -1.26 |
| D-synth | ro-en | 1 | 76.47 | 78.06 | -1.58 | -2.17 to -0.97 | -2.08 to -1.06 | -2.17 to -0.97 |
| D-synth | sk-en | 1 | 70.82 | 74.10 | -3.28 | -3.99 to -2.55 | -3.82 to -2.75 | -3.99 to -2.55 |
| D-synth | sl-en | 1 | 71.01 | 73.41 | -2.40 | -3.09 to -1.73 | -3.04 to -1.76 | -3.09 to -1.73 |
| D-synth | sv-en | 1 | 76.52 | 77.99 | -1.47 | -2.16 to -0.78 | -2.16 to -0.78 | -2.16 to -0.83 |

mt on D-synth (information only, no claim): en-mt +3.62 (+2.63 to +4.49); mt-en -15.63 (-16.50 to -14.72).

Note (item 413): release 2026-08-05, after the evaluation cutoff; exposure to May to July 2026 text cannot be excluded.

### L2D2 minus Gemma-4-26B-A4B (GM) (identical requests, the directions both cover, one draw shared)

| Set | Direction or pool | Directions | L2D2 chrF++ | System chrF++ | Difference | 95 percent interval (quoted) | By cluster | By line |
|---|---|---:|---:|---:|---:|---|---|---|
| D-real | English into the language (mean over directions) | 5 | 71.25 | 75.06 | -3.81 | -4.58 to -3.04 | -4.58 to -3.04 | - |
| D-real | all directions (mean over directions) | 10 | 72.33 | 75.57 | -3.24 | -3.99 to -2.39 | -3.99 to -2.39 | - |
| D-real | the language into English (mean over directions) | 5 | 73.41 | 76.07 | -2.66 | -3.66 to -1.47 | -3.66 to -1.47 | - |
| D-real | de-en | 1 | 72.39 | 74.45 | -2.06 | -3.38 to -0.57 | -3.38 to -0.57 | - |
| D-real | en-de | 1 | 69.53 | 73.56 | -4.02 | -4.87 to -3.19 | -4.87 to -3.19 | - |
| D-real | en-es | 1 | 75.81 | 78.74 | -2.94 | -4.59 to -1.47 | -4.59 to -1.47 | - |
| D-real | en-fr | 1 | 64.27 | 68.76 | -4.49 | -5.91 to -3.27 | -5.91 to -3.27 | - |
| D-real | en-it | 1 | 72.06 | 76.56 | -4.50 | -6.17 to -2.89 | -6.17 to -2.89 | - |
| D-real | en-nl | 1 | 74.56 | 77.67 | -3.11 | -5.17 to -0.20 | -5.17 to -0.20 | - |
| D-real | es-en | 1 | 77.48 | 79.42 | -1.94 | -3.55 to -0.76 | -3.55 to -0.76 | - |
| D-real | fr-en | 1 | 64.38 | 68.30 | -3.92 | -6.29 to -0.68 | -6.29 to -0.68 | - |
| D-real | it-en | 1 | 75.53 | 79.00 | -3.47 | -6.83 to +0.20 | -6.83 to +0.20 | - |
| D-real | nl-en | 1 | 77.28 | 79.19 | -1.91 | -3.27 to +0.07 | -3.27 to +0.07 | - |
| D-synth | English into the languages (mt out) (mean over directions) | 22 | 69.48 | 70.63 | -1.15 | -1.39 to -0.91 | -1.33 to -0.95 | -1.39 to -0.91 |
| D-synth | all directions (mt out) (mean over directions) | 44 | 71.40 | 73.22 | -1.82 | -2.01 to -1.64 | -1.95 to -1.69 | -2.01 to -1.64 |
| D-synth | the languages into English (mt out) (mean over directions) | 22 | 73.32 | 75.81 | -2.49 | -2.79 to -2.19 | -2.72 to -2.25 | -2.79 to -2.19 |
| D-synth | bg-en | 1 | 73.79 | 76.91 | -3.12 | -3.76 to -2.43 | -3.76 to -2.43 | -3.68 to -2.54 |
| D-synth | cs-en | 1 | 71.41 | 73.71 | -2.31 | -2.93 to -1.69 | -2.86 to -1.74 | -2.93 to -1.69 |
| D-synth | da-en | 1 | 76.61 | 79.13 | -2.52 | -3.10 to -1.97 | -2.92 to -2.10 | -3.10 to -1.97 |
| D-synth | de-en | 1 | 73.28 | 77.03 | -3.75 | -4.43 to -3.11 | -4.43 to -3.11 | -4.37 to -3.08 |
| D-synth | el-en | 1 | 76.06 | 78.40 | -2.34 | -2.91 to -1.78 | -2.84 to -1.81 | -2.91 to -1.78 |
| D-synth | en-bg | 1 | 71.78 | 74.30 | -2.51 | -3.35 to -1.66 | -3.13 to -1.79 | -3.35 to -1.66 |
| D-synth | en-cs | 1 | 64.69 | 65.33 | -0.64 | -1.61 to +0.35 | -1.36 to +0.00 | -1.61 to +0.35 |
| D-synth | en-da | 1 | 73.85 | 77.43 | -3.58 | -4.55 to -2.59 | -4.55 to -2.59 | -4.36 to -2.76 |
| D-synth | en-de | 1 | 71.50 | 78.04 | -6.55 | -7.52 to -5.59 | -7.52 to -5.59 | -7.47 to -5.54 |
| D-synth | en-el | 1 | 73.96 | 74.49 | -0.53 | -1.62 to +0.60 | -1.62 to +0.60 | -1.41 to +0.36 |
| D-synth | en-es | 1 | 78.62 | 83.62 | -5.00 | -5.79 to -4.20 | -5.63 to -4.34 | -5.79 to -4.20 |
| D-synth | en-et | 1 | 64.70 | 57.04 | +7.66 | +6.66 to +8.76 | +6.66 to +8.76 | +6.63 to +8.68 |
| D-synth | en-fi | 1 | 66.65 | 70.00 | -3.35 | -4.34 to -2.34 | -4.08 to -2.62 | -4.34 to -2.34 |
| D-synth | en-fr | 1 | 77.28 | 81.98 | -4.70 | -5.62 to -3.79 | -5.62 to -3.79 | -5.59 to -3.81 |
| D-synth | en-ga | 1 | 60.24 | 48.24 | +12.00 | +10.96 to +12.98 | +10.96 to +12.98 | +11.03 to +13.02 |
| D-synth | en-hr | 1 | 67.53 | 69.91 | -2.38 | -3.39 to -1.40 | -3.27 to -1.40 | -3.39 to -1.40 |
| D-synth | en-hu | 1 | 61.31 | 60.91 | +0.39 | -0.64 to +1.47 | -0.64 to +1.47 | -0.59 to +1.34 |
| D-synth | en-it | 1 | 72.74 | 78.40 | -5.66 | -6.53 to -4.81 | -6.53 to -4.81 | -6.53 to -4.83 |
| D-synth | en-lt | 1 | 65.98 | 62.21 | +3.77 | +2.83 to +4.72 | +2.89 to +4.67 | +2.83 to +4.72 |
| D-synth | en-lv | 1 | 67.81 | 61.93 | +5.88 | +4.77 to +7.00 | +4.77 to +7.00 | +4.96 to +6.79 |
| D-synth | en-nl | 1 | 69.51 | 74.73 | -5.22 | -6.07 to -4.39 | -6.07 to -4.39 | -6.02 to -4.40 |
| D-synth | en-pl | 1 | 66.51 | 72.23 | -5.73 | -6.78 to -4.62 | -6.78 to -4.62 | -6.73 to -4.69 |
| D-synth | en-pt | 1 | 74.30 | 80.62 | -6.32 | -7.14 to -5.47 | -7.11 to -5.50 | -7.14 to -5.47 |
| D-synth | en-ro | 1 | 75.22 | 77.41 | -2.20 | -3.07 to -1.33 | -2.73 to -1.60 | -3.07 to -1.33 |
| D-synth | en-sk | 1 | 65.12 | 64.18 | +0.93 | -0.05 to +1.86 | +0.02 to +1.75 | -0.05 to +1.86 |
| D-synth | en-sl | 1 | 65.44 | 62.42 | +3.02 | +1.69 to +4.43 | +1.69 to +4.43 | +1.79 to +4.37 |
| D-synth | en-sv | 1 | 73.87 | 78.53 | -4.65 | -5.59 to -3.83 | -5.25 to -4.05 | -5.59 to -3.83 |
| D-synth | es-en | 1 | 79.54 | 81.47 | -1.93 | -2.49 to -1.39 | -2.39 to -1.49 | -2.49 to -1.39 |
| D-synth | et-en | 1 | 69.47 | 71.91 | -2.45 | -3.13 to -1.78 | -3.00 to -1.88 | -3.13 to -1.78 |
| D-synth | fi-en | 1 | 69.83 | 73.45 | -3.62 | -4.30 to -2.90 | -4.30 to -2.90 | -4.27 to -2.93 |
| D-synth | fr-en | 1 | 76.07 | 78.73 | -2.67 | -3.23 to -2.06 | -3.23 to -2.06 | -3.22 to -2.11 |
| D-synth | ga-en | 1 | 69.59 | 68.04 | +1.55 | +0.80 to +2.32 | +0.99 to +2.20 | +0.80 to +2.32 |
| D-synth | hr-en | 1 | 74.14 | 76.41 | -2.27 | -2.85 to -1.68 | -2.73 to -1.80 | -2.85 to -1.68 |
| D-synth | hu-en | 1 | 68.18 | 70.60 | -2.43 | -3.08 to -1.78 | -2.95 to -1.87 | -3.08 to -1.78 |
| D-synth | it-en | 1 | 76.14 | 79.02 | -2.88 | -3.58 to -2.24 | -3.58 to -2.24 | -3.49 to -2.26 |
| D-synth | lt-en | 1 | 68.97 | 71.64 | -2.67 | -3.35 to -2.04 | -3.28 to -2.07 | -3.35 to -2.04 |
| D-synth | lv-en | 1 | 71.32 | 73.29 | -1.97 | -2.61 to -1.23 | -2.61 to -1.23 | -2.57 to -1.31 |
| D-synth | nl-en | 1 | 74.81 | 78.07 | -3.27 | -3.82 to -2.69 | -3.59 to -2.91 | -3.82 to -2.69 |
| D-synth | pl-en | 1 | 71.42 | 75.03 | -3.61 | -4.23 to -2.99 | -4.22 to -3.03 | -4.23 to -2.99 |
| D-synth | pt-en | 1 | 77.71 | 80.52 | -2.81 | -3.40 to -2.23 | -3.37 to -2.26 | -3.40 to -2.23 |
| D-synth | ro-en | 1 | 76.47 | 78.16 | -1.69 | -2.35 to -1.04 | -2.35 to -1.04 | -2.27 to -1.12 |
| D-synth | sk-en | 1 | 70.82 | 73.60 | -2.78 | -3.42 to -2.19 | -3.18 to -2.34 | -3.42 to -2.19 |
| D-synth | sl-en | 1 | 71.01 | 73.82 | -2.80 | -3.46 to -2.15 | -3.46 to -2.15 | -3.43 to -2.17 |
| D-synth | sv-en | 1 | 76.52 | 78.88 | -2.36 | -2.93 to -1.78 | -2.83 to -1.92 | -2.93 to -1.78 |

mt on D-synth (information only, no claim): en-mt +8.49 (+7.48 to +9.54); mt-en -12.86 (-13.77 to -11.93).

## Coverage and deviations (item 414 and item 419)

Scored on real conversational text: de, es, fr, it, nl. Not tested on real conversational text: the 18 other languages. D-synth has 995 lines, not the 1,000 of section 3; WMT26 is absent. D-synth is read in both directions (item 450); its references are the generator's translations, so for the language into English the English side is the line the generator was given.
