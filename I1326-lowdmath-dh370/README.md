# I1326-lowdmath-dh370: low-D solves by collocation in a logarithmic radius, dh370

Machine: dh370-fedora, 2026-12-26 and 27. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326.
The other half of `I1326-lowdmath-mm5`, whose README explains the file names.

- `st/`: solutions 6 (m6, r6) and 8 (x8): solves, points, returns and states.
- `st0/`: the first day's solves of solutions 3 to 6 (records only).
- `logs/`, `scripts/`: batchNN.sh wrote logs/bNN.log.
- **Tables of 50 digits:** every solve here has the Chebyshev tables from before ce22f9321 of that branch. One step with 80
  digits moves solution 8 at D 17.6 by 4.2e-11 and at D 18.3 and 19 by nothing in 13 digits (`I1326-lowdmath-mm5/st/step20.jsonl`).
