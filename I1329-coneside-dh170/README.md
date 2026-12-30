# I1329-coneside-dh170: stored state and logs of the cone-series checks

Machine: dh170-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1329

- `in/d4.npz`: solution 1 at D = 4 (F with rows p, m, a, c and (a²−1)/q on 161 radial nodes and 192 samples of τ, om, n),
  the input of `proof/check_series_cone.py state`, `tangent` and `iso` in the code repository.
- `r10/`: logs of the final code (`test`, `state`, `sym`, `iso` sym and all, and the controls `--mutate=exponent`,
  `constraint`, `clock`, `symbol`). These are the logs the note's numbers come from.
- `r9/`: `iso`, `tangent` and the `iso` controls (`exponent`, `constraint`, `clock`, `nofix`, `tangent`).
- `r8/`: `state` at 383 samples and its controls.
- `r6/`: `state` at 15 harmonics and at 35 harmonics on 127 samples (aliased, kept as a diagnostic: constraint 1.33).
- `r7_VOID_N127/`: void, `state` runs on 127 samples before the default was changed to 383.
- `forecast.md`: forecasts written before each step, with their scores.

Commands are in the docstring of `proof/check_series_cone.py` at branch `wip/i1329-coneside` of the code repository.
