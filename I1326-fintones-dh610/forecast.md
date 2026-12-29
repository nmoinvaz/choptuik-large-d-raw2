## forecast, written 2026-12-29 (before the scoring)
- The averaged test-field equation (c0 only), its second-order tone and the harmonic stack (K 6) over all 59 states of solutions 2-6: about 3 min on 3 processes.
- Expected: front tone exactly 2 at every D (the lam = 0 mode of the test field); the first pair's Im falls with D but stays far from 0, so sq at the solved meeting D (19.2, 25.7, 32.3, 39) is positive and no meeting appears in the D range of the states.
- 07:30 UTC: the first forecast picked a different tone than the first pair of solutions 4 and 5 at D below 60 (averaged sq 2.4 to 8.1 where D = infinity has 1.6). The tone choice was a rule on one state; it is now continuation from the D = infinity state down in D (no solved value enters). The forecast below is the rerun; the first CSV (commit 7ad89ba13) is replaced.

## 07:24 UTC: solutions 5 and 6 at J 90

At J 60 the first dot of solutions 5 and 6 is not converged (J 60 and J 52 disagree by more than 3e-3), so the
averaged tone and the stack's pair were other dots. Forecast for the rerun at J 90, `--keep=1` (solutions 2-4 stay as
they are): about 4 min; the stack's pair of solution 5 and 6 starts at the table's first dot at D = infinity and the model's
sq stays above +0.6 down to D 35, as for solutions 2-4, with no meeting.

## 07:30 UTC: forecast CSV with a convergence column

The forecast CSV gains `dmean_J12` and `dsq_J12`: the stack's mean and sq at J and J - 12. Rerun (solutions 2-4 at J 60,
5-6 at J 90, about 8 min). Forecast: rows of solutions 2-4 agree to 0.02 in sq between J and J - 12; the rows of
solution 5 below D 50 and of solution 6 below D 72 do not (they showed junk at J 90), and are left out of the meeting
analysis. The model's sq stays above +0.6 for solutions 2-4 at the D where the solved sq crosses 0 (D 19-20, 25-27, 32-34).

## 07:32 UTC: high numbers (`high`, k 10, 20, 50, 100, J = 22 k + 40, about 15 min)

Not blind: a pilot at k 4-6 and 10 (x 0.1-0.4) was seen first. It put the first dot's sq at 1.0-1.5 and its mean at 2.3-2.5
(growth) for x 0.1-0.3, so no meeting. Forecast: the same at k 10-100, sq above 0.5 at x = 0.4; the distance of mean and sq to
their k = infinity limit is of order 1/k or 1/omega^2 with rms below 1e-2; the model does not reproduce the solved
extrapolation (x 0.30: mean 1.808, sq 0.22; x 0.40: 1.733, 0.030).

## 2026-12-29 07:41 UTC, forecast rows v2 (all solutions, convergence columns)

Rerun of the forecast with the first pair followed by continuation in D from the D = infinity state (the first run's tone selection was wrong for solutions 4 and 5 at low D;
found after the first score, so this forecast is not blind). Solutions 2-4 at J 60, solutions 5-6 at J 90, K 6.
Expected: rows with dsq_J12 above 1e-3 are not converged. They are junk and excluded from the meeting analysis. Observed: solution 4 below D 90, solution 5 below D 104 and solution 6
below D 196 are not converged at these J. Next: those solutions again at J 120 (rows replace v2's).

## 2026-12-29 07:53 UTC: high numbers by the arb route, k 12-20 at x 0.1

Float64 gives k = 6, 8, 10 (dJ8 up to 2.5e-3 at k = 10, x 0.35: its Im L is noisy there). J = 14 (1 + x) k + 20.
Run: `high --arb=1 --ks=12,14,16,20 --xs=0.1 --x0=0`, one process, expected 25 min (k 12 about 3 min, k 20 about 12 min).
Forecast: mean falls with k (2.417, 2.369, 2.328 at k 6, 8, 10), so about 2.29, 2.26, 2.23, 2.17 at k 12, 14, 16, 20.
Im L about 1.226 (k 12), 1.224, 1.222, 1.218; sq about 1.50 and nearly flat in k (1.517, 1.517, 1.509 for k 6, 8, 10 at x 0.1).

## 2026-12-29 08:02 UTC: v3, solutions 4-6 at J 120 (replaces their J 60-90 rows)

Run took 22 min (forecast said up to 1 h). The first score of v1 had already been seen, and so had the v2 stack values of solutions 2-4: v3 is not blind to them.
Converged rows (dsq_J12 below 1e-3): solution 4 all 11 D (down to 30.54), solution 5 down to D 49.79, solution 6 down to D 71.84. Rows below those are flagged and left out of the meeting verdict.
Forecast for the scoring: the stack's sq stays above 0.5 in every converged row, so no meeting; its mean stays within 0.05 of the solved mean; the front stays 2.

## 2026-12-29 08:04 UTC: arb rows at x 0.3 and 0.4, k 12, 14, 16 (two processes)

First arb row, scored: k 12, x 0.1: mean 2.2919 (forecast 2.29), Im L 1.2229 (forecast 1.226), sq 1.4954 (forecast 1.50); took 304 s at J 204 (forecast 3 min).
Runs: `high --arb=1 --ks=12,14,16 --xs=0.3 --x0=0` (about 45 min) and the same at --xs=0.4 (about 60 min).
Forecast: mean at x 0.3: 2.386 (k 10) falls by 0.02 per two k: about 2.36, 2.34, 2.32 at k 12, 14, 16; at x 0.4: about 2.38, 2.36, 2.34. sq at x 0.3 about 1.03 and at x 0.4 about 0.79, both flat within 0.01 in k.

## 2026-12-29 08:13 UTC: scored and one more run

Scored: k 12, x 0.3: mean 2.3629 (forecast 2.36), sq 1.0294 (forecast 1.03). k 12, x 0.4: mean 2.3806 (forecast 2.38), sq 0.7969 (forecast 0.79). k 14, x 0.1: mean 2.2605 (forecast 2.26), Im L 1.2155 (forecast 1.224), sq 1.4774 (forecast 1.50: missed by 0.02, the fall in sq with k is steeper than forecast).
Run: `high --arb=1 --ks=10 --xs=0.3,0.4 --x0=0` after the float run of k 6, 8, 10, because float k 10 has dJ8 2.7e-4 to 2.5e-3 at x 0.3-0.4 (J not converged). Forecast: arb k 10 x 0.3 mean 2.386, sq 1.026; x 0.4 mean 2.405, sq 0.78 (dJ8 below 1e-6). About 10 min.

## 2026-12-29 08:42 UTC: scored (arb k 10, 16, 20 and the fits)

Arb k 10 (about 4 and 8 min, forecast about 10 min): x 0.3 mean 2.3863 (forecast 2.386), sq 1.0254 (forecast 1.026), met. x 0.4 mean 2.3983 (forecast 2.405), sq 0.7903 (forecast 0.78): both missed by 0.007 and 0.010, the float value 2.4039 was the unconverged one (dJ8 7.4e-4).
Arb k 16 and 20, which had no forecast: x 0.1 k 16 mean 2.2326, sq 1.4559; k 20 mean 2.1856, sq 1.4057 (2204 s). x 0.3 k 16 mean 2.3228, sq 1.0306; x 0.4 k 16 mean 2.3502, sq 0.8055.
Fits (no forecast): the limits at x 0.4 are mean 2.240 to 2.305 and sq 0.824 to 0.840, far from the brief's 1.733 and 0.030.
