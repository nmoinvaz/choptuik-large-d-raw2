# I1326-s12-win2: solution 12 walked from D = infinity to D 20 (#1326)

Machine: desktop-pc (win2), 2027-01-01 to 2027-01-02.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: branch `wip/i1326-s12` of choptuik-large-d.  Series solver `solver/inner_conv/ladder` (built `--release --locked` with
`RUSTFLAGS="-C target-cpu=native"`), driven by `solver/inner_conv/s12_walk.py`.  Below D 25 also
`solver/inner_conv/log_chain.py --exact`, on Windows with a stand-in for the Unix module `resource` (`shim/`).
Python 3.14, numpy 2.5.5, scipy 1.18.1, multidouble 10.7.0.

- `forecast.md`: every forecast, written before its run, and its score.
- `walk12/`: `walk.jsonl` (the series points), `rejected.jsonl` (refused solves and why), `checks.jsonl` (steps in M and J
  and moved starts), `solver.log`, `states/` (the third state of each counted point and the single solves at D 25 and
  below, gzipped; `*.rejected` are refused roots; `s13cand_D24` is a root near the forecast for solution 13), `checks/`.
- `walk12.log`: the output of every single start.
- `chain/`: the logs, records and states of the chain solves.
- `known*.log`: solution 11 at D 30 on the series, with its control.
- `check_D*.log`, `det_D*.log`: the checks of D 20, 21 and 22.  `NEXT.md`: the checks that still ran at the last push.

From the code's root, with this folder beside it:

    python3 solver/inner_conv/series_low.py table ../choptuik-large-d-raw2/I1326-s12-win2/walk12 --write=hp/data/points_series_s12.csv
    python3 solver/inner_conv/s12_walk.py low ../choptuik-large-d-raw2/I1326-s12-win2
    python3 solver/inner_conv/s12_walk.py refused ../choptuik-large-d-raw2/I1326-s12-win2/walk12 ../choptuik-large-d-raw2/I1326-s1011low-mm5/walk11
