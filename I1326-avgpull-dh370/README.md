# I1326-avgpull-dh370: runs of pull_average.py, R against the harmonics of the background kept (k = 2 to 10, pairs 2 to 4 of k = 6)

Machine: dh370-fedora (x86-64 Linux, float64, python-flint not used). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326
Code: branch `wip/i1326-avgpull` of choptuik-large-d, `solver/newmath/pull_average.py`; the note is `notes/PULL_AVERAGE.md`.
The input states are the `states/` of `I1326-slopeproof-sprite` of this repository (k = 2 to 9) and `cnt2/n10.txt` of the
M 41 states of `I1326-law-mm5/law_states.tar.xz` of choptuik-large-d-raw (k = 10, sha256 cc20bbbf95ef337c).

- `forecast.md`: the forecast before each run longer than 10 minutes, and its score. Rounds r2 to r6, r8 and r9 have no
  forecast written before them.
- `r<N>/`: one run round, `*.csv` the rows (`pull_average.py harmonics`, `terms`, `roots`) and `*.log` their output.
  The CSVs of the rounds named below are collected into the tables of the repository by `pull_average.py collect`,
  `collect_terms`, `collect_roots` and `collect_pairs`.
- `lane*.sh`: the scripts that started the rounds r11 and r13 to r16 (the earlier rounds were started by hand from the
  same commands).

| Round | What |
|---|---|
| r1 | k = 3 to 6 at (80, 21), H = all, 12, 8, 4, 2, 0 (`r1/n6_H8*` duplicates r3's, not collected) |
| r2, r3 | k = 6 first runs and the H = 0 and H = 8 rows collected |
| r4 | k = 3 to 7 at (80, 21); `wrongstate_n8` is a wrong state (period off by 5e-6, R 0.872), VOID, not collected |
| r5 | check logs |
| r6 | k = 8 and 9; `wrongblock_n10` (block (80, 21): wrong root, R −2.88) and `wrongroot_n10` are VOID |
| r7 | k = 6 term split at (80, 21), H = all to 0 (`terms`) |
| r8 | `check` logs and the `maskres` mutation (exit 1) |
| r9 | k = 10 at (96, 23), H = all, 12, 8, 4 |
| r10, r10hi | k = 2 at (70, 21) and k = 6 at H = 16, 20, 24 |
| r11 | k = 6 at (80, 21) with the continuation bar 0.01 (H = 0, 2, 4, 8, 12); `stopped_H2-12_first_try.log` is a run stopped at 2 min |
| r12_void_inverse_iteration | VOID: inverse iteration did not converge, replaced by `roots` |
| r13 | Arnoldi roots of the cut pencil, k = 6 at (60, 17), H = 0 and the H = all control |
| r14 | H = 0 root of k = 6 at (60, 17), (70, 19), (80, 21); (50, 15) did not converge in the background |
| r15 | pairs 2 to 4 of k = 6 at (80, 21), H = all, 12, 8, 0 |
| r16 | k = 10 at (96, 23), H = 2 and 0; `stopped_memory_first_try.log` is a run stopped at 2 min |
