# Sealed read: L2D2 against the two comparators (entries 108 and 177, items 423 and 651)

The comparators were read first (entry 108) and L2D2 after (entry 177, item 651). The leave-out list of item 183 is applied to every system before anything is counted (sha256 2b695188b2a90c7da29f9ee7c4fb97a9d5de5bae5480895a3b9b5f8cfa9d7649).
Unit of the bootstrap: act; 2000 resamples, seed 20261123, the same draw for both systems of a pair. Differences are L2D2 minus the comparator, on the directions both cover; the mean is over those directions.
A failed, empty or truncated output of a comparator counts as wrong; no item is dropped.

## Set C: 2087 items kept of 2101 (14 left out)

| system | directions | chrF++ (mean over its directions) | requests | empty | cut | copied | failed |
|---|---|---|---|---|---|---|---|
| L2D2 | 23 | 73.18 | 41179 | 0 | 176 | 238 | 0 |
| EU17 | 23 | 55.58 | 41179 | 152 | 4776 | 769 | 22 |

| comparator | directions | L2D2 | comparator | L2D2 minus comparator | 95% interval |
|---|---|---|---|---|---|
| EU17 | 23 | 73.18 | 55.58 | 17.60 | [16.88, 18.30] |

| system | pairs gated | gate pass | human reference gate pass |
|---|---|---|---|
| L2D2 | 41179 | 0.8943 | 1.0000 |
| EU17 | 41179 | 0.3859 | 1.0000 |
