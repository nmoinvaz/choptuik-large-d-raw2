# I1328-rt-low-grids: solution 1 solved on two grids at the D below 3.0101 (RT solver)

Machines: dh610 (Linux, i7-12700), win2 (Windows, 20 cores), Surface laptop (Windows, 8 threads).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1328

`rtshoot` (solver/rt/shoot in the main repository) solved each D again with more points per period. The change of the
period from the smaller to the larger number is the column `grid_change` of solver/rt/data/rt_values.csv.

- `dh610/`: D 3.0048 to 3.0101 at M 96 and 128. `s2.sh`, `s5.sh`, `s6.sh` with their lists (`*.txt`), result lines
  (`*.txt.out`), `logs/`, and the solved states in `states_M96_M128.tar.xz`. Every solve of `s5.txt` failed because its
  list named the start files with a wrong folder; `s6.txt` is the same list with the names corrected.
- `surface/`: D 3.0002 to 3.001 at M 192, and D between 3.0047 and 3.028 at M 96 and 128, with
  `states_M96_M128_M192.tar.xz`.
- `win2/`: D 3.0000056 to 3.00001 at M 256 (`w1.out`, `states_M256/`) and D 3.00002 to 3.0002 at M 192 (`w2.out`). The
  logs at M 256 say NOT SOLVED because the constraint is over 1000 times the last harmonics; Newton itself converged.
  notes/RT_LOW_END.md 1 in the main repository says why these points count.

Six D were solved on both dh610 and the Surface laptop: 11 periods, equal in all 26 digits.

Read the logs with `python3 solver/rt/rt_values.py collect 1=LOG ...`.
