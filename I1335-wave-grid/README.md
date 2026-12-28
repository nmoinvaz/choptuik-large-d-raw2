# I1335-wave-grid: logs, forecasts and small tables of the tensor and vector grid solver (mode_wave_grid2.py)

Machine: a Fly sprite (x86-64 Linux, 8 cores; numpy and scipy, float64, no python-flint).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335 (task of 2026-12-28; branch `wip/i1335-wavelow`).

Contents. Written by `solver/inner_conv/mode_wave_grid2.py` from the states in `~/inlowrot` (D 4: `d4hm_D4.0000_M96`; D 5, 6, 8: `lift1231_D*_M96`; D 10: `up_D10.0000`):
- `logs/`: one log per run. `controls.log`: flat, opcheck, bgcheck and the mutations, each with its exit code. `zero_all.log`, `zero_low.log`: the l = 0 and l = 1 zeros at the sizes named in the logs.
  `points*.log`: the map (beta = 0) and the nodal derivatives (`--spectral=1`). `rates_*`: the pair-stability runs (`modes`). `cl12_*`, `cl16_*`: the cluster runs (`cluster`, M = 12 and M = 16). `scan_*`: convergence of single rates.
- `rowsA_D*.csv`, `rowsB_D*.csv`: rows of `modes` (sets A: Nx 20, M 12; B: Nx 22, M 14). `cl12_D*.csv`, `cl16_D*.csv`: rows of `cluster`. `eig_all.csv`: every physical eigenvalue of every grid of the cluster runs
  (type, D, l, M, grid number, Nx, beta, Re, Im, off-grid residual).
- `clB12_D*.csv`, `eig_all_B.csv` (family B: Nx 22 to 28, beta 0.05 to 0.15, M 12) and `clC24_D*.csv`, `clC32_D*.csv`, `eig_all_C.csv` (family C: Nx 28 to 36, beta 0.05, 0.1, M 24 and 32; D 5, 4).
- `jobs.txt`, `jobs2.txt`, `jobs3.txt`, `jobs5.txt`, `run_jobs.sh`, `zero_all.sh`, `zero_low.sh`, `points*.sh`, `follow_D5.sh`, `follow_D4.sh`, `d4_explore.sh`, `series_check.sh`: the commands that made them (`jobs4.txt` was stopped).
- `forecast.md`: the forecasts written before each kind of run, with their scores at the end.
No state is stored: every state used is an input in `~/inlowrot`.
- `logs/maxre_eig_all*.md`: the largest Re of any physical eigenvalue of any grid, by family (`maxre.py`); `logs/zero_table.md`: the l = 0 / l = 1 zeros of `zero_all.log` and `zero_low.log` (`zerotab.py`); `logs/controls_final.log`: the tests and controls of the final code with their exit codes.
- `maxre.py`, `zerotab.py`, `mktables.py`: the small scripts that summarize the logs (not part of the repository).
Note: points.log holds two tracebacks (--spectral without =1, an argument error); points2.log is the rerun.
