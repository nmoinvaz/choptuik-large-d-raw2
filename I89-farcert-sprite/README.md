# I89-farcert-sprite: certified bounds of the weighted norm at D 100 (fields, M_s, Lemma C, D1, D2, K)

Machine: Fly sprite (x86-64 Linux, 8 cores, shared). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/89

Written by solver/inner_conv/far_weighted_cert.py (proof/A_far_weighted_cert.md, branch wip/i89-far-cert), from the centers c70_57_70_100.npz and c90_73_90_100.npz
(sha256 0d27f7d6... and 51bcbaeb..., input folder of the task). Files: K<J0>.json (product constant), f70.pkl and f90.pkl (the fixed-point enclosures of the fields: python pickles of
Fx objects, load them with far_weighted_cert.py as __main__), b70.json and b90.json (T, M_s, Lemma C, D1, Z2 with the float64 values), d2_<center>_<nu1>.json (D2's Schur sums), logs (*.log).

Run order: K<J0>.json, f70.pkl and f90.pkl (`fields`, 7 and 13 minutes), b70.json and b90.json (`all`, which exits 1 by design, see proof/A_far_weighted_cert.md section 6), d2_<center>_<nu1>.json (`d2`,
28 to 40 minutes each), d2csv_*.log and csv/ (the rows of solver/inner_conv/data/far_weighted_cert.csv, joined in this order: all70, all90, d2_70_91, d2_70_147, d2_90_91, d2_90_147).
Every JSON holds the sha256 of the center and of the code (b83f708c5cdf...). exits.txt lists the exit codes of the commands run through a shell chain.

controls/: `far_weighted_cert.py check` unbroken and with each of its eight --mutate names, run on dh370 (Fedora 45) by the reviewer.
The pickles run code when they are loaded: load only files whose hash you have checked.
