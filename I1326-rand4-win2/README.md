# I1326-rand4-win2: Newton from random starts for echoing solutions at D = 4 and 12

Machine: win2 (desktop-pc)
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Program: solver/newmath/flow_random (Rust) and solver/newmath/random_search4.py of choptuik-large-d; the results are in
notes/RANDOM_SEARCH_D4.md there. Commands, from that repository's root, with this folder's search/ as OUT:

    python3 solver/newmath/random_search4.py library RAW LIB
    python3 solver/newmath/random_search4.py run LIB OUT --name=NAME --target=D --seeds=A:B
    python3 solver/newmath/random_search4.py table OUT

RAW holds the folders I1326-flow* of this repository. Start files are left out: each is rebuilt from its seed.

- `search/<run>/results.csv`: one line per start; `sol/<seed>.txt` the states that converged.
- `search/walk_12`, `near_12`, `known_*`, `basin*`, `confirm`, `coarse_why`: the checks, with their states.
- `logs/`: what the drivers printed. `pilot_runs/`: the trial runs on seeds 0 to 31. `forecast.md`: the forecasts,
  written before the runs, and their scores.
- `search/d12-k30` and `d12-amp-k30` were first started with an old `stop` file in place, which did nothing; the rows are
  from the restart.
