# I1326-srev-dh370: a second program for the sweep of S (existence of solution 2 at D = 4), logs, outputs and controls

Machine dh370-fedora (Fedora, 6 cores, 1 to 3 processes). Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1326.
Branch wip/i1326-srev of the code repository, program `solver/rt/s_review.py`, note `notes/SECOND_EXISTENCE_S_review.md`.
Started 2027-01-01 21:07 UTC. The group maps read at full size are the first set (r1, 4 nodes) of I1326-exmat-dh610; their
280 `.npz` files have the SHA-256 of that run's `groups_npz_sha256.txt` (`log/in_sha256.txt`, no difference).

| path | what it holds |
|---|---|
| hand.md | what S must bound, written before the code was read (21:10), and the comparison with the code |
| forecast.md | the forecast, design and pass criteria, written before any run of mine |
| arb150/ | ball values (400 bits), pilot size nc 150, k1 100, c 13, 145, 253, every b |
| f64_150/, f64_550/ | my float64 contributions per b (pilot, full size) |
| f64_150_theirA/ | my float64 at the pilot with their inverse A (`--afile`) |
| dd150/, dd550_c13/, dd550_sel/ | my double-double per b (pilot; full size c 13 all b; full size c 13, 145, 253 at b 0, 50, 100, 200, 252) |
| ctl_weight*, ctl_dropgroup* | the planted-error runs (exit 1 in the comparison) |
| sw150_theirs/ | their sweep at the pilot size: S.json and S.csv (the per-column files stay on the machine) |
| ev/ | analysis scripts and outputs, controls.sh and controls.txt, ddcheck outputs, mparts, sweeps of the runs |
| log/ | logs of every run |
