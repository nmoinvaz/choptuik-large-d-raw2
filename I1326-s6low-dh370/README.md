# I1326-s6low-dh370: solution 6 from D 7.4 down to D 5 in Reiterer and Trubowitz's form

Machine: dh370-fedora (12 cores, 31 GB), rtshoot built from branch wip/i1326-s6low.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Forecasts are in forecast.md (fc.py and fc.txt for the first one). Rounds of runs are in r1, r2, ...; a round marked void is kept.

Rounds after r2: r4 (D 7.2 starts A and B, D 7.0 start A stopped unfinished), ctl (state control; the scaled control was stopped),
f1 (flow program from the RT states at D 7.2: does not start), f2 (flow program at D 7.2 from the polynomial through six flow
solves, grids G1 and G2), f3 (flow program at D 7.4 on G2), tab (table.py and table.txt, the numbers of notes section 4).
