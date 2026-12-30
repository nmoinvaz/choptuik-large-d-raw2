# Forecast (written 2026-12-29 23:50 UTC, before the scans and tunes of step 1)

Rule (near_null_edge.py header, fixed before use): peaks of max_r(1-g) per complete swing of phi_r(0); plateau = two
consecutive ratios within 1 %; first later ratio outside [1/1.1, 1.1] decides, higher = collapse, lower = fade; fewer than
4 peaks or no plateau = no decision. Departure factor and plateau width are not changed after seeing real runs.

Stored data: solution 1 cone, scale family s1:c:1, p = (scale - 1). growth per swing exp(Delta/(2 gamma)) with
Delta = 2.38919, gamma(D 12) = 0.46140559 (hp/data/gamma_all.csv): 13.3 per swing, 177.3 per echo (two swings).

Step 1 predictions
1. p = 0 at N 640 (known: 5 zeros, black hole at u 0.7422): peaks equal to 1e-3 over three swings, then a jump up of
   ~36 %: side collapse. At N 320: collapse too (4 zeros stored).
2. The edge of the scale family on solution 1 by the rule: |p*| < 1e-5 on both N 320 and N 640 (the stored thresholds
   -9.5e-4 and -6.2e-4 are edges of a later collapse). Sign of p*: not predicted; the run at p = 0 collapses, so p* is
   on one side of 0 at a distance set by the program's own truncation error, which differs between N.
3. Edge of the tune after the bracket shrinks to 1e-9: runs reach 6 to 8 echoes on the tuned side at N 640 only if the
   program's error is below 1e-9 of the data; I expect the departure to stay inside 4 to 5 echoes (periods
   within 0.5 % of 2.38919: at most 3 to 4), because round-off of the grid (regrids) acts like noise of ~1e-8.
4. The number of periods grows by one per factor 13.3 of the bracket (one Delta per swing). Prediction: the slope of
   (periods) against log10(bracket) of the first tunes is within 30 % of 1/log10(13.3) = 0.89 per decade.
5. Runtime: 4 threads, N 640 run ~1 min near p = 0, up to ~3 min for tuned runs; scan of 24 points ~ 15 min;
   a tune from width 1e-3 to 1e-9 (~9 rounds of 4 runs) ~ 30 min. Memory 83 MB per process, 4 processes ~ 0.4 GB.

## Revision 2026-12-30 00:3x UTC, after the r1 scans
The first rule (two ratios within 1%, F 1.1) decided nothing outside |p| < 5e-6 (scan files r1/s1c1_*_scan, *_fine; kept as void for the rule).
Cause: a mode growing 13-fold per swing leaves no room for two flat ratios before a 10% departure. Revised: one ratio
within 2%, F 1.05 (F 1.03 to 1.1 gives the same edge to the grid, see `factors`). Planted tests and 5 mutations rerun: pass, 5 x exit 1.

## Forecast, tune of s1:c:1 (bracket -1e-4..1e-4, tol 1e-10, 2 procs per grid)
- p* of N 640 in (-1.25e-5, -5e-6); of N 320 in (-2.5e-5, -1e-5); both |p*| < 1e-5 NOT sure: N 320 may miss.
- time 30 min each grid; tuned run 4-5 echoes.

## Score of the r1 tunes (2026-12-30 00:45 UTC)
- N 640 edge -9.909463e-6 (j 4 fade / j 5 collapse): inside the predicted (-1.25e-5, -5e-6). Time 31 min (predicted 30). OK.
- N 320 edge -4.0487e-5 (j 3 fade / j 4 collapse): outside (-2.5e-5, -1e-5), |p| > 1e-5. Missed. Both are edges of the departure swing
  (F threshold), not zeros: the peaks of both sides end in a black hole at the same swing.
- Base cone with 16000 nodes at N 640 (r2/K16000_N640): peaks within 2% of the 4000-node ones at p = 0 (P4 0.07293 vs 0.07431). Not the cause.

## Forecast, tune of s1:c:1 at N 1280 (bracket -9.9091e-6 .. 5e-6, tol 1e-9, 4 procs), started 00:46 UTC
- one run takes 5.4 min (r2/p9909_N1280), a round of 4 runs the same; the bracket shrinks 5x per round: 7 rounds, about 40 min.
- the edge has one more swing than N 640 (6 peaks) and p* between -9.9e-6 and -3e-6.

## Score of the N 1280 tune (2026-12-30 02:00 UTC, stopped by me at bracket width 4e-11, the last 10 rounds did not narrow it)
- edge -2.6354e-6 +- 4e-11 (bracket), fade j 4 / collapse j 5, 5 peaks both sides (not 6). Predicted 6 peaks: missed. p* in (-9.9e-6, -3e-6): hit.
- runs at p = -2.6354e-6 are not monotone in p at 1e-9 (collapse at -2.63536e-6, fade at -2.63441e-6 .. -2.63540e-6, collapse at -2.63346e-6):
  the edge is a change of departure swing and the peak 5 of the fade side ~0.0515 lies at the 1.05 threshold of 0.0543.
- Edge sequence N 320, 640, 1280: -4.049e-5, -9.909e-6, -2.635e-6; ratios 4.09, 3.76 (N^-2 gives 4).

## Diagnosis of the early end, N 640, p = -9.9091e-6 (r3/var1, cl1; 8 + 4 runs)
- Predicted: if label spacing at the outer edge limits the swings, clustering the initial nodes toward R1 adds swings.
- Result: 5 swings in all four clustered runs (k = 1, 2, 3; 4001 and 8001 nodes) and in all eight variants (trig 1.1, eps 0.1/0.3,
  cfl 0.25, theta 0.1, dp 8). The label-spacing hypothesis is falsified. Leading candidate: discretization error seeds the growing
  mode (13.3 per swing); edge offset ~ N^-2, swings ~ log(1/error).

## Forecast, step 2 first scan: FIXED:s1:a:1:0.1, q in [-0.4, 0.4], 33 points, N 320 then N 640 (started 02:03 UTC)
- N 320 ~ 3 min, N 640 ~ 10 min. The data is cone + 0.1 of bump a, scaled by 1+q. Predict a single sign change of the
  first-departure side near q ~ -0.05..0.05 (the bump is 3.6 % of phi), with the edge in the same bin on both grids.
