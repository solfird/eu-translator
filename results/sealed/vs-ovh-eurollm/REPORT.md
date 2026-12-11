# Sealed read: L2D2 against the two comparators (entries 108 and 177, items 423 and 651)

The comparators were read first (entry 108) and L2D2 after (entry 177, item 651). The leave-out list of item 183 is applied to every system before anything is counted (sha256 2b695188b2a90c7da29f9ee7c4fb97a9d5de5bae5480895a3b9b5f8cfa9d7649).
Unit of the bootstrap: act; 2000 resamples, seed 20261123, the same draw for both systems of a pair. Differences are L2D2 minus the comparator, on the directions both cover; the mean is over those directions.
A failed, empty or truncated output of a comparator counts as wrong; no item is dropped.

## Set B: 4538 items kept of 4557 (19 left out)

| system | directions | chrF++ (mean over its directions) | requests | empty | cut | copied | failed |
|---|---|---|---|---|---|---|---|
| L2D2 | 23 | 72.52 | 104374 | 0 | 133 | 718 | 0 |
| A2 | 11 | 74.04 | 49918 | 2 | 93 | 530 | 0 |
| E9 | 23 | 72.71 | 104374 | 0 | 64 | 914 | 0 |

| comparator | directions | L2D2 | comparator | L2D2 minus comparator | 95% interval |
|---|---|---|---|---|---|
| A2 | 11 | 74.16 | 74.04 | 0.11 | [-0.05, 0.26] |
| E9 | 23 | 72.52 | 72.71 | -0.19 | [-0.46, 0.03] |

## Set C: 2087 items kept of 2101 (14 left out)

| system | directions | chrF++ (mean over its directions) | requests | empty | cut | copied | failed |
|---|---|---|---|---|---|---|---|
| L2D2 | 23 | 73.18 | 41179 | 0 | 176 | 238 | 0 |
| A2 | 11 | 75.05 | 19464 | 0 | 105 | 172 | 0 |
| E9 | 23 | 73.81 | 41179 | 0 | 108 | 783 | 0 |

| comparator | directions | L2D2 | comparator | L2D2 minus comparator | 95% interval |
|---|---|---|---|---|---|
| A2 | 11 | 74.85 | 75.05 | -0.20 | [-0.56, 0.12] |
| E9 | 23 | 73.18 | 73.81 | -0.63 | [-0.92, -0.31] |

| system | pairs gated | gate pass | human reference gate pass |
|---|---|---|---|
| L2D2 | 41179 | 0.8943 | 1.0000 |
| A2 | 19464 | 0.9290 | 1.0000 |
| E9 | 41179 | 0.7926 | 1.0000 |

## Set E: 429 items kept of 431 (2 left out)

| system | directions | chrF++ (mean over its directions) | requests | empty | cut | copied | failed |
|---|---|---|---|---|---|---|---|
| L2D2 | 1 | 73.90 | 429 | 0 | 0 | 3 | 0 |
| A2 | 1 | 75.56 | 429 | 0 | 0 | 11 | 0 |
| E9 | 1 | 74.89 | 429 | 0 | 0 | 0 | 0 |

| comparator | directions | L2D2 | comparator | L2D2 minus comparator | 95% interval |
|---|---|---|---|---|---|
| A2 | 1 | 73.90 | 75.56 | -1.66 | [-2.86, -0.61] |
| E9 | 1 | 73.90 | 74.89 | -0.99 | [-2.08, 0.17] |
