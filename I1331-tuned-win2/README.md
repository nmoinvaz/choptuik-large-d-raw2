# I1331-tuned-win2: which echoing solution a collapse at D = 12 reaches with one parameter tuned (#1331)

Machine desktop-pc (Windows 11). Task: https://github.com/nmoinvaz/choptuik-large-d/issues/1331
Code: `solver/matter/near_tuned.py` (branch wip/i1331-tuned), note: notes/NEAR_SECOND.md section 10.

- `st/`: the slices of solution 1 and solution 2 on h = 1/256 to 1/2048 (`data.sh`). The states they come from are in
  I1326-ninth-mm5 of choptuik-large-d-raw (`newton/low/j1`, `newton/nodes/s2`); `like.npz` is up2_D20.0437_M48.
- `scan/`, `scan_oldtest_0043/`: coarse scans of p at h = 1/256. `scan_oldtest_0043` and solution 2's runs in `scan/`
  were stopped by a margin cell or judged by an earlier black-hole test; no period is taken from them.
- `bis/s1_K512_a_oldtest`, `bis/s1_K512_a_stopped`: solution 1's bisection under the first test, and a rerun stopped
  before its end. `bis/s1_K512_a`: the rerun under the frozen test.
- `bis/s2_K512_a`, `bis/s2_K512_a_stopped`: solution 2's bisection stopped by margin cells; no period is taken from it.
- `regrid/`: the regridding test and its two mutations.
- `measure/`: the free solutions' largest 2m/r, black holes continued to 0.8, the step at which a margin cell halts
  (`nan_c.txt`), and the margin multiplied by 1.01 (`margin_diff.json`).
- `*.sh`, `*.py`: the commands, and the scripts that read the runs.
