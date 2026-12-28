# I1332-outerfast-mm5: time of the region beyond the light cone with outer_fast on multidouble 10.9.0

Machine: Mac mini (M5 Pro, 18 cores, 48 GB)
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1332

One case, run four times in the order old, new, old, new: solution 10 at D = 78.3027, 152 points, 768 bits, tol 1e-145.
Old is outer_fast with its own LU and matrix product. New takes both from multidouble 10.9.0.

| run | seconds |
|---|---|
| real_OLD_1 | 596 |
| real_NEW_1 | 495 (-16.9 %) |
| real_OLD_2 | 614 |
| real_NEW_2 | 438 (-28.7 %) |

- `real_*.csv` hold the results and the seconds. `real_*.log` are the printed output, the same in all four runs apart
  from the times.
- `tests.log` is `cargo test`, `check.log` is `outer_patch.py check --fast`, and `check_half.log` is its control `half`,
  which must fail.
