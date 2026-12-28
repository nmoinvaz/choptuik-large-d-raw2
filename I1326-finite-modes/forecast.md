# Forecast (written 2026-12-28 ~06:05 UTC, before the first large run)

Size: unknowns n = 2 (J + 1)(M + 1) complex. Measured (3 threads, nice 10), solution 3 D 63.8:
J40 M33 n 2788: build 4 s, eig 14 s; J60 M33 n 4148: build 13 s, eig 35 s.
Forecast: J60 M29 (n 3660) about 30 s per state; J80 M33 (n 5508) about 2 min, memory about 3 GB (one such run at a time).
Winding: one LU of n 1800 about 0.5 s, of n 3660 about 4 s; a rectangle of about 150 points: 1.5 min at n 1800, 10 min at n 3660. Winding at half steps doubles that.
Expected result: solution 3 has 5 growing modes at D = inf (known), and the count 2n - 1 holds down to D 63.8 (real rate 1.89 next to the 1.8869 at D 63).

# Forecast 2 (05:50 UTC): the batch of solutions 2 and 3, two workers with 4 threads each
Per D: block A (J 60, M of the state, winding at two step sizes) about 3 min, B (J 50, M - 4) about 1.5 min, C (the second state) about 1.5 min: 6 min per D, 8 D per solution: about 50 min per solution.
Result forecast: solution 3 and 2 have 5 and 3 growing modes at every D of the table (2n - 1 holds), the known modes within 1e-3 at J 60.
Solution 5 at D 104.6 did not converge at (J 60, M 41): lam 0 and 1 off by 1.9 and 0.86 and the list moves with J, so solutions 4 and 5 will mostly fail at J <= 60.

# Forecast 3 (06:36 UTC, after the restart at 06:20 that the 8 GB limit caused)
One job at a time from now, at most 5 GB. Measured peak resident memory: n 5124 (J 60, M 41) 3.3 GB. Block A or B of solution 2 or 3 (J 60, M 33 or 29, n 4148 or 3660): about 2.5 GB.
Next, in one chain with 6 threads: the rest of solution 3 (D 134.79 B, C; 234.3; 518.8; 2055 B), then of solution 2 (D 96.8 C; 168; 371; 1468 B). About 5 min per D, 35 min in all.
Then the D 63 state of solution 3 (conv_v Newton at J 60, about 3 GB, 8 min) to compare with the earlier run's real rate 1.886951611309 at D 63.
Then solutions 4 and 5 at J 80 (A: M 25 or 29, n about 4200 to 4860, 3.4 GB peak; B: J 100, M 21, n 4444, 3 GB): about 4 min per block, 10 D, about 80 min.
Forecast of result: solution 3 and 2 hold 5 and 3 at every D; solution 4 and 5 hold 7 and 9 where J 80 converges.

# Score of forecast 3 and forecast 4 (07:03 UTC)
Solutions 3 and 2 chain: forecast 35 min, took 30 min (06:35 to 07:05 with the D 63 and D 55 states). Both hold 5 and 3 at every D.
Forecast 4 (before the solution 4 and 5 batch, one job at a time, 6 threads): block A J 80 (sol 4 M 25, n 4212, about 3 GB; sol 5 M 29, n 4860, about 3.4 GB), block B J 100 M 21 (n 4444, about 3.2 GB), no block C. About 6 min per D (A about 4 min with winding, B about 3 min), 11 D: about 70 min. Result forecast: 7 and 9 growing modes where J 80 converges (known modes within 1e-3); at D >= 556 of solution 5 (rho_v 0.45) J 80 will probably not converge.

# Forecast 5 (07:10 UTC): solution 5 D 55.18 at (J 80, M 29) failed (known modes off by 2.1 and 1.2; 18 eigenvalues; the list is not a count). The batch was stopped.
Ladder at solution 5 D 104.6 and solution 4 D 90.3: (J, M) = (80, 13), (100, 13), (100, 17), (120, 17), one job at a time, 6 threads. Memory 1.5 to 3 GB each (n 2300 to 4400). About 2 to 4 min each, 30 min in all.
Forecast: M 13 converges at J 100 (known modes within 1e-3) as the quick test showed; at M 17 J 120 is needed; so J needed grows with M and the (J 100, M 29) that M 29 needs is out of the 5 GB limit.

# Score of forecast 5 and forecast 6 (07:16 UTC)
Score: solution 4 D 90.3 converged in J at 100 (J 120 gives the same list as J 100 at M 17), but its known modes are off by 1.2e-3 and 2.5e-4 at M 17, so M, not J, limits it. Solution 5 D 104.6 at M 17 has the list of 9 growing modes but its known modes are off by 1e-2 and 2.5e-3.
Forecast 6: (J, M) = (100, 21), (100, 25) at solution 4 D 90.3 (n 4444 and 5252, about 3.2 and 3.9 GB, 4 and 6 min with the winding), then (100, 21) and (120, 21) at solution 5 D 104.6 (n 4444 and 5324, 3.2 and 4.0 GB). Expect solution 4 at M 21 to reach 1e-3 on both known modes, and solution 5 to need M >= 25 (not reachable under 5 GB).

# Score of forecast 6 and forecast 7 (07:27 UTC)
Score of 6: solution 4 D 90.3 (J 100, M 21): known modes 3.8e-5 and 4.3e-5, 7 growing, winding 9 = list 9; M 25: 1.6e-6 and 2.1e-6. Solution 5 D 104.6 reached 1e-3 already at M 21 (J 100: 2.5e-4 and 4.5e-4; J 120: 4.9e-4 and 3.8e-4), 9 growing, winding 11 = list 11. So my forecast that solution 5 needs M >= 25 was wrong; the failure of (J 80, M 29) was J, not M.
Forecast 7, one job at a time, 6 threads, ulimit 5.5 GB: first chain4 (solutions 3 and 2, the M 25 and the M 33 state at (J 60, M 21), n 2684, 1.5 GB, about 40 s each, 20 runs: 14 min). Then solution 4 (D 55.0, 191.7, 740.2, 2934.8) and solution 5 (D 55.18, 257.0, 556.3, 2174.5) with A = (J 100, M 21, n 4444, 3.2 GB, winding at one step, about 4.5 min) and B = (J 100, M 25, n 5252, 3.9 GB, about 6 min): 8 D, 84 min. D 90.3 and 104.6 are already done (the ladder runs). Expect 7 and 9 growing modes where known modes come within 1e-3; the J needed may rise at D 740 and above (rho_v 0.52 and 0.45).

# Forecast 8 (07:43 UTC): chain6 after chain5, one job at a time, 6 threads, ulimit 5.5 GB
Solution 4 D 90.29 and 333.9, solution 5 D 104.6 and 300, blocks A (J 100, M 21, winding at two steps, about 3 min, 3.2 GB) and B (J 100, M 25, about 2.5 min, 3.9 GB): about 24 min. Expect 7 and 9 growing modes. Score of 7 so far: solution 4 blocks took 95 s (A) and 132 s (B), faster than the 4.5 and 6 min forecast; counts 7 at D 55.0, 191.7, 740.2, windings 9 = list.

# Score of forecast 7 and 8, forecast 9 (08:24 UTC)
Score: solution 4 at D 55.0, 90.3, 191.7, 333.9, 740.2, 2934.8: 7 growing at every D, both blocks (J 100; M 21 and M 25), known modes within 1.2e-4. Solution 5: block A (J 100, M 21) passes at D 257, 300, 556, 2174 (known modes within 2.5e-4), fails at D 55.2 (0.31); block B (J 100, M 25) fails at D 55, 257, 556, 2174 (J too small for M 25). Block B at (J 120, M 21) with s = 0.7 of the radius failed at D 104.6 (0.79 off), while the same block with s = 0.85 (ladder run) gave 4.9e-4: the choice of s matters at this size. The A run of D 104.6 on the J 130 file gave 1.8e-3, the J 170 file 2.5e-4. Mistake: chain6 started at once instead of after chain5 (wait-arriba proc did not match a script name) and a second job ran about a minute next to the first, about 6 GB in all, no restart; I killed it.
Forecast 9: chain7, one job at a time, 6 threads, ulimit 5.5 GB: solution 5 block B (J 120, M 21, s 0.85, J 170 file, n 5324, 4 GB, about 3.5 min) at D 104.6 (and its A, 2 min), 257.0, 556.3, 2174.5, 300, 55.2: about 22 min. Expect 9 growing and known modes within 1e-3 at D >= 104.6, failure at D 55.2.

# Score of forecast 9 (08:40 UTC)
Chain7 took 17 min (forecast 22): solution 5 D 104.6, 257, 300, 556, 2174 pass (9 growing, known modes <= 4.9e-4, winding 11 = list); D 55.2 block B (J 120, M 21) 9 modes but known modes off by 3.2e-3 (not counted). The forecast held.
