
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

## Part A, step 5: one full-size node at D 100 (written 2026-12-28 00:32 UTC, before the run)
Node = two field enclosures (X 1.02/SG 0.2 and X 1.2/SG 0.02, two processes), FFT section (own transform), float block (X', a_dag, a), b_N by the float product, c, d_N, certified a_dag and a, errors and FFT rounding bound, bQ, tails, defect of the centre.
Sizes: D 100, J 90, M 29, M2 158, Lm 216, N1 140, J0 90, centre c90_73r. Reference: blk_full3.json (4 h 43 min on 6 threads, 41.9 GiB at M2 167, Lm 225).
Forecast at 8 threads: enclosure 6-8 min (flint, 1 thread per process: the same at 16 threads); section 35-60 min (old 12862 s /3.8 at 6 threads, scaled to 8); float block + certified a_dag + a 10-15 min;
b_N float product + Gram test 5-10 min (old exact product 2532 s); c + d_N 15-20 min (old 41 + 842 s); errors, FFT rounding bound, bQ, tails, defect 5-10 min. Total 1.5 h (range 1-2.3 h); peak memory 30-40 GiB (below 45).
Result: a_dag, b_N, c, d_N equal blk_full3 float to 1e-9 relative or better (M2 differs, plan: -1.6e-10, +6e-14, -3.3e-7, -6e-12 absolute); the FFT rounding adds about 0.02 to certified a and b_N.
Stop: killed at 3 h with the part it was in. At 16 threads: section 25-40 min, total 1.1 h.

## Part B box tests (written 01:16 UTC 28 Dec, before the runs)
Two single-thread runs with `--Bg=1e9` (H_g, B = Bg times the node maximum on the ellipse rhog, auto), bars (item 1) and the D 100 R fallback (item 5, labeled), N 13, Ks 4-7:
- D 147.5-152.5 (partB/box150g.sh, J 75 M 17 as step4): about 25 min. Result forecast: closes at K 5, 6, 7; margins below step4's 21.3 / 58.9 / 40.0 by the factor 1/cos(pi d/26) of the sup step (3 to 8 with N 13), so about 3 to 20. Controls (inverse0, center) must still not close.
- D 100-103 (partB/box100g.sh, J 90 M 29 Jc 90 Mc 33, start c90_73r): about 45 min (nodes 2-4 min each). Result forecast: closes at K 6 or 7 only, margin 1 to 5 (the float64 R_NODE is the D 100 fallback 1.9e-16, not measured); K 4, 5 do not close. If the start lifts badly at node 0, the run stops with a Newton failure within 5 min.

## Score of the 01:16 box forecasts (01:55 UTC)
D 147.5-152.5 with --Bg=1e9, 13 nodes: **wrong**. It does not close (K 4-7, controls also open; rc 1): the sup step with B = 1e9 x node maximum at 13 nodes costs a factor 2.7-2.9 on c, d_N, d_H (c 0.1907 against 0.0691, d_N 1.088 against 0.400, d_H 1.502 against 0.527), since eps = 2 B rho^-d/(rho-1) needs d = 10 and cos(pi 10/26) = 0.36. I took the factor from the 41-node run (1.116-1.18), not from 13 nodes. The D 100-101 run (13 nodes, same setting) was killed at node 12 for the same reason; no result.
## Next (01:56 UTC): --Nsim=41 (sup step of 41 nodes, 13 nodes' maxima), Ks 5,6,7, no controls (they passed above)
- D 147.5-152.5 (partB/box150n.sh): about 25 min. Forecast: closes at K 5-7 with margin 1.5 to 15 (a factor 1.12-1.18 on c, d_N, d_H and b: Z about 0.88-0.92 at K 6).
- D 100-103 e in [1/103, 1/98]... actual ea = 1/101 (D 100-101), eb = 1/98 (partB/box100n.sh): about 40 min (nodes 3 min each under load). Forecast: closes at K 6 or 7 with margin 1 to 3, or not at all (Z close to 1: the D 100 certificate's Z is 0.763 with the exact inverse, and 1.12-1.18 on d alone gives 0.85-0.90); R_NODE from D 100 fallback.

## Pilot (02:15 UTC 28 Dec), t5's item 2
Four enclosures at X 1.2 SG 0.02 N 200 L 160 (far_box_pilot.py enclose): right end and top of the ellipse at rho 3 and rho 2.
Forecast: all four close (B has |denominator| >= mu Re omega, so the complex omega adds a factor 1.0003 at most; H and the scalars e, e1 are
about 1.2 times larger at the right end of rho 3 than at D 100). Time 8-12 min each, in parallel on 4 cores. Disc radius about 1.5e-4,
as at the real D 100 node (1.5e-4 at X 1.2). Not known: whether the cubic-through-4-states centre at the top has fields as small as a solved state's.

### Score of the 01:56 forecast, box150n (D 147.5-152.5, 02:07 UTC, rc 0)
Forecast: closes at K 5-7, margin 1.5-15, about 25 min. Result (partB/box150n/box150n.log): closes at K 5, 6 and 7, margin 49.8, 49.5, 47.8 (lam 1.83-1.85, Z 0.86),
wall time about 23 min. Wrong on the margin (3x the top of the forecast): the margin is radius 9.9e-15 over R 6.9e-16 with R_NODE and R_REST of D 100, not measured here.
Status: numerical evidence under H_g (Bg 1e9, rhog 10) with the 41-node sup step applied to 13 nodes (Nsim 41).

## 03:03 UTC 28 Dec: cheb_wide.py 17 14 (17 node solves over D 100-175, 14 processes, nice)
Forecast: each Newton 40-160 s single process (right end 36 s, left 157 s); batch done in about 5 min. Reads: coefficient norms |c_k| fall to the float64 floor (about 1e-13) by k about 8-12 if the centre is analytic well past rho 3.

## 03:12 UTC: dH_node.py at D 100, 137, 175 (e 1/98, 1/135, 1/173), 3 procs
Forecast: state solve 40-160 s, Fields + bound_high x3 + K Z2 about 3-10 min each.

## 03:14 UTC: dN_vs_M90.py (J 90, M2 41, Lm 216, N1 140; M 25..41), 10 threads
Forecast: section 15-30 min (1933 of 7269 columns), then 5 blocks (inverse n up to 3.6k) 2-4 min each. Reading: dN(M 29) = 0.3806 and dN(M 33) = 0.3524 would make block M the cause.

## 03:28 UTC: partE/dn/enc5.sh, five enclosures (D 100,115,130,150,175; N 200 L 160 X 1.02 SG 0.2), 1 thread each, nice
Forecast: 15 min each (886 s single thread at X 1.2), memory 0.4 GiB each; then dN at J 90 per D (see dN_D.py).

## 03:32 UTC: dN_vs_M90b.py (J 90, M2 49, Lm 216, N1 140; M 33..45), 10 threads
Forecast: section 20-25 min (M2 41 took 942 s at 10 threads; columns scale with M2), blocks 1-2 min each. Reading: dN(M 33) = 0.3522 again (M2 49 vs 41 changes it by < 1e-3), then dN(37), dN(41), dN(45) with 4+ harmonics between M and M2.

## 2026-12-28 03:34 stage_mem.py (d_N stage on random data, real shapes, M 29 then M 33, 10 threads)
Predicted: max RSS M 29 about 34-37 GiB (node8 measured 36.03 incl. 10.55 base; the stage arrays alone model 25 GB), M 33 about 1 GiB below M 29 (the matrix is the complement of the block and shrinks with M). Time per M: 10-25 min (Gram 2.9e13 flop, 1-4 Cholesky of 22884^2 real, eigvalsh of 11442 complex). Start after dN_vs_M90b ends (memory 41 GiB free now).

## 2026-12-28 03:53 dN_D.py at D 100, 115, 130, 150, 175 (J 90, M2 41, M 29 and 33, 4 threads each, run in two or three groups)
Predicted: D 100 float dN(M 29) 0.3806 +-0.002 (the 0.38057 of f90r, the M 33 centre changes the fields a little), dN(M 33) 0.3523 +-0.003. dN falls with D like dH (e smaller): D 175 about 0.30-0.36 at M 29. Per job 35-60 min at 4 threads (942 s at 10 threads for the section at M2 41), 8-10 GiB each. If dN rises with D instead, t5's worry holds and the table needs separate maxima.
