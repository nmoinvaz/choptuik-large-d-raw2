# I1326-exb-dh370: where the b of the change-of-T part comes from, the true b, and the chain u2 (task exb)

Machine: dh370-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326. Code: branch wip/i1326-exb of the code repository.

| file | what |
|---|---|
| bbar_split.csv / .log / _prof.npz | `exb_split.py bbar` with the old chain: per part, every link, certified / float / center |
| bbar_split_u2.csv / .log / _prof.npz | the same with `--chain u2` (b = 1.5356e4 at part 506); bbar_split_u.log is the chain u, superseded |
| true_links_0949.csv / .log | dual norms of every link at t/T = 0.949 (part 531) |
| true_win0..2.csv / .log | nq, nw at the 140 window centers (j + 0.5) / 140, angles 0 and pi, degree 100 |
| true_angles.*, true_n80.* | 16 angles at t/T = 0.1464; the degree-80 orbit at t/T = 0.1464 and 0.949 |
| exb_close_final.log, exb_close_scan_*.log, close_*.log | `exb_close.py` runs (the scan_low / chain / low logs are the mutations, exit 1) |
| round_u2*.log | `exb_round.py` (exit 0) and its mutations up, exact32 (exit 1) |
| st_*.log | `exb_split.py --selftest` and its mutations |
| forecast.md | forecast and score |
| scratch/ | exploratory scripts (not tracked in the code repository) |

Inputs: folder I1326-exist2 of this repository (profiles, s2_n100_h2.npz, s2_n80_h3.npz). Numerical evidence (float64 orbit, convex solver).
