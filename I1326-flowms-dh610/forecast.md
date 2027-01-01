# Forecast, stage 3 (written 2027-01-01 ~02:00 UTC, before the run)

Run: 14 accepted rows, finest grid each, cfl 2.5, rtol 1e-14, half period moved by +0.1 %, both engines; 3 jobs x 2 rayon
threads, machine load about 12 on 20 cores from other sessions (timings will be noisy).

- Every module period is within its row's stated error of the accepted period: 14 of 14 (the stated errors are 4e-11 to 7e-10;
  the time-step error at cfl 2.5 is far below them).
- Module minus own loop: below 1e-12 in 14 of 14, below 1e-13 in most. Reason: same equations and same step bound, and the
  steps differ only through the module's radius rounds (40 and 10 against 40 and 6). D 7 at cfl 5 measured +2.8e-13 (727 steps
  against 750).
- Newton steps: module 3 to 5 per row, own 2 to 4 full steps plus 3 to 6 same-matrix corrections.
- Seconds: module 1.5 to 2.2 times the own loop (D 7 at cfl 5, 6 threads: 81 s against 43 s). Total wall time about 1 h.
- Grids chosen again after the first solve: 0 to 2 of 14 rows (the files were left on their fitted grids).

# Forecast, stage 4 solve controls (written 2027-01-01 05:30 UTC, before the D 7 runs)

mutate=field and mutate=edge through the module move the D 7 period by more than 1e-9 (field: a source 1e-6 too large; edge: an
f64 domain edge). mutate=radius (radius 4 times too small, so effective cfl 10) either fails to solve or lands off the known
period: 60 % fails to solve or is off, 40 % the module's error test still refuses unstable steps and the period is right (then the
control is not caught by a solve and multicheck is its test).

# Scoring (written 2027-01-01 06:25 UTC, after the runs; the forecasts above are not changed)

Stage 3 (r2, with r4 for the rows that stopped at the module's floor; flow_engines.csv):

| forecast | outcome | score |
|---|---|---|
| 14 of 14 within the stated error | 14 of 14: module − accepted 1.6e-16 to 3.7e-13 in size, stated errors 3.6e-11 to 7.5e-10 (flow_engines.csv) | hit |
| module − own below 1e-12, below 1e-13 in most | 14 of 14 below 1e-16 in size (largest 8.9e-17) | hit, and tighter |
| module Newton steps 3 to 5 | 9 rows 3 to 5, D 6.4205 8; the four rows whose last run is a continuation (6.5, 6.6, 7.25, 7.5) show 1 to 2 there | partly missed |
| own loop 2 to 4 full steps plus 3 to 6 same-matrix | 2 to 3 full, 2 to 6 same-matrix | hit |
| module 1.5 to 2.2 times the own loop's seconds | 2.4 over the 14 rows (23 648 s against 9 845 s, module r2 against own); per row 1.2 to 4.1 | missed |
| total wall time about 1 h | r2 ended by 05:04 UTC, and the task started 01:43 UTC, so r2 took at most 3.4 h | missed |
| 0 to 2 rows regridded | 0 of 14: every module solve took one round | hit |
| (not forecast) module reports converged | 8 of 14 in r2. Six stopped not converged: five at a floor of 1.0e-17 to 2.1e-17 in its 2-norm correction against tol_dz 1e-17 (6.35, 6.4205, 6.5, 6.6, 7.5), and 7.25, which r4 converged | missed: the forecast did not consider the module's own stop rule |

Stage 4 solve controls (r5, cfl 2.5; r6 and r7, selftest at cfl 5):

| forecast | outcome | score |
|---|---|---|
| mutate=field moves the period by more than 1e-9 | not solved, 1.2e-5 from the known period | hit |
| mutate=edge moves the period by more than 1e-9 | not solved, 4.55e-7 | hit |
| mutate=radius: 60 % off or not solved, 40 % period right | at cfl 2.5 the period is right (2.2e-11 from the known one): the 40 % case, so multicheck is its test (exit 1); at cfl 5 the solve does not converge (selftest exit 1) | partly: the branch I gave 40 % |
