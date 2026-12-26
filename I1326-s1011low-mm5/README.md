# I1326-s1011low-mm5: solutions 10 and 11 walked below D 56 with the double-double series solver (#1326)

Machine: macmini-m5-pro. 2026-12-26.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Solver: `solver/inner_conv/ladder_newton_n.cpp` of main 8504e0040, `clang++ -O3 -march=native -std=c++17 -DDDNUM` with gmp
and mpfr. Walk: `solver/inner_conv/series_low_a.py` of `wip/i1326-s89-low` (c8f79ea63). Start states: folder `I1326-s10-win2`
of the first raw repository, `nodes10/` and `nodes11/`. `control/` holds the D 56 solves from the D 57.1163 states, `walk10/`
and `walk11/` the walks (the states of counted points only).
