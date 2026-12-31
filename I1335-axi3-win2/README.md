# I1335-axi3-win2: axisymmetric collapse at D 3.6, 3.5 and 3.4 from almost round data

Machine: win2 (desktop-pc)
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335

- forecast.md: pushed before the runs; the score is at its end.
- logs/: the log of every bisection, aim and profile.
- closest/: the history of the closest dispersing run of each table (gzip). The profiles and tables made from them are
  in the code repository, solver/matter/data/axi_lowD_*.
- bh99/: the runs just above each closest run with the stop at 0.99 and 0.999 (ends.sh, ends999.sh).
- checks.txt: exit code and last line of each check and control.

The snapshots are not stored. `axi_lowD.py growth` writes them again from a table.
