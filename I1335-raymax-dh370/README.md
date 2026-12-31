# I1335-raymax-dh370: how far a ray of light turns in collapses near the threshold, D 3.4 to 5

Machine dh370-fedora (12 cores, at most 6 processes of one thread each, 5 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335

Task: the most a light ray turns in the stored echoing solution 1 (forecast), in collapses of the bump and the shell at
D 3.44 to 3.8 as p approaches p*, and the fraction below p* at which the first ring of the spacetime held still appears.
Code and note: `solver/newmath/turns_collapse.py`, `notes/LIGHT_TURNS_COLLAPSE.md` on the branch wip/i1335-raymax of the
code repository.

Folders: `bg/` samples of the stored states (npz), `r1/`... one folder per round of runs, logs next to their outputs.

Step 2 (2026-12-30): `s2/` the collapse cases (logs, .rays files, done.txt), `c1/` the dropped-term control, `d1/` a dense-sampling run
(960 directions, 0.05 per group), `m1/` `m2/` the start set of the collapse program counted inside solution 1, `nc/` the diffs of the
null-cone crate (`raymax_crate2.diff` start columns, `raymax_crate3.diff` start columns and ray tracking) and the sha256 of the binaries.

Step 2/3 (2026-12-30 to 31): `n4/` reruns of the ring fraction for gauss D 3.475, 3.55 and 3.7, `m3/` the matched start set at 24 and 96
phases (`matched_<D>.csv/.log`), `d4/` the D 4 anchor cases of the brief, `rawpush.sh` the script that copies these folders here.
The bisection scan files (`s2/work_*/d_*.csv`, `d_*.txt`) are not kept; each case's p* and p_ring are in its log under `s2/logs/`.

Step 2/3, last part (2026-12-31): `m4/` the matched start set at 96 phases (`matched_all96.csv`, the table quoted in the note), `ctl/` the
controls (`ctl.sh` and `ctl.txt`, each with its `--mutate` run and exit code), `s2/work_*_N320` and `s2/logs/*_N320.*` the N 320 cases at
D 3.5, 3.6 and 3.8, `s2/par38.sh` and `s2/par38/` the angle runs of the shell at D 3.8, N 320 run in parallel (the p* bisection of that case was
stopped by hand at a relative bracket of 3.4e-9, see `s2/done.txt`), `nc/raymax_crate4.diff` the start-window options added to the null-cone crate
(`--rlo`, `--rspan`, `--psilo`, `--psihi`; the cases ran with the build of `raymax_crate2.diff`, N 160 and N 320 alike), each diff relative to the crate of another task, `forecast.md` the forecasts and their scoring. `r1/` and `r2/` are void
(a first version of the script); `r3/` is step 1.
