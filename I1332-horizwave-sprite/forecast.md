# Forecast (written 2026-12-28 ~13:20 UTC)
- run 4:64:1 with --full (replays of 10 specs + full-M replay): full run alone 37 s; replays ~ +100-200 s. Expect: "full" replay p1 equals p1_run to 1e-20; flat replay equals closed form m1*closed(n,w) to 1e-10; (a) within a few % of 1.213e-3.

# Bars and forecasts written before the batch (13:15 UTC)
- Bar for step 2: |P| within 5% and angle within 5 degrees of the run (the task's suggestion), for each replay (a) mean g, (b) mean + 2w component, full g.
- Forecast: (a) passes at D 4 (seen: 0.6%, 1.5 deg) and fails at D 10 and above where g has a sharp tau structure (seen at D 10: -36%, 12 deg); (b) = j<=1 does not rescue it (seen D 10: -37%); j<=2 does (seen D 10: 0.03%).
- Bar for step 3: split counts if both parts are computed without fitting and their complex sum is within 5% / 5 degrees of the run. Forecast: first-order Born in g fails (seen at D 4: |Born| = 5.5 x p1); the split by cone harmonic (m1 / rest) is exact by linearity, so it only tests whether the parts have the two behaviours the note guesses.
- Batch 1 (11 cases, 3 at a time, mb=8, groups a,h2,split): ~5-15 min each for sol 1/3/4 cheap cases.

# Scoring (13:50 UTC)
- Mb=16 replays fail the closure at sol 1 D 36 (-9%, 50 deg) and sol 3 D 20 (x160): forecast wrong, the wave is a small remainder that depends on harmonics beyond the 15th of m. Replays now run at Mb = M and close to 1e-10 or better.
- D 5: (a) 1.8%, 2.0 deg, as forecast. D 10: (a) -36%, h2 3e-4. D 20 (sol 1): (a) x8; D 36: x35; sol 3 D 20: x9; sol 4 D 28: x240. (b) is worse than (a) everywhere above D 10.
- Born (first order in g): |B|/p1 = 5.5 (D 4), 33 (sol 3 D 20), 44 (sol 1 D 36), 72 (sol 4 D 28): fails, as forecast.
- Split by cone harmonic: sol 4 D 28 (the dip): |P(m1)| = 5.2 p1 and |P(rest)| = 4.2 p1, angles -0.7 and +179 deg: the dip is a cancellation of the two parts.

# Forecasts for the long runs started after 14:00 (written 14:38 UTC, after their start; scored below when they end)
- sol 4 D 38.95 (m1only, 640 bits): forecast 25 min, A/p1 ~1.3, angle A to B ~ -135 deg (like D 34.1). Result: 21 min, A/p1 1.33, B/p1 0.555, angle -137. 
- sol 1 D 100 (m1only + profile, 520 bits, 48 points): forecast 30 min; B stays near 2.2e-5.
- sol 1 D 36 modes (k1..k9 + rest at 32 points, 7 replays): forecast 40 min; the harmonics 1 and 3 carry most of the wave.
- sol 7 D 34 (m1only, 640 bits, 72 points): forecast 40 to 60 min; a dip like solutions 3 to 5 would show as A and B within a factor 1.3 and 160 to 180 degrees apart.
- sol 3 D 10 (m1only): forecast 10 min; B/p1 about 0.1 like sol 1 D 10.
- sol 4 D 28 modes (k1,k3,k5,k7,k9,rest at 48 points, 7 replays, 320 bits), started 14:52: forecast 55 min; k1 and k3 of equal size and opposite angle (the dip), k5 under 20%.
- Score of 14:50: sol 1 D 36 modes took 20 min (forecast 40): k1 0.74, k3 0.78, k5 0.12 of p1; the third harmonic is as large as the first, not smaller. sol 3 D 10: 10 min, B/p1 0.07 (forecast 0.1: right to a factor 1.5).

# Final scoring (15:45 UTC)
- sol 7 D 34: 38 min (forecast 40 to 60): ok. A and B 2.0 and 1.18 of p1, 159 degrees apart: the dip pattern, but the sizes are within 1.7, not the forecast 1.3.
- sol 1 D 100 (m1only + profile): 72 min (forecast 30): wrong, the run alone is 12 min at 480 points but this one has 3143 steps at 520 bits. B = 1.92e-5, near 2.2e-5 as forecast (-13%).
- sol 4 D 28 modes: 41 min (forecast 55). k1 5.2 p1 and k3 3.8 p1, 172 degrees apart: as forecast. k5 is 0.61 p1, not under 0.2: wrong.
- Not forecast, and wrong in the draft: that the first harmonic of the cone data carries the wave. At D 36 and above the third harmonic is as large (0.78 against 0.74 of p1).
