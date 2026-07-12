# Parameter Mapping

## Mapping Table
| Parameter ID | Config Path | Implemented Value | Source Paper ID | Evidence (quote/figure/table) | Decision Type | Notes |
|---|---|---:|---|---|---|---|
| P01 | task conditions | 4 amplitudes x 4 widths | FITTS1954 | Experiment I used 16 A/W combinations | exact structure | Screen degrees |
| P02 | task taps_per_condition | 8 scored | FITTS1954 | Repeated reciprocal movements | inferred | Practical digital duration |
| P03 | ID | log2(A/W+1) | MB1992 | Shannon formulation | exact | Always nonnegative |
| P04 | response_deadline | 3 s | FITTS1954 | Maximum-rate instruction | inferred | Prevents stalls |

