# I1331-aim2p-dh610: flow_cascade runs for the aim tuning at D 12 and D 4 (second program)

Machine: dh610-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1331

Made by `solver/newmath/aim_flow.py` and `solver/newmath/flow_cascade` on branch wip/i1331-aim2p of the code
repository. One subfolder per stage; each has the records the script read its numbers from.

Folders (paths as the note notes/AIM_FLOW.md names them):

- `cal12*`, `cal4_*`: calibration of the refit constants (`const.txt`) for D 12 (n0 18, 24, 28) and D 4.
- `gc`, `g2`, `d4`: solution 1 and solution 2 states (`.txt`, `.fr`), their modes (`.mono`, `_modes.npz` where small).
- `s1*`, `fin`: stage 1 runs (`.log`, `.tau` of H at the center), the planted and the control runs (`fin/*_m*` not kept).
- `s2f`, `s2g`, `s2d4`: stage 2 bisections at D 12 and D 4 (`.csv` result, `.log`, `.tau` of the end runs, `reversals_d12.csv`).
- `fm`: `false_spectrum.py` results for D 12 and D 4 (`d12_s1`, `d12_s2`, `d4_s1`, `d4_s2`) and for the walk (`walk_D*.csv`).
- `walk`: continuation of solution 1 from D 4 up (`s1_D*.txt`, logs, `fm.sh`, `walk.sh`, `sp12_walk.sh`, `fm_D*` modes and the
  `.mono` of D 6 and D 11 and 12 on the D 12 grid; the other `.mono` are not kept, their eigenvalues are in `fm/walk_D*.csv`).
- `sol`, `st`, `pol`, `r28`, `s1`, `s1.log`, `build.log`: the first D 12 solves of solution 1 and 2, the polish of solution 1,
  the early gain and drift runs, and the build log of `flow_cascade` on this machine.
- `border`: the `.rec` files (clock, rho, H(0), min f, core, grid, p) of the two end runs of seven stage 2 brackets, and the output of `border_check.py` on them (`border.csv`, `border.txt`); made from the runs of `s2g` and `s2d4`.
