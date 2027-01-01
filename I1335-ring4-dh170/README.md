# I1335-ring4-dh170: output of the runs for where solution 4's last pair of light rings ends

Machine: dh170-fedora (x86-64 Linux, 8 cores). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335.
Code: branch `wip/i1335-ring4` of choptuik-large-d (`solver/newmath/ring_map_fourth.py`, `ring_map_ends_plot.py`), run from a worktree of it.
Times are UTC, 2026-12-31 22:39 to 2027-01-01.

| folder | what | command |
|---|---|---|
| `forecast.md` | forecasts written before each run, and their scoring | |
| `r1/` | solution 3's last pair again from stored states (`known`), with the `--mutate=window` control | `ring_map_fourth.py known --rt=DIR --out=r1/known` |
| `r2/s/` | solution 4's stored states D 3.7 to 4.1 sampled on 200 nodes; `r2/pairs/` the net search of closed rays | `light_rays_higher.py sample STATE.rts --out=r2/s --Nq=200`, `ring_map.py pairs` |
| `r3/` | `follow` on the stored states (`f3`), with 4 states (`t4`), without D 4.0 (`d40`), with 4 states and without D 4.1 (`t4d41`); `tab.csv`, `ends.csv`, `rules.csv` | `ring_map_fourth.py follow --rt=DIR --out=DIR --csv=FILE [--through=4] [--drop=D]` |
| `r4/w392/`, `r4/w394/` | the two new states of solution 4, D 3.92 and 3.94 at M 128 (`M128/*.rts`, `*.log`, `walk.jsonl`); `w392_void*` are not kept | `solver/rt/rt_s4_low.py predict OUT D --M=128 --old=WALKDIR --exe=rtshoot --threads=2` |
| `r5/` | `follow --add=3.92,3.94` and the table and ends over all sets (`final.csv`, `final_ends.csv` are the files of the code repository) | `ring_map_fourth.py follow ... --add=3.92,3.94` |

The interpolation caches of the runs (`interp_*.npz`, 46 MB each) and the stored input states are not here; the first are rebuilt by `follow`,
the second are the ones of notes/FOURTH_SOLUTION_RT.md.
