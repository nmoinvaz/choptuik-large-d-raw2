# I1326-priorcheck-mm5: which stored rtshoot periods rest on the prior, and the flow program against them

macmini-m5-pro. https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: solver/newmath/prior_check.py and solver/newmath/flow_against_rt.py, branch wip/i1326-priorcheck.

- `pilot/`, `pilot.csv`: four known points solved again from their states with priors 1e-5 and 1e-3
  (`prior_check.py run pilot.csv pilot --repos=... --exe=rtshoot`).
- `control/`: the planted control (`prior_check.py control control --repos=... --exe=rtshoot`).
- `forecast.md`: what was expected, written before the runs.

rtshoot binary sha256 492e00a2474cc0f15af7f260786d56abf21b67108a261fd2c54689ffc57a05f5.
