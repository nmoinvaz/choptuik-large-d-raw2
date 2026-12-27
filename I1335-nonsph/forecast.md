# forecast 13:34 UTC (before `mode_vector.py table`)
- Time: 33 cases x ~18 s (modes call, both classes) on 3 procs: about 4-6 min.
- Result: first solution, D = inf: rightmost Re lam = 1 - l (l = 2: -1, 3: -2, 4: -3, 6: -5, 10: -9), from the l = 0 pair shifted by -l and the l = 0 value +1 seen in `shift`. Finite D within 1e-2 of that. Second solution, D = inf: 0.207 + 1 - l (-0.793, -1.793, -2.793). No mode right of 0 for l >= 2.
# forecast 14:07 UTC (before the final `scalar_modes_eqs.py check` runs)
- Time: 18-25 min each (the old runs took 11 min for the gauge test at l = 2 with one q; now two q values and a heavier l = 3), 3 runs in parallel.
- Result: normal run PASS (exit 0); --mutate=coupling fails the gauge test (exit 1); --mutate=angular fails the symbolic-l test (exit 1).
