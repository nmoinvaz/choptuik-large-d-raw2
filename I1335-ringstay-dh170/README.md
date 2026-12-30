# I1335-ringstay-dh170: states above the end of the light rings (D 3.4685, 3.483, 3.49), the blind forecast and its rays

Machine: dh170-fedora (x86-64 Linux). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335

- `r1/`: the walks that made the three new states of solution 1 (`walk1.sh`, `walk2.sh`; `w_3.4685/`, `w_up/` hold the `.rts` states and `walk.csv`), the sampling (`samp2.sh`, `samp_up/D*_nq160.npz`) and the logs.
  The second walk's target landed at D 3.483, not 3.4825 (step 0.008).
- `forecast.md`: the blind forecast, written and pushed before any ray was run on these states; `forecast_sol1.csv`, `forecast_sol2.csv` and their logs are the output of
  `python3 solver/newmath/ring_stay.py forecast --sol=1|2 --out=...` (code at branch wip/i1335-ringstay of the code repository).
