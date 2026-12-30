# I1335-ringstay-dh170: states above the end of the light rings (D 3.4685, 3.483, 3.49), the blind forecast and its rays

Machine: dh170-fedora (x86-64 Linux). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335

- `r1/`: the walks that made the three new states of solution 1 (`walk1.sh`, `walk2.sh`; `w_3.4685/`, `w_up/` hold the `.rts` states and `walk.csv`), the sampling (`samp2.sh`, `samp_up/D*_nq160.npz`) and the logs.
  The second walk's target landed at D 3.483, not 3.4825 (step 0.008).
- `forecast.md`: the blind forecast, written and pushed before any ray was run on these states; `forecast_sol1.csv`, `forecast_sol2.csv` and their logs are the output of
  `python3 solver/newmath/ring_stay.py forecast --sol=1|2 --out=...` (code at branch wip/i1335-ringstay of the code repository).
- `r2/`: rays above the end on the new states, RK4 1600 and 3200 steps per half echo, 160 nodes (`rays.sh N S`; `rays_sol{1,2}_N{1600,3200}.csv/.log`). Made after `forecast.md` was pushed.
- `r3/`: `frame`, `split`, `exponent`, `planted` (no mutation, `--mutate=start|cubic|deg`) and the wave ends with the rule's D_end (`waves*.log`, `waves.csv`, `waves_ends.csv`; the logs
  `waves_3.462656.log` and `waves_3.46266.log` use the other two D_end of section 5 of notes/RING_STAY.md). `exponent.log` is the finished run (an earlier empty log of a duplicate start was dropped).
  `tables.log` is `ring_stay_tables.sh` writing the tracked CSVs.
- `r4/`: the states of the forecast sampled at 240 nodes in place of 160 (`samp240.sh`; `s1_240/`, `s2_240/` `.npz`) and the forecast on them (`fc240.sh`, `forecast240_sol{1,2}.csv/.log`).
- `r5/`: the rays on those states (`rays240.sh`, `rays_sol{1,2}_nq240.csv/.log`) and their scores (`score240_sol{1,2}.log`).

Commands (from the code repository, branch wip/i1335-ringstay; `python` is a venv with python-flint; one thread each):
`ring_stay.py forecast --sol=1|2 --N=1600 --out=...` (before the rays), `ring_end.py rays <states> --x0=... --y0=... --K=8 --rk4=N --own=<last state> --out=...`,
`ring_stay.py score forecast.csv rays.csv`, `ring_stay.py frame|split|exponent|planted`, and `solver/newmath/ring_stay_tables.sh <ring run folder> <this folder>`.
The states below the end (`.rts`, `.npz` of `I1335-ringend-dh170`'s run) are not in the raw folders; their sampling is `light_rays_higher.py sample --Nq=160|240`.
