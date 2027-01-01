# I1326-growth6-dh170: growth rates of solution 6 at D 6 and 7, and the shift check of solution 5 at D 4

Machine: dh170-fedora, at most 3 processes, one thread each, nice 10. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326
Code: solver/newmath/growth_low_d.py at branch wip/i1326-growth6 of choptuik-large-d.

- `in/`: the solutions of flow_period that were read (s5_4_G2.txt, s6_7.txt, s6_7_G2.txt, s6_6.txt, s6_6_G2.txt; the
  `_G2` files are a second solution each).
- `r1/`: solution 5 at D 4, grid a, `rates in/s5_4_G2.txt 5 --grid=a [--shift=1e-3|1e-4]`.
- `r2/`: solution 6 at D 7 and 6, `laneA.sh FILE:GRID ...` runs `rates in/FILE.txt 6 --grid=GRID`. `s6_6_e` ran on more
  than one thread (the limit was not set in its shell); its numbers are valid, its time is not. `r2/void/` holds a run
  that was killed for that reason.
- `forecast.md`: what was written before the runs. `an.py DIR PREFIX`: lists the real rates of each run.

Contents: `in/` the solution files, `r1/` solution 5 at D 4 with shifts 0, 1e-3 and 1e-4, `r2/` solution 6 at D 6 and 7 on
grids a to e and two files, `r3/` the runs with `--norm=1` (solution 6 at D 6 and 7, solution 5 at D 6.25 on grids a, b,
d; the state is walk/M128/6.25.rts of I1326-low5-mm5), `multi/` the other program's output (multishoot 0cb39af and babe110),
`forecast.md` (written before the runs, scored below it), `laneA.sh`, `laneS.sh`, `laneT.sh` the launchers, `an.py` the
lister of real rates. `r2/void/` holds the log of a run that was started with several threads and killed.
