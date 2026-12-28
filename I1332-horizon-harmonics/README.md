# I1332-horizon-harmonics: runs to the Cauchy horizon from starts with 65 to 113 harmonics

Machine: mm5, macm3
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1332

- `csv/sN_DD_hH_M.csv`: the result of solution N at D from a start with H harmonics on M points, as made by `solver/cauchy/outer_patch.py --csv`.
- `log/`: the solve of the start and the run. `s5_D79.0366_*` have no result: the stop at a last step of 1e-40 lies below the rounding of their numbers (up to 1e50).
- `tool/`: the job list, `work.py` (one job), `pad.py` (more harmonics), `cmp.py` (compare), `tab3.py` (the table from the files), `sens2.py` with its logs (an error planted in one harmonic) and `bits.sh`.
