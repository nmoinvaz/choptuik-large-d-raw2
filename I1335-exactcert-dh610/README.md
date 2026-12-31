# I1335-exactcert-dh610: logs of the stage 2 and stage 3 runs of the cone-route existence proof (#1335)

Machine: dh610-fedora (Linux x86-64), python-flint 0.9.0, FLINT 3.6.0, numpy 2.5.4.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335
Code: branch `wip/i1335-exactcert` of choptuik-large-d, `solver/proof/cone_cert_bounds.py`,
`cone_cert_window.py`, `cone_cert_series.py`; note `proof/EXISTENCE_CONE.md` (sections 6 and 7 name each log).

Inputs: the stored orbit files `orb4_n80.npz` (D 4) and `wD3.46_n80.npz` (D 3.46) of the earlier task folder
`/home/nathan/Source/out-exact4/r1`, data cut at degree 12.

| File | What it holds |
|---|---|
| `logs/bounds_all.log`, `bounds_profile_*.log` | stage 2 sample tests of the bounds and two controls |
| `logs/series_D4_n160_K30_half.log`, `_p512.log`, `series_D346_n160_K30.log` | window residual at half step, 512 bits, D 3.46 |
| `logs/series_D4_n350_K54.log`, `series_D346_n350_K54.log` | window at the proof size, with `/usr/bin/time -v` |
| `logs/series_D4_n350_K54_run1_sample_noise.log` | first run, stopped by the float64 sample check's noise floor; void |
| `logs/series_controls.log` | the controls of the window code, with exit codes |
| `logs/window_controls.log` | the controls of the slice code, with exit codes |
| `logs/forecast.md` | predictions and their scores |

## r2: the second part (closing test in hours)

Logs of the candidate levels (L1 to L7), the closing, delta and close JSON, the control logs, the states and chord
monodromies, and the D 3.46 logs and states. Omitted: the 70 window files per set (win_*.pkl, about 330 to 490 MB per set)
and the per-window linear-pass files (lin_NN.npz, 10 to 15 MB each, 70 per set), which the commands in
proof/EXISTENCE_CONE.md section 9 regenerate.

### r2, D 3.46 hard groups

`r2/d346/part416/`: logs and residuals of the passes of groups 10 to 19 at (416, 64, 256) (`run --groups`), merged with the
(352, 54) pass of `L6.log` by `close_D346e.json` (`lin/closing_D346e.log`). Omitted: their window files (win_D346c, 484 MB;
win_D346d, 193 MB).
