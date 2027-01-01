# I1326-lowcount-m3: growing spherical modes of Choptuik's solution from D = 4 down to 3.01

Machine macbook-air-m3. Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1326.
Driver: `solver/newmath/low_count.py` of the main repository (notes/LOW_COUNT.md).

- `program/`: the build that solves and gives the rates: I1326-growthdd/program (main.rs, multi.rs, Cargo.toml) with
  flow.rs, grid.rs and tableau.rs of `solver/newmath/flow_period/src`.
- `starts/`: starting states (D.txt), converted from stored states or, for 3.25, 3.225 and 3.2, predicted by `walk`.
- `states/`: solved states, `s1_D_GRID.txt`. `walk/`: the walk's solved states.
- `rates/`: output of `rates` (`.out`) and of `track` (`.track`), one per state.
- `logs/`: solver and driver logs, and the forecasts written before each stage.
- `tries/`: Newton runs started by hand, with their logs. D = 3.003 was damped to a step of 0.089 and stopped.
- `starts_by_hand/`: starting states made while finding the grids.

Result: one growing spherical mode on two grids at every D solved from 4 to 3.05. At D = 3.02 grids H2 and H3 give
all ten listed rates alike within 4.5e-5 but do not pass the period and cone tests. D = 3.01 has one grid and does not
settle. `logs/check*.txt` are the outputs of `low_count.py check`, plain and with each `--mutate`.

