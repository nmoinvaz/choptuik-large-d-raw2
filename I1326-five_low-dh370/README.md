# I1326-five_low-dh370: flow solves of solution 5 (and 4) below D = 4, their light ring tables and the ring searches

Machine: dh370-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326 (task #1335). Code: branch
`wip/i1326-five_low` of choptuik-large-d (`solver/newmath/flow_period`, `flow_period.py`, `flow_rings.py`, `flow_ends.py`).

| folder or file | what it holds |
|---|---|
| `logs/s<k>_<D>_<grid>_<start>.log` | one log per solve of `flow_period solve`: `walk` (G1 from the neighbor D), `hup`, `hdn` (h moved by +-0.005), `G2`, `G2_cfl25` |
| `logs/ring_*.log`, `logs/rings_*.log` | ring searches of `flow_rings.py ring`, `guess_check_*.log` the guessed starts |
| `sol/w<k>_<D>_<grid>[_<start>].txt` | the solutions (`st_` the starts of the walks); `VOID_` files did not end in SOLVED or were killed |
| `met/s<k>_<D>_G<n>.npz` | the metric tables made by `flow_rings.py table` (Chebyshev series in ln X of G and gb at each step) |
| `parts/`, `rings_raw.csv`, `flow_rings.csv` | the ring rows of the searches and the one file of the repository (`solver/newmath/flow_rings.csv`) |
| `walk.sh`, `rings_run.sh`, `accept.sh`, `guess_check.sh`, `stage_raw.sh` | the scripts that ran them |
| `forecast.md` | the forecasts and their scores, written before each run |
| `flow_period.csv.orig` | the table `flow_period.csv` before these rows |
