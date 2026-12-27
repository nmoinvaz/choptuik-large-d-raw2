
## step 2, piece run at D 100 (written 2026-12-27 16:20 UTC)
far_box_fft.py piece, J 11 (pieces of 12 powers and 1 power, then omega), M2 158, Lm 216, N1 140, one thread, FFT only.
Forecast time: 600 s (range 400-1200: 30 products of 96 columns take 1.3 s each by chunk96.json, scaled to 948 columns is 13 s, 3 pieces of products plus kernel transforms about 30 s and elementwise work).
Forecast result: per-column rounding e_col about 8e-13 (est_D100_fft.json 7.98e-13), added to a and b_N about 0.012 (range 0.005-0.05).

## step 3/4 data, centres at M 33 J 90 for D 115, 130, 150 (written 2026-12-27 16:30 UTC)
far_box_plan.py chain from out-farblock/c90_73r_90_100.npz, one process. Forecast time 9 min (3 solves of 135 s per chain33.log of the plan's run, plus a lift from M 73).
Forecast result: |R| below 2e-15 at each, Delta 1.7321 at D 115, 1.7222 at D 130, 1.7119 at D 150 (chain33.log of I89-boxplan-sprite).

### score, step 2 piece run (read 2026-12-27 16:28 UTC)
Time: forecast 600 s (400-1200), measured 393 s (inside, below the middle). Result: forecast e_col about 8e-13 and 0.012 added; measured max e_col 5.5e-13 and 0.0081 added (inside 0.005-0.05).
The measured number covers the first J 11 powers of columns and extends to the other columns by the largest per-column bound: an extrapolation in the powers.

## step 2b, piece run with the own transform (written 2026-12-27 16:40 UTC)
Run: far_box_fft.py piece, D 100 fields, J 11, M2 158, Lm 216, N1 140, J0 90, one thread, own transform (P 288, Q 594, radices 8,6,6 and its plan).
Forecast: time 900 s (500 to 1500; the earlier run with numpy's transform took 393 s and the chunk is 3.3 times slower); e_col max 1.5e-12 (the earlier 5.5e-13 times the eps ratio 2.7);
adds to a and b_N 0.022 (0.0081 times 2.7), below the bar 0.05.

## centre chain D 115, 130, 150 at M 33 J 90 (forecast written 16:25 UTC, scored 17:00 UTC)
Forecast: 9 min in all, |R| below 2e-15, Delta 1.7321 (D 115), 1.7222 (D 130), 1.7119 (D 150).
Measured (states/chain.log, rc line 16:42 UTC): 380 + 340 + 307 s = 17 min in all (time forecast missed by a factor 1.9: the three solves ran beside the piece and check jobs, 3 to 4 processes on the machine), |R| 1.7e-15, 1.1e-15, 8.6e-16 (met), Delta 1.7321123, 1.7221252, 1.7118670 (met to 4 digits).

## own-transform piece, scored 17:01 UTC (run on the code before the kappa factor and overflow assert)
Forecast (16:40): 900 s (500-1500), e_col max 1.5e-12, adds 0.022. Measured (step2b/piece_own_pre_kappa.json): t_fft 1020 s, e_col max 1.39e-12, adds 0.0206 (logged norms). All three met.

## rerun on the committed code (written 17:02 UTC, before the run)
step2b/piece.sh and check2.sh on the final far_box_fft.py. Forecast: piece 1050 s (700-1500), e_col max 1.4e-12, adds (logged norms) 0.021; check base rc 0, four mutations rc 1 each (check about 6 min, mutations about 5 min each).

## step 4 acceptance run (far_box_close.py box --controls=1), written 17:10 UTC, before the run
Box D 147.5 to 152.5, N 13, J 75 M 17 Jc 75 Mc 21, Ks 4,5,6,7, controls inverse0 and center in the same process. Forecast: wall time 25 min (10-50); K 4 does not close; K 5 closes with margin 10-25 and K 6 with margin 40-90
(the earlier run's R, now times (1 + Z) on the dropped terms and divided by the factor of the box lemma); all controls fail to close; exit code 0.

### step 4 acceptance run: scored 17:34 UTC
Forecast: 25 min; K 4 no; K 5 margin 10-25; K 6 40-90; controls fail; exit 0. Measured: 17:10 to 17:34 = 24 min, exit 0; K 4 margin 0.012 (no); K 5 21.3; K 6 58.9; K 7 40.0; inverse0 and center (all K) fail; all met.
Next: mutation runs of the box command, launched 17:34 UTC: nofactor (planted checks first, exits at once, forecast rc 1 in 1 min), inverse0 (K 1, forecast 24 min, rc 1, no close) and center (K 5, Kc 1, forecast 24 min, rc 1, margin below 1e-15). Two processes in parallel.
Scored 17:46 UTC: nofactor rc 1 in under 1 min (planted lemma checks fail) as forecast; inverse0 rc 1 and center rc 1 at 17:45, 11 min after launch (forecast 24 min, because two jobs ran and nodes cost 21 s each, not 38 s); both exit by "closes for K = []", no exception.
