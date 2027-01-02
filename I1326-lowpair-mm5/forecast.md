# Forecasts

## F1: the slowest pair at solutions 16 to 30 (written 2027-01-01 19:41 UTC, before any solve)

From solver/newmath/low_pair_forecast.csv (five fits through solutions 6-12 and 15; lam = L - 2).

| solution | 16 | 18 | 20 | 22 | 25 | 30 |
|---|---|---|---|---|---|---|
| lam, mine | 0.0210 | 0.0125 | 0.0050 | -0.0012 | -0.0095 | -0.021 |
| lam, fits' range | 0.0207 to 0.0220 | 0.0118 to 0.0145 | 0.0038 to 0.0083 | -0.0033 to 0.0031 | -0.0128 to -0.0033 | -0.026 to -0.011 |
| frequency, mine | 1.0537 | 1.0505 | 1.048 | 1.045 | 1.042 | 1.039 |

- The sign changes between solutions 21 and 23, and lam goes on falling. No turn back by 30.
- The frequency is not a multiple of omega (omega is 7 to 9); it falls slowly toward 1.
- The task's -0.100 / +0.025 at solution 20 is tone 0 of mode_tones_forecast_20.csv, the front dot (true value lam = 0).
  Tone 1 there gives +0.087 (corrected) and +0.188 (averaged). I expect both to be far off (+0.005 by the fits).

## F1 score (2027-01-01 23:53 UTC, from solver/newmath/low_pair.csv)

| solution | 16 | 18 | 20 | 22 | 25 | 30 |
|---|---|---|---|---|---|---|
| lam, solved | 0.02089 | 0.01208 | 0.00435 | -0.00254 | -0.01164 | -0.02437 |
| frequency, solved | 1.0536 | 1.0503 | 1.0476 | 1.0454 | 1.0429 | 1.0400 |

All six lam are inside the fits' range.  The sign changes between 21 and 22 (hit), with no turn back by 30 (hit).  The
frequencies are within 0.001 of the forecast.

## F2: the runs of queue.sh (written 2027-01-01 19:57 UTC)

Three queues, one thread each, on the code of commit "solve a test-field pair in double-double".

- Queue 1 (k 30 A J265 M49, 30 B, 25 B): done in 75 min (about 21:15).
- Queue 2 (k 25 A, 22 A/B, 20 A/B): done in 80 min. Queue 3 (k 16 A/B, 15 B, 18 A/B): done in 45 min.
- Peak memory: 7 GB for k 30 A, 16 GB for the three together at most.
- Results: A and B agree to 2e-4 or better at every k; the zero root comes out below 1e-5; the lam of F1.

## F2 score (2027-01-01 20:52 UTC)

Missed.  Newton on the pencil does not converge at tj 0.7 from solution 22 or so on; stopped at 20:37.  Solution 16 A did
converge (0.020893, forecast 0.0210).  Cause: the radial scaling.  The secant method on the determinant at tj 1.0 converges in
8 factorizations of 22 s at solution 25, where Newton did not converge at all.

## F3: run.py r2 5 A B C (written 2027-01-01 20:52 UTC)

- 40 jobs, five at a time, one thread each: done in 100 min (about 22:30).  Peak memory below 16 GB together.
- lam falls through zero between solutions 22 and 23; about -0.025 at 30.  Already seen: 25 is -0.01165 (block M 49).
- A and B agree to 2e-4 or better; block M 49 and M 57 to 5e-5; the zero root below 1e-5.

## F3 score (2027-01-01 23:53 UTC)

- Time: missed.  The batch ended at 23:45, not 22:30.  Memory below 16 GB: hit.
- Sign change between 22 and 23: missed, it is between 21 and 22.  About -0.025 at 30: hit (-0.0244).
- A and B to 2e-4: missed at 30 (3.7e-4).  M 49 and M 57 to 5e-5: hit.  Zero root below 1e-5: missed (2.7e-5).

## F4: the winding count beyond the crossing (written 2027-01-01 21:25 UTC)

Root list of solution 23 at block (210, 33), then mode_field_dd.py walk on line 0.003, five processes, about 1.6 h after F3.
Forecast: the walk counts 22 - 1 = 21 growing pairs (42 rates mod 2 i omega), one fewer than solution 23 would have if
its slowest pair still grew.  The list shows the slowest pair at about -0.005.  Same run at solution 11 (control): 10 pairs.

## F4 score (2027-01-02 00:12 UTC)

- 44 rates right of 0.003, the list holds 44: 21 pairs, as forecast.  Time: missed, restarts took it to 00:11.
- The control is not solution 11 but the same walk against the list with one root removed: 44 against 43, exit 1.

## F5: a second walk, on line -0.02 (written 2027-01-02 00:12 UTC)

The walk on 0.003 leaves out a growing rate between 0 and 0.003.  On line -0.02 the walk counts 49: the 44, the slowest
pair, and the exact roots 0 and +- i omega.  About 30 min on six processes.

## F5 score (2027-01-02 00:54 UTC)

- 49 counted, the list holds 49: hit.  21 growing pairs.
- Time: missed, 2591 s (43 min), not 30.
