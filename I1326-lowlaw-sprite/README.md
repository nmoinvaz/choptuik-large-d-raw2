# I1326-lowlaw-sprite: the free-end log law for the periods near D = 3, and the limit curve's principal values

Machine: a Fly sprite (x86-64 Linux); `rerun/` on dh370-fedora (x86-64 Linux).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

- `forecast.md`: what was expected, written before the first run.
- `linger_try.log`, `linger_345.log`, `linger_final.log`: `solver/rt/rt_near3.py linger` (windows of 3 points, of 3 to 5, and the
  run that wrote `solver/rt/data/rt_linger.csv`).
- `rerun/`: the same run and its two controls (exit 1), `limit_curve.py check`, `pvcheck` with its control (exit 1), `table`, and
  `limit_second.py check`. `rc.txt` lists the exit codes. The table equals the committed one byte for byte.
