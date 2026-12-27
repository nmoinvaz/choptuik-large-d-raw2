# I89-d100-block: the block's bounds and the closing test at D = 100 in the weighted norm

Machines: dh610 (Fedora, i7-12700) for the block, macmini-m5-pro for the center and its defect, macOS arm64 for the join
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/89

- `dh610/full3.sh`, `full3.log`, `blk_full3.json`: `far_weighted_block.py bounds` at the refined center c90_73r (M 33, M2 167, Lm 225,
  N1 140, J0 90), 4 h 43 min, exit 0. `full*.{sh,log,rc}` before it belong to the stored center c90_73 and were stopped.
- `mm5/refine.py`, `refine.log`, `c90_73r_90_100.npz`: the refined center. `xf3_90_33_J90.json`, `bnd3*`: the defect's bound and its controls.
  `d2r_90_169.json`: D2 beyond harmonic 169. `newc*`, `newd*`: the enclosures and the center's constants. `ch*_*.npz`, `chk_*`: the checks of the defect program.
- `f90r.pkl`, `f90rx12.pkl`: the enclosures of the center's fields at X 1.02, SG 0.2 and at X 1.2, SG 0.02.
- `join_full3.json`, `join.log`: the closing test, which closes (Z 0.7635, 32.8 times the room needed). `check.log`: the join's own check.

Rerun the test from solver/inner_conv: `python3 far_weighted_block_join.py join RAW/dh610/blk_full3.json RAW/mm5/xf3_90_33_J90.json RAW/f90r.pkl
RAW/f90rx12.pkl RAW/mm5/d2r_90_169.json` (about 5 s). Home folders were cut from the paths in the logs.
