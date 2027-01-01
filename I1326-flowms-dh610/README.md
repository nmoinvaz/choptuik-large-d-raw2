# I1326-flowms-dh610: runs of flow_period's solver through multishoot's closed orbits (engine=multi), against its own loop

Machine: dh610-fedora (Fedora, x86-64, 20 cores shared with other runs), 2027-01-01 01:43 to 06:30 UTC.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

The programs are `solver/newmath/flow_period/` (`multi.rs`) and `solver/newmath/flow_engines.py` on the branch
`wip/i1326-flowms` (both engines), and `wip/i1326-flowms-only` (the module as the only engine). The table made from these
logs is `solver/newmath/flow_engines.csv`. The start files are in the folder `I1326-flowperiods-mm5` of the first raw
repository.

- `forecast.md`: what was expected before each group of runs, and the scoring after
- `r1/`: the D 7 smoke test, both engines (`d7_multi`, `d7_own`)
- `r2/` (`logs`, `sol`): `flow_engines.py run in r2 --jobs=3 --threads=2` at cfl 2.5, half period moved
  by 0.1 %, both engines, the 14 rows; `r2.log` holds each job's exit code
- `r3/`: `flow_period multicheck start_s5_D7.txt cfl=2.5 mutate=none|radius|tangent`
- `r4/`: `flow_engines.py run in r4 --from=r2 --engines=multi --tol=3e-17 --only=6.35,6.4205,6.5,6.6,7.25,7.5 --jobs=3 --threads=2`, the six module solves that r2 left not converged, continued from their r2 states
- `r5/`: `flow_engines.py controls r5 --run`: the D 7 solves with mutate=field, edge and radius through the module, and
  multicheck unmutated and under radius and tangent
- `r6/`, `r7/`: `flow_period.py selftest [--mutate=...]` on the module-only build; `r6` is the build before its branch was
  rebased, `r7` the build that was pushed
