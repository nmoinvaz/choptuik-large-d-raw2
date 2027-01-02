# I1326-wall-dh170: raw output of the walks of solutions 2 to 5 up in D past their old walls, and the solves that ended them (#1326)

Machine: dh170-fedora (i7-7700, one thread per solve, three solves at a time). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326
Code: branch wip/i1326-wall of choptuik-large-d (solver/newmath/wall_walk.py walks, wall_reasons.py, wall_growth.py, wall_period.py and
wall_probe.py read the files here). The program is flow_period of the growing-mode task (prog2: repo crate, `rates` and a state norm
bound of 1e6), double-double throughout.

- walkA ... walkI: one walk each, walkX/sK/ holds the states sK_D_GRID.txt (only those of the walks that reached the most) and
  walk_sK_GRID.log, a line per predict and per solve. The keys of each walk's solves are in its `$ flow_period solve` lines
  (it=, max=, pieces=) and its environment in forecast.md.
- oldwalls/: the four states at the old walls (s2 18.895 G4, s3 16 G1, s4 11 G1, s5 9.375 G1) and midcount_rates.csv of the growing-mode
  task, which wall_growth.py reads.
- probe1, exp1, fixD, walkG/probe, seven: start residuals by number of states, pieces and cmin; the Newton keys at s3 19.8363; the
  drop test of wip/i1326-seven45 on a start of solution 4.
- forecast.md: the forecast written before each run and its score. rawcopy.sh: the command that copied these files.
- walkI: the last round (it=20 max=100): s4 solved to D 19.725, s5 to D 17.55, s3 (pieces=35) failed at 19.7863 and 19.8113.
  Walks A, F, G, H, I keep their states; B to E keep their logs only.
