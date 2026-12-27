# I1331-tuned-win2: which echoing solution a collapse at D = 12 reaches with one parameter tuned (#1331)

Machine desktop-pc (Windows 11). Task: https://github.com/nmoinvaz/choptuik-large-d/issues/1331
Code: `solver/matter/near_tuned.py` (branch wip/i1331-tuned), note: notes/NEAR_SECOND.md section 10.

- `st/`: the slices of solution 1 and solution 2 on h = 1/256 to 1/2048 (`data.sh`). The states they come from are in
  I1326-ninth-mm5 of choptuik-large-d-raw (`newton/low/j1`, `newton/nodes/s2`); `like.npz` is up2_D20.0437_M48.
- `scan/`, `scan_oldtest_0043/`: coarse scans of p at h = 1/256. `scan_oldtest_0043` and solution 2's runs in `scan/`
  were stopped by a margin cell or judged by an earlier black-hole test; no period is taken from them.
- `bis/s1_K512_a`: solution 1's bisection under the final test (the control). `bis/s1_K512_a_oldtest`: the same under
  the first test, for the count of changed labels; `_stopped`, `_stopped2`: reruns stopped before their end.
- `bis/s2_K512_a`: solution 2 with E = 1e-3 under the final test: the bisection did not start, p = 0 undecided.
- `bis/s2_K512_a_margin`, `bis/s2_K512_a_stopped`: solution 2's runs stopped by margin cells; no period is taken from
  them.
- `bis/s2_K1024_a_E1e-5`: solution 2 with E = 1e-5: the scan and the bisection at step 0.3, stopped by runs whose clock
  stopped; `_crash`, `_stopped`: earlier starts. `bis/s2_K1024_a_E0`: the scan with E = 0. `bis/between`: 11 runs between
  p = 0.000186919 and 0.0001875.
- `bis/s1_K512_a_cfl0.15`, `bis/s2_K1024_a_E1e-5_cfl0.15`: the same two at time step 0.15 (`control15.sh`,
  `step15.sh`).
- `bis/s2_K1024_a_E1e-5_cfl0.1`: the last run, at time step 0.1, graded by conditions fixed before it (`ab.sh`;
  `ab_A.txt`, `changes_A.txt`, `ab_run.log`). The run on h = 1/2048 that was to follow was not made; `timing/` holds
  three runs that timed it, one of them on h = 1/2048.
- `x0pick/`: the end started nearer than 1.15, against the run from 1.15 (`x0pick.sh`, `cmp.sh`).
- `mend/`: the mended ends, the floor runs and the runs at other steps (`mend.sh`; `near_tuned.py mend`; `grades*.txt`,
  `bins*.txt`).
- `ends_*.csv`: how each run ended, by p (`near_tuned.py ends`).
- `outer_kept/`: solution 1 with nothing added and the region beyond the cone kept (a trapped shell at t = 0.496).
- `regrid/`: the regridding test and its two mutations.
- `measure/`: the free solutions' largest 2m/r, black holes continued to 0.8, the step at which a margin cell halts
  (`nan_c.txt`), and the margin multiplied by 1.01 (`margin_diff.json`).
- `*.sh`, `*.py`: the commands, and the scripts that read the runs.
