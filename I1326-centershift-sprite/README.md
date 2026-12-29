# I1326-centershift-sprite: held solves of the ladder at omega between and at solutions 7 to 15, D = infinity

Machine: a cloud Linux machine (x86-64, 8 virtual CPUs), 2026-12-28 and 29 UTC. Issue #1326 (https://github.com/nmoinvaz/choptuik-large-d/issues/1326).
Made by `python3 solver/newmath/center_shift.py offrun STATE W OUT.csv --exe=FILE` (J 150, M 17, scale 0.75, 15 values of A, step 0.1, around the solved A at W); start states
n7, n8, n10, n11, n12 and n15 of the solutions (from I1326-law-mm5 and I1326-law2-mm5). off_w<omega>.csv: one file per omega, rows of g and of the unmixed mean over the late powers.
profile_w12_tail.csv/.npz: one held solve 0.5 below solution 12's A (state kept for `center_shift.py profile`).
first_pass_g_only/, second_pass_g_only/: earlier passes with g at power J + 1 only (the unmixed mean had no powers above the threshold e^20); kept as records, superseded by the files above.
The first pass had 5 omegas at half = 0.8; the second 4 at half = 0.7, cut off by hand when the threshold was lowered.
j150_too_low_omega15/: the three solves at omega of solution 15 and the midpoints 14/15 and 15/16 at J 150: |g/tail| stays near e^-9 over 1.5 units of A (no crossing), so J 150 is below the floor there; not used.
