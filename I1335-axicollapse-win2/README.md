# I1335-axicollapse-win2: axisymmetric scalar collapse out of round at D 4, 3.9 and 3.8

Machine: desktop-pc (Windows, x86-64).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335
Code: branch wip/i1335-axicollapse, crate solver/matter/axi_collapse and solver/matter/axi_*.py.

- `forecast.md`: forecasts written before the long runs, with their scores.
- `logs/`: output of the checks and their mutations.
- `runs/`: the last rounds of bisections. `r20`: compactness bound 0.99. `r21`: prolate D 3.8 with the bound at
  0.999. `r22`: second resolutions (80 nodes per e-folding, or l to 20). One CSV per bisection
  (`axi_bisect.py`), its log, and in the folder of the same name the fits and the profile of the run below (gzip).
- `drivers/`: the scripts that queued the runs. They hold the paths of this machine.
- `void/`: the bisection tables of earlier rounds, void as results (outer radius 8 to 32, 40 nodes per e-folding,
  or compactness bound 0.85). Kept as the record.

The command for one bisection:

    python3 solver/matter/axi_bisect.py BIN NAME.csv LO HI --rounds R --points 1 -- --n N --nl L --m L+L/2+1 \
        --eps EPS --rmax 64 --bh 0.99 --cfl 0.4 --per P --local 1

Histories and snapshots (several hundred MB) are not kept; the runs they came from are in the tables.
