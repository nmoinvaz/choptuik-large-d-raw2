# I1326-third96-mm5: solution 3 from D 9.1 to 4.34 on 96 points in time

Machine: mm5 (Mac mini M5 Pro). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Every period of solution 3 that rested on 64 points in time (solver/rt/shoot, the coordinates of Reiterer and Trubowitz) solved
again on 96. `all.sh` runs solver/rt/rt_low.py `fine` on the 23 points in `s3/`; `s3/walk.jsonl` has one line for each solve, the 64-point
ones copied from I1326-lowd-mm5 (rt/rtwalk/s3) of the first raw-data repository. hp/data/points_rt_third.csv is made from that
folder and this one, see the docstring of rt_low.py; `table.log` is its output. `run.sh` is the first test at D 4.7, 4.5, 5 and 4.4.
`void_binary` and `void_nodes` are two starts that stopped at once (a missing program, matching points too far in).
