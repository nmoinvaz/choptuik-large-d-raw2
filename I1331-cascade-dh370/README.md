# I1331-cascade-dh370: runs of cascade.py, perturbed DSS solutions 2 and 3 in the cone frame (#1331)

Machine: dh370-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1331. Branch: wip/i1331-cascade
(`solver/newmath/cascade.py`, `notes/CASCADE.md`). Started 2026-12-31 22:39 UTC.

- `states/`: the plain-solve solutions 1, 2 and 3 at D 4 (`dsf_k_4.npz`), the starts of every run.
- `r2/`: the current round. Border runs (`border_*.npz` with `.log`), second-mode scans (`x2_*`), circle logs, and the
  CSVs that `cascade.py` wrote (`cascade_*.csv`). `scan_b.sh` and `scan_x2.sh` are the loops that made the scans.
  Runs stopped before they ended (no `.npz`): `border_s2_b3e-4`, `border_s2_b6e-4`, `border_s2_b6e-3`, and the bracket
  `void_border_s1_b1e-1_bracket.log` (both ends horizon). `shift_s1*.log` and `m.csv` belong to a planted test of the
  shift mode that failed and was removed.
- `r1_void/`: exploratory scripts and runs of the first round, with an earlier reading of the border. Void; not quoted.
- `forecast.md`: the prediction written before the runs, and its appendix.

Commands: each `border`, `circle`, `scan` and `dwell` of `notes/CASCADE.md` with `CASCADE_FLOW` (the flow program's
folder), `FLOW_REPO` (this repository's checkout) and `FLOW_STATES` set; the logs name each call.
