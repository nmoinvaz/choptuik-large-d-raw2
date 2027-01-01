# I1326-midcount-dh170: flow states and growth rates of solutions 2 to 5, D 8 to 20

Machine: dh170-fedora (Fedora, x86-64). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

- `rates/`: `sK_D_GRID.txt` (flow state), `.solve` (log of the solve that made it), `.out` (`flow_period rates STATE count=26`),
  `rates.log` (one line per step). Grids: G1 n0 20 nn 24 nf 18 k 50; G4 n0 26; G5 n0 32; G6 nn 30; G7 nf 24
  (all as G1 but the named part); G2 n0 26 nn 30 nf 22 k 60.
- `chain/`: the walks in D (`walk_sK_GRID.log`, states without their predicted starts).
- `forecast.md`: written before the runs.
- Counted by `solver/newmath/midcount_count.py table rates` on the code branch wip/i1326-midcount.
