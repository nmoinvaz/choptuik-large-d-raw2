# I1335-waves4-surface: test fields with large angular number on solution 4

Machine surface-laptop-4. https://github.com/nmoinvaz/choptuik-large-d/issues/1335
Code: branch wip/i1335-waves4 of choptuik-large-d (solver/newmath/waves_higher.py; notes/WAVES_HIGHER.md).
The states of solution 4 are those of choptuik-large-d-raw2 `I1326-low4-mm5/s4walk/fine128b`, copied as `st/s4_D<D>.rts`.

- `ring/w/`: window samples for the light rings (`light_rays_higher.py sample --Nq=200`, then `ring_map.py window --lo=0.06 --X=0.45`), and the run logs.
  `waves_higher.py rings4 ring/w --work=ring/interp --out=waves_higher_rings4.csv` reads them.
- `logs/`: one log a job (`start` line with the command, the script's output, peak memory, `exit` line).
- `forecast.md`: forecasts written before the runs, and their scores.

The test-field samples (200 MB each) are rebuilt by `waves_higher.py sample` and are not stored.
