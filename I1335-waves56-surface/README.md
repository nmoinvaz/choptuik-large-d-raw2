# I1335-waves56-surface: test fields with l = 8, 16 and 32 on solutions 5 and 6

Surface laptop 4, 2027-01-01. https://github.com/nmoinvaz/choptuik-large-d/issues/1335

Code: branch `wip/i1335-waves56` of the code repository. Commands below run from `solver/newmath`.

## States

Flow solutions (`flow_period`), read from folders of this repository:

| solution | D | state | grid |
|---:|---|---|---|
| 4 | 4 | `I1326-flow-mm5/sol/s4_4_G2.txt` | 26/30/22 |
| 4 | 4.5 | metric table of the stored state, known case only | |
| 5 | 4, 4.3, 4.5, 4.8, 5 | `I1326-flow-low-mm5/sol/s5_<D>_G2.txt` | 26/30/22 |
| 5 | 4.2, 4.4, 4.6, 4.9 | `I1326-flow-low-mm5/sol/w5_<D>.txt` | 20/24/18 |
| 5 | 4.55 | `st/s5_4.55.txt`, solved here | 20/24/18 |
| 5 | 5.35 | `I1326-flow-mm5/sol/s5_5.35_G2.txt` | 26/30/22 |
| 6 | 4, 4.5, 5 | `I1326-flow6-mm5/sol/s6_<D>_G2.txt` | 26/30/22 |
| 6 | 4.1 to 4.4, 4.65, 4.7, 5.2, 5.25 | `I1326-flow6-mm5/walk/s6_<D>.txt` | 20/24/18 |

D 4.55 of solution 5:

    flow_period predict start_s5_4.55.txt w5_4.4.txt w5_4.5.txt w5_4.6.txt d=4.55
    flow_period solve start_s5_4.55.txt st/s5_4.55.txt n0=20 nn=24 nf=18 k=50

## Samples (not stored: 0.4 to 2.1 GB each)

    flow_rings.py table STATE tab/sK_D.npz
    flow_polar.py sample tab/sK_D.npz --out=bg --Nt=3072 --Nq=4800      (solution 5)
    flow_polar.py sample tab/sK_D.npz --out=bg --Nt=3072 --Nq=6400      (solution 6; D 4.7 with --Nt=3456)

The ring windows are `flow_polar.py rt`'s, with the options in `waves_higher.py`'s docstring.

## Files

- `forecast.md`: what was written before each run, and its score.
- `rw/`: one `waves_higher.py rates` run per CSV, `sK_D<D>_l<l>_dxi<step>_diss<damping>.csv`.
- `rings/`: the shards of `flow_polar.py rings`.
- `logs/`, `scripts/`: the run logs and the queue scripts.
