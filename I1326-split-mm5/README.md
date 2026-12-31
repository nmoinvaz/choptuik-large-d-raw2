# I1326-split-mm5: solution 1 between D 3.0475 and 3.2, where its rate on the light cone gets a second hump

Machine: Mac mini M5 Pro. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

`walks.sh` made both walks: `down/` from D 3.2 and 3.3, `up/` from D 3.0475 and 3.028 (`down.log`, `up.log`, `walk.csv` in the logs). `in/` holds the states they start from.
`run.sh` and the logs `3.*.log` are six direct solves from an interpolated start that FAILED (NaN) and are used nowhere. Read by `solver/newmath/reversal_switch.py hump` of
choptuik-large-d.
