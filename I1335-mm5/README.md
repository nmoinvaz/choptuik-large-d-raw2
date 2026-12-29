# I1335-mm5: time-domain waves of the test field on solution 1, D 3.2 to 6, l 2 to 64

Machine: macmini-m5-pro (arm64, venv with numpy, scipy, python-flint 0.9.0, multidouble), 4 processes, one thread each.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335

Code and note: `solver/newmath/ring_waves.py` and `notes/RING_WAVES.md` of choptuik-large-d. The script's docstring
gives the commands of every table.

| folder or file | holds |
|---|---|
| `in/` | the sampled backgrounds (`light_rays.py sample`, Nq and refine as its docstring says) and the written forecast |
| `scan/` | `ring_waves.py scan` outputs and logs; `scan_C.*` is the part of the third scan stopped to split it by D |
| `t/` | tests, second method, inner-edge runs, `score` and its control |
| `forecast.md` | forecasts and their scores, in the order written |
| `logs/`, `csv/`, `csv_old/`, `nosponge/`, `*.log` | the earlier runs of the same task, some on an earlier form of the code |

Commands, from the code repository's root, with BG the folder `in/bg`:

    python solver/newmath/ring_waves.py flat --diss=0.5
    python solver/newmath/ring_waves.py stored BG
    python solver/newmath/ring_waves.py scan BG --csv=OUT.csv --Ds=3.2 --ls=2,3,4,6,8,12,16,24,32,48,64
    python solver/newmath/ring_waves.py score solver/newmath/ring_waves_rates.csv solver/newmath/light_rays_rings.csv BG

`review/`: the checks of the review (29 December 2026): `own_field.py`, the field of the solution itself through the matrix method; `o2_*` and `own_*`, the same through the time domain (`ring_waves.py own`); `s2_*`, D 3.5 on two more grids; `s38_*`, `s40_*`, the matrix method failing at D 3.8 and 4.
