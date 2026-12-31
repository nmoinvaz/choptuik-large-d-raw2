# I1335-l2line-mm5: the l = 2 mode of solution 1 from large D down to its onset of growth: shooting and grid runs

Mac mini M5 Pro. https://github.com/nmoinvaz/choptuik-large-d/issues/1335

- `shoot/`: rates and eigenvectors from the shooting program (solver/newmath/l2_line.py), one npz per D and a jsonl.
- `grid/`: rates from the grid program (grid_mp.py) at several resolutions.
- `states/`: states re-noded to the grid program's nodes (hp/relayout.py --nodes).
