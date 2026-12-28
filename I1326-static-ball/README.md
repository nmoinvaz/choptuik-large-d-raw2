# I1326-static-ball: logs of the static-ball test of the plateau core (steps 1 and 2 of #1326)

Machine: Fly sprite (x86-64 Linux, 8 cores), 2026-12-28.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

- `commands.log`: each command with its exit code and last line (derive, ball, selftest, check and their planted errors).
- `step2_s{3,4,5}_D*.log`: `ball_slice.py study`, every line of two half echoes, then the plateau and control windows.
- `lines_s*_D*.csv`: the same lines as a table; `table.log`: the run that wrote `solver/cauchy/data/static_ball.csv`.
- Inputs (read only): `~/instar/` states s3 and s4 (D 8.5, text), s5 (D 9.5 and 10, npz).
