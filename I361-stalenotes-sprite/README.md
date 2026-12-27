# I361-stalenotes-sprite: audit of the all-harmonics notes for stale statements, and the phiabs output-window test

Machine: a Fly sprite (x86-64 Linux, 8 vCPUs), 2026-12-27 from 01:43 UTC.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361 (and #89 for the D 100 notes)

- `facts.md`: the current value of each headline, with file and key. `statements.csv`: every statement read, with its verdict.
  `changes.csv`: every edit (file, line, old, new, source). `make_statements.py` writes statements.csv; `edit.py` made the edits.
- `phiabs_N{100,130,160}.csv`, `phiabs27_*`, `phiabs109_*` and their logs: `far_weighted_quad.py phiabs` on
  I89-low-dh370/states/u_13_90_100.npz with the output powers cut at N = 100, 130 and 160, at nu1 = 91, 27 and 109
  (command: `far_weighted_quad.py phiabs u_13_90_100.npz --nu1=NU --N=N --out=phiabsNU_NN.csv`, from solver/inner_conv).
- `forecast.md`: forecast and score.
