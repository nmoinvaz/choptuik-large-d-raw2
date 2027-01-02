# Solution 12 (#1326): what runs, how to read it, what comes next

Written 2027-01-02, 06:46 UTC.  Machine desktop-pc.

## Result so far

Solution 12 at D = 20: Delta = 4.217615689 (M 121, J 3400).  The forecast 4.2178 holds (miss 0.004 %).
Code: branch `wip/i1326-s12`.  Raw: raw2 folder `I1326-s12-win2`.  Local: `C:/Users/nathan/Source/out-s12`.

## What runs

Two detached runners (started with WMI, no terminal), running `detached.py` in out-s12:

| runner | jobs in order | each job |
|---|---|---|
| `detached.py D20M121J D20M121off` | J 3800 at M 121; then the start moved by 1e-5 | 4 threads, about 11 GB, 1.5 to 2 h |
| `detached.py D21M113` | D 21 at M 113, J 3000 (started 06:51 UTC) | 2 threads, about 7 GB, about 1.5 h |

D20M121J was started by a session's shell and its runner only waits for it.  If it dies without an `exit` line, the
runner starts it again from the beginning.  D20M121off and D21M113 are started by their runners.
D 21 at J 3000 ended at 06:50 UTC: 4.016059976809, -2.7e-8 from J 2700.
D20M121J ended at 07:23 UTC: PASS, 4.217615688264, -4.0e-10 from J 3400.
`check_D20M121off.log` is an empty directory on purpose: it stops the old shell from starting that job a second time.

- Log of the runners: `detached.log`.
- Log of a job: `check_NAME.log` (started by the shell) or `det_NAME.log` (started by a runner).  The last line is `exit N`.
- Newton steps while a solve runs: the newest files `tmp*` in `out-s12/tmp` (runner's jobs) or in `%TEMP%` (shell's jobs).
- Stop rule: the solver stops when solved or after 20 Newton steps; a runner kills its own job after 6 h.  A step
  above 0.1 in the per-step output means the solve has left the root: kill it with `taskkill /T /F /PID <pid>`.
- Restart after a reboot: run the same `detached.py` line again.  Finished jobs are skipped.

## How to read a result

The log's line is `PASS:` or `FAIL:`, the period, the period it started from and their difference (bar 1e-6 for a step,
1e-9 for a moved start).  `FAIL` with `exit 1` is a measured step above the bar, not a crash.  A finished check also
appends a record to `walk12/checks.jsonl`.

Expected: D20M121J within 1e-8 of 4.217615689; D20M121off returns within 1e-9; D21M113 within 1e-6 of 4.016059977.
If D20M121J or D20M121off fails, D = 20 is not accepted and `notes/PHASE_LEFT.md` section 6 must say so.

## What comes next

1. From the code's root, with R = the raw folder: copy the new logs and states there (`raw_collect.py`), then
   `python3 solver/inner_conv/s12_walk.py low R --write` and `python3 solver/inner_conv/s12_forecast.py score --write`.
D21M113 ended at 08:21 UTC: PASS, 4.016059957126, -2.0e-8 from M 105.  Only D20M121off still ran at that time.

2. In section 6 of `notes/PHASE_LEFT.md` add the moved start's row to the table and change the sentence "The moved
   start was run at M = 97."  `note6.py` in out-s12 builds the section from `section6_draft.md` and the CSVs.
3. Not done: harmonic steps at D = 23 to 24.5; the chain solver below D 25.
