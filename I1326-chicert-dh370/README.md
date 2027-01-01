# I1326-chicert-dh370: certified 1/chi profile of solution 2 at D = 4, and L with it

Machine dh370-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

- `r1/`: `cone_defect.py verify --ichi --profiles` on `data/exist2_orbit.json` in six jobs (`run.sh`; logs `a1 a2 b c cd e`,
  `ichi_*.npz` the 1/chi profile of each job, `prof_*.npz` the 23 profiles, `*.csv` the window tables), `ichicert.log` and
  `ichi_cert.npy` (the joined 560 x 40 certified profile), `csvdiff.log` (window tables against `data/exist2_defect.csv`).
- `r2/`: `l_cert.py run` with the certified profile, all 280 groups (`l280_*.jsonl`, `_table.csv`, logs; `rho_*` the scan over
  the ball radius at 10 steps), `controls.sh` and `controls.txt` (checks and planted errors with exit codes, `c_*` files),
  `diag/` (the failing groups at rho 3.162e-6), `summary.txt`, `start.txt`.
- `p1/`: the one-window pilot. `forecast.md`: written before the runs, with an addendum.

Code: branch wip/i1326-chicert of the code repository.
