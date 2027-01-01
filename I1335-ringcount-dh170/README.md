# I1335-ringcount-dh170: light rings of solutions 4 and 5 by D, census logs, window nets and the flow tables behind them

Machine dh170-fedora. Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1335. Code and notes are in the main
repository on branch `wip/i1335-ringcount` (`solver/newmath/ring_count.py`, `notes/RING_COUNT.md`).

| folder | holds |
|---|---|
| `STATES4RC/`, `BG4RC/` | solution 4 RT states at D 3.15 to 3.8 (`.rts`) and the background samples `ring_count.py rt` and `swings` read (`.npz`) |
| `met10/` | flow tables of solution 5 (w0 = -10, 400 Chebyshev coefficients) at D 3.5, 3.533, 3.567, 3.6, 3.63, 3.66, 3.69, 3.7 |
| `csv/` | censuses (`ring_count_s4*.csv`, `ring_count_s5.csv`), the continuation runs of solution 5 (`rc5_*.csv`), fold inputs, `swings4.csv`, window net output |
| `logs/` | the logs of those runs; `win_m2_*.log` are the window nets at D 3.5, 3.533, 3.567, 3.6 |
| `scratch/` | the first nets (`s5net*`), follow runs and their json/logs, as run |
| `interp/` | the rejected D-interpolation tries (`m2_o1..3`, leave-one-out `loo_3.66.csv`); the interpolated tables themselves (289 MB) are not kept |
| `forecast.md`, `tables.md` | the forecast written before the runs, and the per-D ring tables of the note |

Commands (from the repository root of the branch; `PY` is a venv with numpy, scipy and python-flint):

```
PY solver/newmath/ring_count.py selftest
PY solver/newmath/ring_count.py ends --rings=solver/newmath/ring_count_rings.csv --out=solver/newmath/ring_count_ends.csv
PY solver/newmath/ring_count.py table --rings=solver/newmath/ring_count_rings.csv --solution=4 --Ds=3.3
PY solver/newmath/ring_count.py net met10/s5_3.5_G1.npz --solution=5 --D=3.5 --n=150 --xlo=0.0033 --xhi=0.0052 --plo=400 --pmax=560
PY solver/newmath/ring_count.py swings --bg=BG4RC
```

The flow tables of the other D of solution 5 are in the raw folder `I1326-five_low-dh370` of this repository.
