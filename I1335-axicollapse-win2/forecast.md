# Forecasts (times from date -u)

## Step 3, round data at D 4 (written 2026-12-30 09:23 UTC, before any near-critical run)
Data: the pulse of arXiv:2404.15839 (eps = 0), rmax 5.5, nl 1.
- p* = 0.2402 +- 0.0005 (their value); 70 % sure my p* is inside that at 60 nodes per e-fold.
- echo period from the zeros of the central field: 3.445 within 1 % over two echoes: 60 % at first try.
- mass exponent from the central curvature maximum of subcritical runs: 0.374 +- 0.01: 70 %.
- time: each run 10-60 s, bisection to 1e-10 about 15 min on 7 processes; step done within 2 h.
- main risk: the radius gauge r = R is not theirs; near the threshold the node speed or the regrid may fail first.

## Step 4, slightly out-of-round data at D 4 (written 2026-12-30 09:31 UTC, before any run with eps != 0)
- the l = 2 part near the threshold at small eps: amplitude e^(kappa tau) with kappa = -0.0174 +- 0.02 and frequency
  0.537 +- 0.05 per tau (bars set now). 50 % both inside: the run covers tau of about 12, one period of the swing and
  a change of amplitude of only 20 %, so kappa is weakly determined.
- eps^2 = 0.75 family runs and reaches the threshold without the gauge failing: 60 %. l = 2 stays small (|f| < 0.3).
- p* moves by a few 0.001 from eps = 0 to eps^2 = 0.75, upward (their 0.2402 to 0.2535-0.2556): 75 %.
- time: nl 3 is 3.4 times a round run; one bisection about 40 min on 7 processes; step done by 13:00 UTC.

## Round points and deeper bisection (written 2026-12-30 13:22 UTC)
- 40 subcritical points, 4 processes: 20 min; bisection to width 1e-15, 3 processes: 45 min.
- with p* to 1e-15 the central field shows 8 zeros and Delta from the last three spacing ratios is within 1 % of 3.4454: 65 %.
- gamma within 0.374 +- 0.01 from the 40 points: 70 %.

## Round data at a finer ray grid (written 2026-12-30 13:52 UTC)
- per 90, bisection from [0.2395, 0.2402] to width 1e-11 on 4 processes: 60 min.
- p* within 2e-5 of the per-60 value 0.2398318 (70 %); Delta from extrema within 1 % (70 %).

## Scores (2026-12-30 14:47 UTC)
- step 3 (09:23): p* 0.23983 within 0.2402 +- 0.0005 HELD; echo within 1 % HELD (extrema, not zeros); gamma HELD; time HELD (about 2 h of work, outage apart).
- round points (13:22): 40 points in 21 min HELD; bisection to 1e-15 took 64 min MISSED (45); 8 zeros MISSED (7, and zeros alternate: extrema are used); gamma HELD.
- finer grid (13:52): p* within 2e-5 of per 60 MISSED (about 7e-5 lower).

## Step 4 against paper II's figures (written 2026-12-30 15:07 UTC, before reading any envelope of mine)
- Rule: for each extremum of solver/matter/data/axi_paper2_extrema.csv (eps = 1e-2, read by eye) with tau below the end of my run less 0.3,
  my eps^-1 e^(0.03 tau) envelope has its largest (smallest) value within tau +- 0.25 within 15 % of it.
- all of psi2 pass: 60 %. all of f2 pass: 60 %. recurrence fit kappa = -0.0174 +- 0.02 and omega = 0.537 +- 0.1: 40 %.

## Step 4 families at 40 nodes (written 2026-12-30 15:27 UTC)
- four one-process bisections to width about 1e-10: 110 min.
- p*(eps)/p*(0) within 0.3 % of paper II's 0.2406/0.2402, 0.2452/0.2402 (eps = 0.1, 0.5) 75 %; 0.2535..0.2556 over 0.2402 (eps = 0.75) 70 %.
- u*(eps) - u*(0) within 0.01 of paper II's +0.011, +0.048 (eps = 0.1, 0.5) 60 %.

## Deep eps^2 = 0.01 run for the decay rate (written 2026-12-30 17:01 UTC)
- per 60, local step, bisection to width about 5e-16 on 6 processes: 60 min; snapshots and fit: 20 min.
- shared extrema to tau 10 or more: 65 %.
- recurrence fit of psi2 over tau 2 to tau_end - 1: kappa = -0.0174 +- 0.02 and omega = 0.537 +- 0.1: 40 %; f2 the same: 30 %.

## Step 5 (written 2026-12-30 18:31 UTC, before any run at D below 4 with eps > 0)
Pass marks for small data (eps^2 = 0.01, per 60): over the fit windows with residual <= 0.03, kappa within 0.01 of
+0.0503 (D 3.9) and +0.1289 (D 3.8), omega within 0.02 of 0.808 and 1.119 (scalar_waves_rates.csv, wip/i1335-scalarw).
- D 3.9 passes: 70 %. D 3.8 passes: 75 % (the rate is larger against the fit's error). Time: 2 h for both.
- Large distortion (pulse eps = 0.75, shell eps = 0.75), to tau about 10: the size of psi2 against psi0 grows with tau
  faster than at D 4: 85 %. It levels off at a size within reach: 10 %. A second center forms within reach: 5 %. It
  passes 0.5 of the round part before the precision runs out: 15 %. Time: 3 h for 12 bisections.

## Scores (written 2026-12-30 21:28 UTC)
- Step 4 decay rate (deep eps^2 = 0.01 run at D 4): window 2 to 9.25 gave kappa -0.0253 (psi2) and -0.0302 (f2),
  omega 0.531: both inside the forecast's +-0.02 and +-0.1 (40 % and 30 %): held. Shared extrema to tau 10: held (10.25).
- Step 5 small data: D 3.9 passes (70 %) held; D 3.8 passes (75 %) held. Time 2 h: held (about 1.3 h).
- Step 5 large distortion: the 3 h for 12 bisections was far off. The outer radius 8, then 16, proved too small and
  cutoff 0.85 and 5 angular degrees wrong; those rounds are void (r10 to r17).

## Step 5 at 60 and 80 points (written 2026-12-30 22:12 UTC, before the runs)
Queue r19: 16 bisections of 32 rounds. Time: the first seven end within 2 h, all 16 by 02:00 UTC (60 %).
At D 3.9 and 3.8 the two resolutions agree on p* to 1e-3 (70 %). The threshold solution shows at least four shared
extrema in at most half of the families (50 %). The distortion passes half the round part before the runs stop being
resolved (25 %). Two centres (collapse off the axis centre, growing with tuning) (20 %).

## Scores for step 5 at large distortion (written 2026-12-31 03:32 UTC)
- Queue r19 (first seven within 2 h, all 16 by 02:00, 60 %): missed. Radius 32 was too small (r20), runs took 2 to
  10 minutes, and 14 bisections were analyzed by 03:30, most stopped short of their rounds.
- Two resolutions agree on p* to 1e-3 (70 %): held, 8 of 8, largest gap 1.5e-4. The distorted fields agree to a tenth
  in 5 of 8.
- At most half the families reach four shared extrema (50 %): held. Prolate D 3.8 does not; the others do.
- Distortion passes half the round part (25 %): did not happen; at most 0.19.
- Two centres (20 %): not seen; the program could not have shown them for certain.
- Larger distortion: psi2/psi0 grows faster below D 4 than at D 4 (85 %): held.
