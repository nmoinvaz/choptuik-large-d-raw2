# I1335-ringfix-dh170: flow solves, metric tables and ring tables of solution 4 near the end of its last pair, and the RT grid check at D 3.9

Machine: dh170-fedora (x86-64 Linux). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335

Code: branch `wip/i1335-ringfix` of choptuik-large-d (`solver/newmath/flow_rings.py`, `flow_ends.py`, `flow_ends_sixth.py`,
`center_mean.py`; the notes are RING_END_SIXTH.md section 7 and CORE_RINGS.md section 4a). Python: venv with numpy, scipy,
python-flint, one thread per process. `flow_period` is the release build of `solver/newmath/flow_period` in the worktree
`six_low` (same binary as the one of the runs of I1326-six_low-dh170; not stored here).

## sol/

Flow solutions of solution 4 (`w4_D_GRID.txt`, solved) and their predicted starts (`st_4_D_GRID.txt`). G1 is
`n0=20 nn=24 nf=18 k=50`, G2 is `n0=26 nn=30 nf=22 k=60`. D 3.9, 3.85 and 3.93 are copies of the earlier solves; 3.92, 3.925,
3.9273 and 3.9274 are new, and D 3.9273 is also solved on G2 (period 15.364402275339680 against 15.36440227530262 on G1).
`walk.sh SOL GRID "START_FILES" D...` solves each D in turn.

## met/ and parts/

`met/s4_D_GRID.npz` is the metric table of each solve. `parts/r_4_D_GRID.csv` is its closed rays (`flow_rings.py ring`); the
rows are in `solver/newmath/flow_rings.csv`. `rings_run.sh SOL GRID D...` makes a table and its rings.

## rtgrid/

`rtgrid.py` samples three RT states of solution 4 at D 3.9 (harmonics 96, nodes 128, fine 128b; copies of the `.rts` of
`I1326-low4-mm5/s4walk/`) with `light_rays_higher.py sample --Nq=200` into `samp/` and searches the rings in each with
`ring_map.search`. `rtgrid.log`: the three give the same two rings to 9 digits; the RT state at D 3.8 in their place gives
other rings (the control).

## logs/

`rings_*.log` and `walk_*.log` are the runs, `*_walk.log` the solves. `rings_a_check_crash.log` is the crash of
`flow_rings.py check` (`Metric` has no `w0` in `cmd_check`); `check` was not used. `logs_void1/` and `logs_void2/` are logs of
runs that were stopped or replaced (a first solve with rayon on all cores; a queued solve at D 3.9275 that was dropped); they
are kept, not counted.

`forecast.md` was written before the numbers and has the scores at its end.
