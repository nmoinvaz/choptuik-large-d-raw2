# I1326-scan4-dh610: least-squares misfit against the period at D = 4 and the D = 12 known case (#1326)

Machine: dh610-fedora (20 cores shared with other runs), 2027-01-01 from about 16:00 UTC. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326
Code: branch wip/i1326-scan4 of choptuik-large-d (solver/newmath/period_scan4.py, walk_d.py, flow_period's `ls` mode), note notes/PERIOD_SCAN_D4.md.
r1/ the coarse (c20) states of the six solutions; r2/ the branch runs at D = 4 (branch.csv and states per solution and side);
r3/ the misfit of each solution's own field and the selftest; r4/ blends; r5/ the confirmation solves on finer grids;
d12/ the walks of solutions 2 and 4 to D = 12 and the D = 12 scan; forecast.md the forecast written before the runs.

Contents: `r1` coarse states (D = 4), `r2` branches (`sNdown`, `sNup`), `r3` zero rows and the selftest log, `r4` D = 4 blends,
`r5` confirm solves on F1 and F2 with their logs and states, `r6` the grid check, the plot table and `verify_confirm.txt`,
`d12` the D = 12 walks, branches and blends. `pushcopy.sh` made this copy; matrix dumps (`*.bin`) and scratch are left out.
