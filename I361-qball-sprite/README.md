# I361-qball-sprite: the lemma on the rise of E's contraction constant on its ball, and the runs behind it

Machine: Fly sprite (x86-64 Linux, python-flint 0.9.0, FLINT 3.6.0), 2026-12-27.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

Code: `solver/inner_conv/q_ball.py` and `proof/A_all_q_ball.md` of branch wip/i361-q-ball. Inputs, none made here: the center polynomials
`box1.poly.json` (raw I361-modebox-mm5/first), `box1p`, `box2p`, `box3p` (raw I89-cone-sprite/centers), `box3` (raw I361-box4-mm5/centers),
and the program's stored norms (raw I361-boxnum-mm5/keep).

- `program_box1_node24.log`: nk_point.py's own State at box 1 node 24 (`q_ball.py program`), stopped at 25 minutes: enclosed weights with E's radius and the rise.
- `arb_box*.csv`, `arb_*.log`: the lemma at every weight from the python-flint fields, at nodes of boxes 1, 1p, 2p and 3.
- `rows_all.log`: the float64 run over boxes 1, 1p, 2p, 3 (its first try, with the weights above sigma 0.25, is not kept: those fields are noise).
- `cmp_centers.py`: my first comparison of the centers (the bound in `q_ball.py centers` replaces it).
- `forecast.md`: the forecasts of the runs.
