# I1326-slopeproof-sprite: logs, states and scratch checks of the first-slope task (proof/FRONT_SLOPE.md)

Machine: a Fly sprite, x86-64 Linux, 8 cores, 8 GB, Python 3.14 (venv), python-flint 0.9.0, FLINT 3.6.0. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326
Branch: wip/i1326-slopeproof (code solver/newmath/front_slope.py, front_slope_cert.py, fixedpoint.py; note proof/FRONT_SLOPE.md).

- `center/`: `inf130.json` and its log, the center of the certificate of solution 1 at D = infinity (rho 41/1024, sha256 prefix b8c874d4107d8b16), made by nk_point.py on 2026-12-24 on this sprite (not rerun here).
- `cert/`: logs and json of `front_slope_cert.py run` (`b_main`, `b_alt`, the mutations `b_mut_*`; `batch.exits` the exits; `run1` to `run5` and `dbg` are the earlier runs, before a negative error term was fixed, `dbg.log` shows it).
- `pilot/`: `mode_cert.py run` at Re 2.01 and 2.007 (stopped, "near 9": its border's s(t) vanishes at the zero) and at 2.5 (closes).
- `final/`: the final reruns of front_slope.py (check, mutations, symmetries, finite, table) with `final_exits.txt`.
- `finite/`: the states of `mode_finite.py continue` (D 5002, 2002, 1002, 502 of solution 1, J 36) and its log.
- `scratch/`: scripts that are not in the repository and contain this sprite's paths: k2.py (the K-form check in float64, a1 = 3.0324521675702), bord.py (the bordered columns at one point), pilot1.py, t1.py (the relabel checks), fin.py, lie.py (first version of the determining equations), sym1.py and sym2.py (first versions of the two symbolic identities), fs0.py (the coordinator's script with paths changed), run0.log and run67.log.
- `states/`: the D = infinity states n1 to n7 of solutions 1 to 7 (first line M J a, second omega).
- `forecast.md`: the forecasts written before the runs and their scores.
