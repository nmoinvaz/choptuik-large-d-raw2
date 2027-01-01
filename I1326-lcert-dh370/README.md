# I1326-lcert-dh370: runs of l_cert.py, the enclosure of L of the existence proof of solution 2 at D 4

Machine dh370-fedora. Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1326. Branch wip/i1326-lcert of the code repository. Written 2027-01-01 19:30 UTC.

- forecast.md: forecast before the runs, its addenda, and the scoring.
- r1, r2, r3: first pilots. r1 ran at rho 3.162e-6 (void: the certified profiles do not close group 274 there, ratio 1.377), r2 and r3 are pilots at rho 1e-7 before the last two edits of the script (void as record; r4 repeats them).
- r4: the record. `*.jsonl` one row per group, `*_table.csv` L per group, `summary.txt` and `controls.txt` from summary.sh and controls.sh, logs of every run, ichi_float.npy (float profile of 1/chi, 560 x 40).
