# I1326-pole-outside-s3: solution 3 at D = 4 with the further program, on grids past the light cone: not decided

Machine: Apple M5, macOS. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326. 2 January 2027. Programs as in `I1326-pole-outside`.

- `SOL3_PREDICTION.md`: what was expected, written before the runs. `SOL3_RESULT.md`: the result.
- `w120.log`, `f120p.log`, `f120m.log`: solution 3 free, and with the period held 0.1 % too long and too short: the same residual, so double precision does not determine it.
- `c2p.log`, `c2r.log`: the control, solution 2 held 0.1 % off and released.
- `w1*.log`, `n1*.log`: other grids. `svr*.log`: the smallest singular values.
- `polish.py`: solutions 2 at D = 5, 6 and 7 again, down to the rounding floor.
