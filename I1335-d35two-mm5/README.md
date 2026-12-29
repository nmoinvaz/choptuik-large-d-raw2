# I1335-d35two-mm5: a second look at waves on solution 1 near D = 3.5: logs, forecasts and state samples

Machine: macmini-m5-pro (Apple M5 Pro), at most 4 processes of one thread each, 2026-12-29.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335
Code: branch wip/i1335-d35two, `solver/newmath/wave_second.py`, `wave_lobes.py`, `light_rays.py` and the
`plot_wave_*.py` scripts;
note `notes/RING_WAVES_SECOND.md`.

## Commands, from the root of the code repository

`S=hp/data/lowD_states`, `BG` is `bg/` of this folder.

    wave_second.py derive
    wave_second.py check   --out=solver/newmath/wave_second_checks.csv      (logs/check3.log; the momentum rows are in `constraint`)
    wave_second.py rates   --out=solver/newmath/wave_second_rates.csv
    wave_second.py balance --out=solver/newmath/wave_second_balance.csv
    light_rays.py sample S/STATE.npz --out=BG --Nq=400 --refine=20
    light_rays.py rings BG/STATE_nq400.npz --out=CSV
    wave_second.py states  --bg=BG --out=solver/newmath/wave_second_states.csv
    wave_second.py compare --out=solver/newmath/wave_second_compare.csv     (against main's ring_waves_cause_*.csv: exit 0)
    wave_second.py constraint
    wave_second.py rates   --field=vector --out=solver/newmath/wave_second_vector.csv
    wave_lobes.py  check | zeros | above

## Contents

| path | what it is |
|---|---|
| `bg/*.npz` | samples of the stored states, made by `light_rays.py sample` |
| `bg/rings_*`, `bg/turns_*`, `bg/sample*` | tables and logs of the light-ray runs |
| `logs/forecast.md` | what was expected, written before the runs, and the score |
| `logs/*.log` | one log for each command; `*_mutate_*` are the controls, which exit 1 |
| `logs/wave_second_rates_200steps.csv`, `logs/rates_200steps.log` | the first run, 200 steps: l = 16 misses its bars |
