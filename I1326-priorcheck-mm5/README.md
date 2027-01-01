# I1326-priorcheck-mm5: which stored rtshoot periods rest on the prior, and the flow program against them

macmini-m5-pro. https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: solver/newmath/prior_check.py and solver/newmath/flow_against_rt.py, branch wip/i1326-priorcheck.

- `pilot/`, `pilot.csv`: four known points solved again from their states with priors 1e-5 and 1e-3
  (`prior_check.py run pilot.csv pilot --repos=... --exe=rtshoot`).
- `control/`: the planted control (`prior_check.py control control --repos=... --exe=rtshoot`).
- `noise12/`, `diag_cases.csv`, `diag_result.csv`: three known points at noise 1e-12 with the same two priors.
- `walk/`: the flow program's walks (`flow_against_rt.py walks anchors --bin=flow_period --dir=walk`): `solves.csv` one row a solve, `progress.txt`,
  `logs/`, `sol.tar.gz` the solutions (`tar xzf sol.tar.gz`; predicted starts left out: `flow_period predict` makes them again from the nodes in `solves.csv`), `offset/` the one
  solve at a stored double D. The second grid at D 3.0975 is from `flow_against_rt.py second`. `walk/why/`: one grid setting at a time at D 3.1575 (`flow_against_rt.py why`).
- `anchors/`: the two solutions at D 4 the walks start from.
- `forecast.md`: what was expected, written before the runs, and the scores.

rtshoot binary sha256 492e00a2474cc0f15af7f260786d56abf21b67108a261fd2c54689ffc57a05f5.
flow_period binary sha256 3d091a213df3 (first 12 digits), built from origin/merge/fivefour.
