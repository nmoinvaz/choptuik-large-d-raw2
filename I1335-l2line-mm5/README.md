# I1335-l2line-mm5: the l = 2 mode of solution 1 from large D down to its onset of growth: shooting and grid runs

Mac mini M5 Pro. https://github.com/nmoinvaz/choptuik-large-d/issues/1335

- `shoot/`: first round, VOID from D 16 up: at l2_line.py 537628cc3 those rows return the starting guess (M has two more small
  singular values at every rate). Rows at D 8.25 to 12 agree with the second round.
- `shoot2/`: rates and eigenvectors from the shooting program (solver/newmath/l2_line.py 012080f58: a zero of det M), one npz
  per D, `shoot.jsonl`, and the chains' logs.
- `grid/`: rates from the grid program (grid_mp.py) at several resolutions.
- `states/`: states re-noded to the grid program's nodes (hp/relayout.py --nodes).

shoot2/: also VOID from its second D on (the root search did not reach its zero; fixed in the script). shoot3/ is the good round.
- `shoot3/`: third round, l2_line.py 3477e12a0 (det M's exponential factor divided out). D 8.25 to 34 give rates; D 35 and up are
  marked void in `shoot.jsonl` (no signal in float64).
