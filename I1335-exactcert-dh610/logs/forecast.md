# Forecast, I1335 exactcert

## 2026-12-30 15:46 UTC: one window at the production size, D 4

Run: `cone_cert_series.py --D=4 --n=350 --K=54 --cut=12 --prec=256`, one process, `nice -n 10`.

| Quantity | Prediction |
|---|---|
| Sweep time | 1500 s (n 160, K 30 took 42 s; scaled by (350/160)^2.5 x (54/30)^2) |
| Enclosure time | 150 s |
| Peak memory | 3 GB, 1 process |
| Residual bound | above 1e-10, since the data are cut at degree 12 and the enclosure is pessimistic by the lemma amplification |

## 2026-12-30 16:16 UTC: one window at D 3.46, same size

Run: `cone_cert_series.py --D=3.46 --n=350 --K=54 --cut=12`, one process. Predicted: sweep 800 s, enclosure 120 s, memory 0.6 GB (from the D 4 run
above), residual bound below 1e-6 (n 160, K 30 gave 1e-3; the decay per degree is about 0.57 times the D 4 rate).

## Scoring

| Run | Quantity | Predicted | Measured |
|---|---|---|---|
| D 4, n 350, K 54 | sweep | 1500 s | 766 s |
| D 4, n 350, K 54 | enclosure | 150 s | 114 s |
| D 4, n 350, K 54 | peak memory | 3 GB | 0.58 GB |
| D 4, n 350, K 54 | residual bound | above 1e-10 | 2.0e-42 (q), 1.3e-42 (W) |
| D 3.46, n 350, K 54 | sweep | 800 s | 729 s |
| D 3.46, n 350, K 54 | enclosure | 120 s | 87 s |
| D 3.46, n 350, K 54 | peak memory | 0.6 GB | 0.80 GB |
| D 3.46, n 350, K 54 | residual bound | below 1e-6 | 2.8e-26 (q), 9.5e-27 (W) |

## 2026-12-30 17:05 UTC: second part, forecast of the whole by Hernanz's method (D 4)

Measured first (synthetic 802 x 802 float64 matrices, numpy 2.5.4, scipy-openblas 0.3.34.106 Haswell kernels, i7-12700): one
product 18.5 ms on 1 thread (55 GFLOP/s), 6.0 ms on 4 threads. Signed and absolute-value products cost the same.

One substep (order-36 Taylor recurrence, B of order 20): about 580 signed products for the coefficients, about 400 absolute
products for the defect, 40 for the model bound, about 1000 products in all, 18.5 s on one thread. 560 substeps (70 windows x 8):
10 400 s, so 0.3 h on 12 threads when done as 12 single-thread processes (one per window group). Memory per process: 37 matrices of
5 MB twice (values and bounds) plus the B coefficients, 0.6 GB.

| Part | One process | 12 processes | Basis |
|---|---|---|---|
| Candidate, parallel pass per level (352, 54) | 766 s x 70 = 14.9 h | 1.3 h | stage-3 sweep time; windows start from the previous level's nodes |
| Candidate, all five levels and 3 corrections | 40 h | 3.5 h | levels cost 0.1, 0.2, 0.35, 0.6, 1 of the top one |
| Verification of 70 windows | 114 s x 70 = 2.2 h | 0.2 h | stage-3 enclosure time |
| Generator B per window | 30 s x 70 | 0.05 h | about 8000 matrix products of size 400 |
| Linear pass, 560 substeps | 2.9 h | 0.3 h | the timing above |
| Majorants, tubes, assembly | 1 to 2 h | | step functions in numpy |

Predicted wall time of the numerical runs at D 4: 5 h. Largest single run: the top-level candidate pass, 1.3 h on 12 processes.
Nothing is above the 15 h limit. Writing the code is the larger cost.

## 2026-12-30 17:12 UTC: D 4 candidate levels 2-5 (chain r2/levels_D4.sh)

Level 1 (96, 14, 192 bit) took 5 passes of 110-165 s on 12 processes and floored at max\|R\| 1.4e-16 with T = 1.05750456563746331 (r2/L1.log).
Predictions, wall time with 12 processes (35 groups = 3 rounds of 2 windows; per window 27, 125, 392, 766 s at the levels 2 to 5):

| Level | passes | per pass | total | peak memory x processes |
|---|---|---|---|---|
| (160, 24) | up to 5 | 3 min | 15 min | 0.2 GB x 12 |
| (224, 34) | up to 4 | 13 min | 50 min | 0.4 GB x 12 |
| (288, 44) | up to 3 | 40 min | 2.0 h | 0.6 GB x 12 |
| (352, 54) with enclosure | up to 3 | 90 min | 4.5 h | 0.9 GB x 12 |

Total at most 7.5 h, less if a level hits its floor early. Final max\|R\| at (352, 54): 3e-30 (Hernanz's closing defect 3.3e-30), residual per window from enclosure at most 3e-29.

Correction 17:20 UTC: levels 3 to 5 run on 9 processes (r2/levels_D4b.sh), to leave 3 of the 12 for development; 35 groups on 9 processes are 4 rounds, not 3. Predicted wall time: level 3 1.1 h, level 4 2.6 h, level 5 5.9 h (3 passes, each with the enclosure), so the candidate and the verification of all windows end near 2026-12-31 04:00 UTC. Machine load average 24 at 17:11 (other tasks), which may stretch these.

Correction 17:30 UTC: the last level is (288, 44) at 256 bits with the enclosure of every window, not (352, 54). The closing test needs about 1.6e-22 (his constants), the series error at degree 288 is about exp(-288 * 0.22) = 5e-28, and Hernanz's own residual was 2.9e-29 at (352, 54), six orders below the need. r2/levels_D4c.sh replaces levels_D4b.sh. Predicted wall time on 9 processes: level 3 1.1 h; level 4 up to 3 passes of 4 rounds x 2 windows x (392 + 60 s) = 1.0 h each, 3.0 h. The chain ends near 2026-12-30 22:30 UTC if the machine's load allows. Peak memory 0.7 GB x 9. Predicted final max\|R\| about 1e-27 to 1e-28 and the window residual from the enclosure below 1e-26.

## 2026-12-30 17:24 UTC — linear pass at n_c = 400, D 4 (after timing one substep)

Measured on dh610 with 12 candidate processes running beside it (1 BLAS thread, OpenBLAS 0.3.34 Haswell):

| item | measured | note |
| --- | --- | --- |
| A_0, A_1, A_2 at degree 400 in arb, rounded | 49 s once | saved, shared by all workers |
| one B(σ) at degree 400 (Chebyshev coefficient space) | 1.2 s | 21 Chebyshev times per window |
| one substep, order 36, 21 time orders, 802 x 802 | 50 s | about 756 products, 66 ms each under load |

Prediction for the whole D 4 linear pass: 70 windows x 8 substeps = 560 substeps. The rounding bound runs the same recurrence on
absolute values, so each substep costs twice: 560 x 100 s = 15.5 h of processor time, 1.7 h on 9 processes
(about 1 h if the machine is idler). B(σ): 70 x 21 x 1.2 s = 30 min of processor time. Composition by (56)-(57): 35 groups,
two compositions of 802 x 802 products per window, minutes. Memory per worker: 36 Taylor matrices of 802 x 802 x 8 B = 0.19 GB for
the values and the same for the bound, so 0.5 GB x 9 workers. This is the earlier 1260 h forecast divided by 80.

## 2026-12-30 17:55 UTC — D 3.46 candidate chain and majorant module

D 3.46 level 1 (96, 14, 192 bits, 6 iterations, 3 processes) started 17:42 UTC from the stored solution (residual 1.6e-13).
After it: levels 2 to 4 as at D 4 (160/24, 224/34, 288/44; the last at 256 bits), 3 processes until the D 4 chain ends at about
22:30 UTC, then 9. Prediction: level 1 ends about 18:10 UTC at the 1e-16 floor, level 2 about 19:00, level 3 about 23:30
(3 processes, 35 groups = 12 rounds of 125 s x 2 windows), level 4 the next morning at 6 h on 9 processes. T and the floors are not
predicted: this D has no earlier solution except the stored one. Whether (288, 44) is enough at D 3.46 depends on S and K2, which the
majorant measures. Decision point: if the level-4 window residual is above 1e-24, stop raising the degree and report.

Majorant module (cone_cert_majorant.py): the coefficient profiles of one window take 4 s; the sample test against DN(x)v for 8
families takes 30 s; the full step over the 70 windows (tubes not included) is predicted at 5 min per window on one process.

## Scoring so far (2026-12-30 19:14 UTC)

| prediction | predicted | measured | note |
| --- | --- | --- | --- |
| D 4 level 1 (96, 14) pass | 3 min | 156-166 s | 5 passes, floor 1.4e-16 |
| D 4 level 2 (160, 24) pass | 3 min | 577-707 s | machine load average 14-24 |
| D 4 level 3 (224, 34) pass | 13 min | 2341-2476 s | 3.2 x over; load, 9 processes |
| D 4 level 3 floor | none given | 5.8e-19 (cut by 3.04 at iteration 1) | T agrees with Hernanz's interval start to 17 digits |
| one linear substep | 100 s | 50-70 s | 802 x 802, order 36 |
| one window, dev (n 96), 1 process | 1.1 h | 592 s | 70 windows: 11.5 CPU-h |
| D 3.46 level 1 (96, 14) | 27 min | 27 min | floor 9.8e-14, three orders above D 4's |
| majorant, one window, growth | none | 1e12 per window | see EXISTENCE_CONE.md |

## 2026-12-30 19:28 UTC — revision of the D 4 level 4 end

First group of level 4 (288, 44, 256 bits) took 1464 s, so a pass is 4 rounds x 1500 s = 1.7 h; 3 passes (the last with the
enclosure of all windows, about +10%) end near 2026-12-31 00:45 UTC. The 70-window linear pass (11.5 CPU-h, 9 processes, about 1.5 h
under the present load) then ends near 02:30 UTC, and the closing quantities a few minutes later. All below the 15 h limit of one run.

## 2026-12-30 23:00 UTC — D 4 candidate stalled at 2.4e-19; the chord's block was too short

Level 4 (288, 44) ended at its floor: max|R| 5.8e-19 (iteration 0) then 2.44e-19 (iteration 1, cut by 2.39). The residuals by
coefficient (computed from the 70 window files, scratchpad resid.py) sit at the edge of the float64 Jacobian block: the largest
is q coefficient 80 (2.4e-19), and coefficients 0 to 79 carry 1e-20 to 1e-21. Cause: the chord's monodromies have degree
nJ = 80, so mode 80 is corrected without its coupling to modes above it. The earlier levels' floors (1.4e-16, 1.8e-18, 5.8e-19) are the same
effect at the decaying size of coefficient 80. Test needs about 1.6e-22; the closing test cannot pass at 2.4e-19.

Change: monodromies at nJ = 140 (`cone_cert_orbit.py jac --nJ=140`, started 22:56 UTC, one process), then one chord step from the
stored state state_D4_L4.pkl with the residuals of its last pass (no new pass for the step), then new passes at (288, 44). Prediction: the
step cuts max|R| by at least 10 (the Jacobian error falls like the coefficient size at 140, about e^-30 of that at 0, so
max|R| should reach 1e-22 or less in two to three passes); the passes cost 1.9 h each at 9 processes. Decision point: if two
passes at nJ = 140 cut max|R| by less than 10 each, stop and write that the candidate does not reach the needed residual.

## 2026-12-30 23:30 UTC — D 3.46 chain, same fix

D 3.46 level 3 (224, 34) ended at its floor 3.46e-17 (cut by 4.14), the same nJ = 80 limit as at D 4. levels_D346c.sh builds the
monodromies at nJ = 140 (3 min), then runs level 3 again from state_D346_L3.pkl on 3 processes: iteration 0 is a pass of 1.7 h at
3 processes (35 groups, 12 rounds, 500 s each), then steps. Prediction: max|R| after the first step below 1e-20 if the D 4 run at
nJ = 140 does the same (that run's iteration 1 arrives about 01:00 UTC). If it does not, this run is stopped at its iteration 1.
No level 4 at D 3.46 before the D 4 test passes; its processes are then needed for the D 4 linear pass.

## 2026-12-31 00:58 UTC — D 4: the nJ = 140 step cut max|R| only 4.3-fold; the Jacobian sat at the wrong orbit

Run L5 (monodromies at nJ = 140, from the stored residuals of L4): iteration 1 max|R| 5.67e-20 (cut by 4.31, rule: stop). The
residual is now in coefficients 0 to 30 (1e-20 to 1e-23), not at 80, so the block length was not the main cause. Planted test
in float64 (scratchpad planted.py: perturb the 35 nodes by 1e-6, one chord step with the same Jacobian and the same solve):
max|R| 4.0e-5 → 5.2e-13, a cut of 8e7 at the float64 floor of the Lawson-RK4 flow (4e-13). So the machinery works when the Jacobian is
taken at the orbit it is applied to. The monodromies of jac_D4_n140.npz are taken at the stored float64 orbit (n 80), whose own closing
defect is 3.4e-7, so the chord's contraction is about 1/4 once R is below the Jacobian's own error. Change: `cone_cert_orbit.py jacst`
takes the monodromies at the nodes of the latest state (154 s). Run L6 from state_D4_L5.pkl (max|R| 5.67e-20) with its stored residuals.
Prediction: the step cuts max|R| below 1e-26 if the float64 flow's own error (4e-13 relative in the Jacobian) is all that limits it
(5.7e-20 x 1e-8 to 1e-12); then a pass of 1.8 h at 9 processes confirms it. If the cut is below 10 again, the cause is something else: stop and
compare the Jacobian's columns against a difference of two passes. The chain ends in 2 passes (3.6 h), so the linear pass starts near 05:00 UTC.

## 2026-12-31 01:00 UTC — D 3.46 restarted with monodromies at the state

levels_D346c.sh (monodromies at the stored n 80 orbit) stopped at 01:00 UTC, 1.5 h into its first pass (that pass's residuals
were not saved). levels_D346d.sh: `jacst` at state_D346_L3.pkl (4 min), then level 3 (224, 34) on 3 processes; the first pass 1.7 h, ends about
02:50 UTC, and its residuals are now saved beside the state (`.R`). Prediction: iteration 1 cuts max|R| from 3.5e-17 by 1e4 or more if the D 4
L6 step does the same; otherwise stopped at iteration 1.

## 2026-12-31 02:56 UTC — D 4 candidate reached, linear pass starts

L6 iteration 1: max|R| 5.67e-20 → 6.94e-28 (cut by 8.2e7), T = 1.05750456563746331380831011360608324270, inside Hernanz's
[1.05750456563746331, ...32]. The run was stopped there so that win_D4c (the 70 windows of that pass, enclosed) is not overwritten
by a further pass: needed 1.6e-22 with his constants, the closing defect of his proof is 3.3e-30. Prediction for the D 4 linear pass
(cone_cert_linear.py orbit, 70 windows, 9 processes, 3 more of the 12 are D 3.46): 2 x 560 substeps of 30 s to 70 s: 9 to 11 CPU-h, 1.1 to
1.5 h wall, 0.5 GB x 9. Then `closing` (minutes). Prediction for the closing numbers: top eigenvalue of J U about 100.15 (his mu_1 in
[100.1487, 100.1582]); monodromy of norm about e^29 = 4e12, so entries up to 1e12 and a rounding allowance of order 1e12 x 1e-13 = 0.1
relative to O(1) neutral directions, which may leave Z1 above 1; the decision point is the printed Z1: if it exceeds 1 I report
it and the entrywise-rounding cause, and do not start D 3.46's linear pass.

## 2026-12-31 04:36 UTC — D 4 linear pass done; the window residual needs the last level

Scoring of the 02:56 prediction: the linear pass took 5016 s on 9 processes (436 s to 722 s a window; predicted 1.1 to 1.5 h wall: 1.4 h).
Closing: top eigenvalue of J U(G,0) = 100.15347 (his mu_1 in [100.1487, 100.1582]: inside), cond M 1.7e4, ||A||_1 113, max|I - AM| 3.2e-13,
Z1 linear part 2.1e-6 (predicted: possibly above 1; it is not). T and Delta from the 70 windows (`cone_cert_orbit.py delta`): both inside
the published intervals; Delta differs from hp/data/delta_all.csv's D 4 row by 3.1e-26.

Prediction missed: the 17:30 forecast gave the windows' enclosed residual as "below 1e-26" at (288, 44). The stored `rep` of win_D4c has
r_q + r_W = 1e-12 (the order-K term 1e-19 and the lemma remainder 5.1e-13), against 3e-42 at (350, 54) in stage 3. The node residuals
(max|R| 6.9e-28) are the series' own mismatches and do not contain that remainder, so the rigorous epsilon of the closing test at
(288, 44) is 1e-12, above the 1.6e-22 needed. The remaining level is (352, 54) at 256 bits, a pass only (`--iters=0`, windows to
r2/win_D4d) from state_D4_L6.pkl. Cost: stage 3's window took 12 + 766 + 114 s; a group is 2 windows, 35 groups = 17.5 CPU-h; on 7 processes
(12 minus 3 for D 3.46 and 2 for the orbit controls) with load average 22: 2.5 h to 3.5 h wall, ends 07:10 to 08:10 UTC. Peak memory 1.2 GB x 7.
Prediction: max|R| of that pass 1e-27 to 1e-25 (the coefficients 289 to 352 start at zero in the state and pick up the flow's residual there),
enclosed window residual below 1e-40. If max|R| is above 1.6e-22 x 0.1 the closing test with measured constants fails and I report that.

## 2026-12-31 05:55 UTC — D 4 last level slower than predicted; D 3.46 stops at (224, 34)

Scoring: the first group of the (352, 54) pass took 4483 s on 7 processes at load 18 to 30 (predicted 30 to 45 min a group: 2.5x
too short). 35 groups on 7 processes are 5 rounds: the pass ends about 10:50 UTC (not 07:10 to 08:10), 6.3 h wall, inside the 15 h limit.
D 3.46 level 3 (224, 34, 192) with monodromies at the state: iteration 0 max|R| 3.458e-17 (pass 7667 s), step, iteration 1 max|R|
1.605e-25 (pass 8307 s): cut by 2.2e8 (predicted 1e4 or more). I stopped the third pass (no windows are saved without --final). D 3.46's
last level is this one: the state of iteration 1 gets one pass with --final (enclosure of all 70 windows) on 5 processes (12 minus 7):
(224, 34) took 8307 s on 3 processes without enclosure; the enclosure adds about 15%, so 8307 x 3/5 x 1.15 = 1.6 h wall if the load stays,
ends near 07:40 UTC. No D 3.46 level 4: a pass at (288, 44) on 3 to 5 processes is 6 h, then 12 h at (352, 54), past the cap. Then the
D 3.46 linear pass (ops with sb = 1.05 first, division by s) on 5 processes: 70 x 580 s / 5 = 2.3 h, then its closing numbers.

## 2026-12-31 07:55 UTC — D 3.46 pass scored, linear pass starts

D 3.46 pass with enclosure at (224, 34, 192): 7187 s on 5 processes (predicted 1.6 h = 5800 s; 24% over), max|R| 1.605e-25, 70 windows in
r2/d346/win_D346. Ops for D 3.46 (sb 1.05, division by s): 2 min 39 s. Linear pass `orbit --procs=5` on the 70 windows: 436 to 722 s a window
at D 4 with 9 processes in load 20; with 5: 70 x 580 s / 5 = 2.3 h, ends near 10:15 UTC (D 4's last level ends about 11:20 and takes 7
of the 12 processes until then; the D 3.46 pass runs on the other 5). The division by s (B6) has not been run at D 3.46 before:
the first window's printed interpolation estimate decides whether to go on; if it is above 1e-6 relative I stop and look.

## 2026-12-31 07:56 UTC — D 3.46 windows at (224, 34) are not closed; next level (288, 44)

`cone_cert_close.py` on the D 3.46 windows: node residual (weighted) 1.05e-14, but the enclosed window residual r_q + r_W is 1.3e2
at the worst window (e_Z 1.6, e_M 0.56, e_beta 1.7e-3), so eps x w = 3.9: no closing test is possible at (224, 34). At D 4 the same
quantity was 2.5e-10 at (288, 44) and 3e-42 at (350, 54). The D 3.46 linear pass at (224, 34) (started 07:55, stopped 08:00, no window
finished) would give numbers about the monodromy of a window set that cannot close, so it is not worth 2.3 h of 5 processes.
Plan: the pass of (288, 44, 192) from state_D346_L4.pkl, no enclosure, 5 processes now (iters=0, writes state and R). Predicted from
(224, 34): 7187 s x 5/1.15 enclosure-free x (288/224)^3 x (44/34) = about 5.6 h at 5 processes, ends about 13:40 UTC (later runs
use 12 processes: pass with the chord step and enclosure, 2.3 h, ends about 16:10; then the linear pass at 12 processes 1 h, closing
17:30). D 4 last level ends about 11:20 UTC; the 7 processes it frees then run the D 4 linear pass on the (352, 54) windows
(70 x 600 s / 7 = 1.7 h) and its closing test.

## 2026-12-31 10:20 UTC — D 4 (352, 54) pass scored; linear pass on its windows

(352, 54, 256) pass on 7 processes: 35 groups, ended 10:20 UTC, 5.7 h wall (predicted 2.5 to 3.5 h, then 6.3 h after the first group:
the second is right). max|R| 6.936e-28, the same as at (288, 44): the coefficients 289 to 352 start at zero and the flow leaves them
below it. The linear pass on these windows: 7 processes (D 3.46 holds 5), 70 x 580 s / 7 = 1.6 h, ends near 12:00 UTC.
Prediction: the same eigenvalues and Z1 as on win_D4c to the printed digits (same orbit to 1e-27), since the linear pass takes only the coefficient
functions; a difference above 1e-9 relative is a defect to report.

## 2026-12-31 11:05 UTC — D 3.46 (288, 44) pass scored

(288, 44, 192) pass on 5 processes without enclosure: 8432 s (predicted 5.6 h = 20000 s: 2.4 x faster; the load fell). max|R| 3.885e-27
at the padded state of (224, 34), with no step: the coefficients 225 to 288 start at zero and the flow of the (224, 34) orbit leaves
them below its 1.6e-25. Next: the same state with --final (enclosure of the 70 windows) on 12 processes once the D 4 linear pass on
win_D4d ends (about 11:20 UTC): 8432 s x 5/12 x 1.15 = 1.1 h, ends about 12:30. Then the D 3.46 linear pass (70 x 400 s / 12 = 40 min,
about 13:15) and its closing numbers. Decision at 12:30: if the enclosed window residual at D 3.46 is not below 1e-8 at (288, 44), the
level (352, 54) at 256 bits would take 3.8 h on 12 processes and is started if it ends before 17:00 UTC.

## 2026-12-31 11:55 UTC — D 3.46 enclosure pass, corrected forecast

The 11:05 entry priced the (288, 44) pass with enclosure at 1.1 h. A group takes 1120–1750 s with the enclosure on 11 processes
and 35 groups run in 4 waves: the pass ends about 13:30 UTC (2 h). The windows already written (24 of 70) have r_q + r_W between
1e-14 and 1e-10, as at D 4. Then the linear pass on win_D346b with 11 processes (70 x 400 s / 11 = 45 min, ends about 14:20), `closing`,
and `cone_cert_close.py --sb=1.05 --S=5.26e3 --K2=42.0` (the measured constants at D 3.46, notes/EXISTENCE_LOW_D.md section 3).
Prediction: the node residual weighted is about 1e-13 as at D 4, so 4 S^2 K2 eps = 4 x 2.8e7 x 42 x 2e-13 = 1e-3, passing.

## 2026-12-31 12:40 UTC — D 3.46 (288, 44) windows scored; next (352, 54, 256)

The (288, 44, 192) pass with windows ended 12:32 UTC: 4274 s on 11 processes (predicted 2 h; the load was 12). The enclosed window
residual r_q + r_W is 1e-10 for windows 0 to 11, rises to 1e-1 at window 32 and falls to 1e-14 at window 69 (the middle of the
half period; D 4 at the same level has 1.2e-10 at most). The closing test with the measured constants at D 3.46 (S 5.26e3, K2 42.0)
fails on the window part: eps 1.5e-2 against an allowed 2.1e-10 (4 S^2 K2 eps = 7e7). The node residual is not the cause (1.05e-14).
So the degree has to be raised, as at D 4 (where (288, 44) gave 1.2e-10 and (352, 54) 1.7e-16 at most).
The linear pass on these windows (70 x 400 s / 11 = 45 min, ends about 13:20) gives mu_1, Z1 and the interpolation estimate at
D 3.46 as numerical evidence; it depends on the orbit only through coefficient functions, which the next level changes by 1e-27.
Next, after it ends (13:20): `run --state=state_D346_L5f.pkl --n=352 --K=54 --prec=256 --iters=0 --procs=11 --final=win_D346c`.
Prediction: the cost is 2.3 x that of D 4's (288, 44) pass with windows in proc-seconds (D 4 L7 145000 against L6 64000), so
4 waves of groups at about 3500 s on 11 processes, 3.9 h, ends about 17:20 UTC (cap 21:09). Peak memory about 1.5 GB per process.
Prediction: the hardest window's r_q + r_W is between 1e-9 and 1e-6; the closing test passes (needs about 2e-10 / (10 x 0.015) = 1e-9)
only at the low end of that range, so the outcome is open.

## 2026-12-31 15:35 UTC — D 3.46 (352, 54) windows: the middle ones do not close; next a pass of the hard groups at a higher degree

Read at 15:23 UTC from the 28 windows written: r_q + r_W is 1.9e-16 at window 0, 7e-10 at 20, 3.7e-8 at 24, 1.1e-6 at 32 (even
windows; the odd ones are 20 to 100 times smaller). The closing test with the measured D 3.46 constants needs w (r of two windows)
below about 2e-11, so about 1.4e-9: windows 24 to about 46 are 1e2 to 1e3 too large. The predicted range 1e-9 to 1e-6 held; the
outcome is the high end. Fall from (288, 44): 3.6e5 at window 20, 1e5 at window 32.
The pass in progress ends about 17:55 UTC (first prediction 17:20; 28 of 70 windows at 15:23, 11 processes).
Plan: when it ends, `run --groups=LO:HI` over the groups whose window part is above 10% of the allowed, at (416, 60, 256) on 12
processes, one group per process: cost per group (416/352)^2 x (60/54) = 1.55 x the (352, 54) group of about 55 min = 85 min, so one
wave of up to 12 groups ends about 19:30. Then `cone_cert_close.py --R2 --win2` merges them. Prediction: the fall from (352, 54) to
(416, 60) is between 1e3 and 1e5 (288 to 352 gave 1e5 for 64 degrees and 10 orders), so the hardest window drops to 1e-9 to 1e-11
and the test passes with the measured constants with margin 1 to 100; it is not a prediction for any other constants.
If the group count exceeds 12 the run takes two waves and ends 21:00, after the cap: then take the 12 worst groups only and say so.

## 2026-12-31 16:25 UTC — D 3.46: probe of the worst group at (416, 64); batch plan

At 16:24 UTC 22 of 35 groups of the (352, 54, 256) pass are done (group time 4555 s, 76 min under load, not 55 min); the last two groups
start when wave 3 ends (about 17:15) and end about 18:30. Reading the 22 finished groups (windows 0 to 43): the ratio of
10 w (r of its two windows) to the allowed 2.1e-10 is above 1 for groups 11 to 19 and 836 at group 16, 0.5 for group 10, 0.1 for 9 and 20.
The later groups are not read yet; at (288, 44) windows 42 to 69 were 1e-8 and below, so at (352, 54) they are expected under 1e-13.
The 12th process, free now, runs group 16 alone at (416, 64, 256) (`run --groups=16:17`, 1 process): cost (416/352)^2 x (64/54) = 1.65 x
76 min = 125 min, ends about 18:30. Prediction: its r_q + r_W drops by 1e3 to 1e5 (needed: 836), so the group's ratio falls to 0.01 to 1.
Batch, when wave 3 ends: groups 10 to 15 and 17 to 19 (9 groups) at (416, 64, 256) on 9 processes, one wave of 125 min, ends about 19:25
UTC; the closing numbers and the report need until 20:30. If the probe's ratio is above 0.3 the batch is not enough and D 3.46 is
reported as not closed at (352, 54), with the probe's gain stated.

## 2026-12-31 17:25 UTC — D 3.46: batch of groups 10 to 19 started at (416, 64, 256)

The (352, 54) pass has 33 of 35 groups done (the last two end about 18:40). Windows 44 to 65 read: r_q + r_W below 6.3e-14, so groups
22 and up are not hard. Started at 17:23 UTC on 9 processes: groups 10 to 15 (6 processes) and 17 to 19 (3 processes); group 16 is the probe
running since 16:25 on 1 process. Total with the two groups of the main pass: 12. Prediction: each ends 125 min after its start, the batch about
19:30 UTC, the probe about 18:30; peak memory about 2 GB per process (24 GB). The closing test then runs with `--R2 --win2` on the merge.

## 2026-12-31 19:40 UTC — scoring, second part

| Item | Predicted | Measured |
|---|---|---|
| D 4 (352, 54, 256) pass, 7 processes | 2.5 to 3.5 h | 20726 s (5.8 h) |
| D 4 linear pass, 7 processes | 1 h | 3587 s |
| D 3.46 (288, 44) pass, no windows | 5.6 h | 8432 s (2.3 h) |
| D 3.46 (288, 44) pass with windows | 2 h | 4274 s (1.2 h) |
| D 3.46 linear pass, 11 processes | 45 min | 3821 s (64 min) |
| D 3.46 (352, 54, 256) pass with windows, 11 processes | 4 to 5 h | 17398 s (4.8 h) |
| D 3.46 group 16 at (416, 64), 1 process | 125 min | 8548 s (142 min) |
| D 3.46 groups 10 to 15 / 17 to 19 at (416, 64), 6 / 3 processes | 125 min | 7295 s / 7283 s (122 / 121 min) |
| gain in r_q + r_W from (352, 54) to (416, 64) | 1e3 to 1e5 | 7.7e4 (window 24), 2.7e4 (30), 4.5e5 (32) |
| closing 4 S² K₂ ε after the merge | 0.01 to 1 | 0.142 |

Peak memory: not logged; one `ps` sample showed 1.15 GB for a worker, 12 processes, 36 GB used on the machine (26 GB available) with the other sessions. The wall time of the
second part was 15:09 on 30 December to 19:40 on 31 December; the compute of the D 3.46 hard groups ended 19:34.
