# I1335-ringfifth-dh170: solution 5 at D 3.515 and 3.45 (flow states and rings), solution 4 below D 3.15

Machine dh170-fedora. Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1335. Code and notes are in the main
repository on branch `wip/i1335-ringfifth` (`solver/newmath/ring_count.py`, `notes/RING_COUNT.md`).

| folder | holds |
|---|---|
| `sol/` | flow_period solutions (`w5_<D>_<grid>.txt`) and the starts of their walks (`st_`); the inputs copied from I1326-five_low-dh370 are named in `walk.sh` calls |
| `logs/` | the log of each solve (`s5_<D>_<grid>_walk.log`) and of each ring search |
| `met/` | flow tables (`flow_rings.py table`) of the new solutions |
| `csv/` | the rings of each census |
| `forecast.md`, `walk.sh` | the forecast written before the first solve, the walk script |
