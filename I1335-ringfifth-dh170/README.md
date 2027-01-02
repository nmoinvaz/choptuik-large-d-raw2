# I1335-ringfifth-dh170: solution 5 flow states at D 3.45 to 3.515 (G1 and G2), their rings, and the m = 2 end

Machine dh170-fedora. Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1335. Code and notes are in the main
repository on branch `wip/i1335-ringfifth` (`solver/newmath/ring_count.py`, `notes/RING_COUNT.md`).

| folder | holds |
|---|---|
| `sol/` | flow_period solutions (`w5_<D>_<grid>.txt`) and the starts of their walks (`st_`); the inputs copied from I1326-five_low-dh370 are named in `walk.sh` calls |
| `logs/` | the log of each solve (`s5_<D>_<grid>_walk.log`) and of each ring search |
| `met/` | flow tables (`flow_rings.py table`) of the new solutions |
| `csv/` | the rings of each census |
| `forecast.md`, `walk.sh` | the forecast written before the first solve, the walk script |

Update 2027-01-02: `sol/` holds the states (G1 for D 3.45 to 3.567, G2 for 3.45, 3.5, 3.515), `csv/` the rings and nets, `logs/` the
solves and censuses. The ring tables `met/` and `met2/` (73 MB) are not stored: `flow_rings.py table SOL.txt OUT.npz --w0=-10 --nc=400`
remakes one from a state. Solution 4 below D 3.15 is not in this folder; it was left out of the task.
