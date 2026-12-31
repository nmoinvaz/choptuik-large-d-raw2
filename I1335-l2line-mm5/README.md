# I1335-l2line-mm5: the l = 2 mode of solution 1 from large D down to its onset of growth: shooting and grid runs

Mac mini M5 Pro. https://github.com/nmoinvaz/choptuik-large-d/issues/1335

The note, table and script are `notes/L2_LINE.md`, `solver/newmath/l2_line.csv` and `solver/newmath/l2_line.py` of
choptuik-large-d.

- `shoot/`: first round, VOID from D 16 up (l2_line.py 537628cc3): the rows return the starting guess, since M has two
  more small singular values at every rate. Rows at D 8.25 to 12 agree with the second round.
- `shoot2/`: second round (012080f58), VOID from its second D on: the root search did not reach its zero.
- `shoot3/`, `shoot4/`, `shoot5/`: the good rounds, rates and eigenvectors, one npz per D and `shoot.jsonl`. Rows with
  `dip` under 1.5 or `change` over 1e-3 are no result (D 35 and up, D 3.4). `void*` folders are void.
- `shoot_mutate/`: the shooting program's control at D 12, one metric coupling dropped; it returns no result (exit 1).
- `grid/`: rates from the grid program (grid_mp.py, its copy here) at several resolutions, with each run's log and the
  states re-noded to its grid. The `l2_up*` files are stored runs copied in to be tested.
- `series/`: the series runs, controls, sums, the table's log (`table.txt`) and the lock test. `planted_l1_*` are early
  two-target runs that showed the boost is no planted truth; `planted_l1_J56.log` was stopped part way.
- `overlap/`: the joins from one D to the next.
- `solve/`: background solves at D 4.125 that FAILED; nothing uses them.
- `states/SOURCES.txt`: where each shooting state lives.
- `sys/`: the run scripts, and one shooting setting changed at a time at D 12 and 20.

The table, from choptuik-large-d, with `R` this folder:

```sh
G=$(ls $R/grid/D8_N*.csv $R/grid/D12_N*.csv $R/grid/D20_N*.csv $R/grid/l2_up7*N26*.csv $R/grid/D40_N*.csv | paste -sd, -)
python3 solver/newmath/l2_line.py table solver/newmath/l2_line.csv $R/shoot3/shoot.jsonl $R/shoot4/shoot.jsonl \
    $R/shoot5/shoot.jsonl --series=$R/series/l2_J40_M15_K30.json,$R/series/l2_J56_M21_K30.json \
    --D=10000,2002,1114,500,200,150,100,70,60.01,50,45.05,40.020065 \
    --wide=35,32.021319,28,24.07972,20.043653,12,10,8,6,5,4,3.9733 --grid=$G
```
