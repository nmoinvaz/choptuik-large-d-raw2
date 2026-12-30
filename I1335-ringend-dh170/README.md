# I1335-ringend-dh170: logs, tables and scripts of the ring-end runs (solution 1 and solution 2)

Machine: dh170-fedora (x86-64 Linux, one thread per process). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335

Code and notes: branch `wip/i1335-ringend` of choptuik-large-d (`solver/newmath/ring_end.py`, `ring_end_waves.py`, `notes/RING_END.md`).

- `forecast.md`: the forecasts written before each step and their scoring.
- `r1`, `r2`, `r3`: tracks, fits, ray runs, wave runs and identity runs for solution 1 (`r2/rays_*` is void; `r3` is the final round).
- `r1/walk_fine`, `walk_up`, `walk_fill`: the `walk.csv` tables (echo period against D) that `ring_end_waves.py predict` reads.
- `r4`: solution 2. `track_s2_*` are the ring tracks of its walked states (D 3.73125 to 3.75), `track_s2_scan*` the scans for rings at
  D 3.74525 and 3.75 (both none), `w2_3.75`, `w4` the walks' `walk.csv`. The `VOID_*` entries are walks that stopped
  (`--top` at 1e-12; the step 0.02 stage). The states (`.rts`, `.npz`) are not kept here.
- `lints_final.log`: exit codes of the repository checks at the last commit.
