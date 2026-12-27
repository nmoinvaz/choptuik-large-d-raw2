# I1326-lowdmath-mm5: low-D solves by collocation in a logarithmic radius, Mac mini

Machine: macmini-m5-pro, 2026-12-26 and 27. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326.
Code and what the runs showed: branch `wip/i1326-lowd-math` of choptuik-large-d, `solver/inner_conv/log_colloc.py`,
`log_chain.py`, `log_inputs.py`, and `notes/LOW_D_MATH.md`.

- `st/*.jsonl`: one line for each solve (`log_chain.py solve` or `walk` with `--out=st/PREFIX`), `*_points.jsonl` one line
  for each point of a walk, `step.jsonl` one Newton step from stored states (`log_inputs.py step`), `returns.jsonl` and
  `tests.jsonl` the return tests (`log_inputs.py back`, `solver`).
  `ratio.jsonl` and `step19.jsonl` have the last coefficients at the cone and the weakest singular value (`log_inputs.py tails`,
  `step`), `map7.jsonl` and dh370's `map6.jsonl` the solves with the map's gam times 1.01.
  `step20.jsonl` is one step with the 80-digit Chebyshev tables of ce22f9321, `returns20.jsonl` the return tests with them.
- **Tables of 50 digits:** every solve and state here has them, except the prefixes c9, c10 and c11 (solutions 9, 10 and 11
  solved again with 80 digits), `step20.jsonl` and `returns20.jsonl`. For x9, x10, q10 and f11 they are the main error, 5e-4
  in the period of f11 at D 25 and more with 94 points; keep those as the evidence, not as results.
- `st/*.npz`: states, PREFIX_D_M_N(points)_uend_u0_shape. Prefix x7, x9, c9, x10, q10, c10, f11, c11, r6, f6, p4: the digits are the
  solution, except p4 (solution 4) and q10 (solution 10 with a longer piece at the light cone).
- `st/w10_qd.npz`: solution 10's start at D 21, M 89, 3x44+68, made from the series state (`scripts/mkstart.py`). A solver
  whose small system is in double-double gives known vectors back 1e12 times themselves off there. `st/w41.npz`: the same at M 41.
- `logs/`, `scripts/`: the batches (batchNN.sh wrote logs/bNN.log) and the small programs they ran. `scripts/forecasts.txt`
  has the forecast before each test and its result. `scripts/tables_mm5.sh`, `mkfixed.py` and `mkrows.py` made hp/data/points_log_s4.csv,
  points_log_s6_s11.csv and the additions to log_chain_solves.csv; `by_hand.jsonl` holds three returns read from logs b83,
  b113 and b112 (dh370), whose program stopped before it wrote them.
