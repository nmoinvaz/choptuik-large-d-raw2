## table (written 2026-12-29 07:10 UTC)
Run: dot_slope.py table states_inf, solutions 1-7, blocks A and B, one thread, one process.
Forecast: about 25 min wall, peak memory under 3.5 GB. Result: 28 rates per block (2k-1 growing modes give k rates with 0 <= Im <= omega,
k = 1..7); the two blocks agree to 1e-3 relative or better; the front rows reproduce front_slope.csv; first-pair Im slopes of solutions 2-5 are near
-26.1, -35.2, -43.9, -52.4 (these fit values were in the brief and in chain_finite_powers.csv, which I read before this run: not blind).
## second and cone (written 2026-12-29 07:16 UTC, run beside table)
second solutions 1-5: about 15 min, under 1.5 GB. a1 agrees with table to 1e-5 relative. First-pair a2 Im of solution 2 near 270 (chain_finite_powers.csv a2_4terms, read before this run).
cone solutions 1-7: under 5 min. x1 = 2 J(inf) of cone_law_J.csv to 1e-4 relative.
Score of table (07:33 UTC): wall 23.4 min (ok); peak memory footprint 7.5 GB (MISSED, under the 8 GB limit); 28 rates MISSED: solution 6 block B listed the rate 1 and not the front,
and the raw eigensolve at s = 0.6 gave extra rates for solutions 6 and 7. The table at s = 0.6 is wrong for those and was not committed.
Score of second and cone (07:50 UTC): second took 29 min, not 15 (MISSED); a1 agrees (ok); a2 Im of solution 2 first pair 273.7 (near 270, ok). cone ok.
## table at s = 1.0 (written 2026-12-29 07:51 UTC)
Forecast: about 25 min wall, peak under 8 GB. Each solution k lists exactly k rates (the script stops otherwise); a1 of solutions 1-5 unchanged to 1e-6 relative;
solution 6 block B front near -12.3757, solution 7 front near -15.118.
Score of table at s = 1.0 (08:13 UTC): wall 23.2 min (ok); peak footprint 6.7 GB (ok); k rates for solution k (ok); a1 of solutions 1-5 as before to 1e-6 relative (ok);
solution 6 block B front -12.375232 (ok, 4e-5 from -12.3757); solution 7 front -15.120533 (MISSED by 1.7e-4 relative from -15.118).
## table with blocks (80,21),(100,25) for solutions 4 and 5 (written 2026-12-29 08:15 UTC)
The first comparison (compare_blocks1.log, exit 1) missed on 2 of 40: solution 5 front and first pair Re, against chain_finite_powers.csv; its blocks also differ by up to 0.066 there.
Forecast: about 33 min wall, peak under 8 GB. a1 of solution 5 front stays near -9.568 (front_slope.csv), so the miss against the fit (-9.657) stays.
Score of that table (08:39 UTC): wall 24.4 min (forecast 33, ok); peak footprint 8.83e9 bytes (forecast under 8 GB: MISSED, over the limit while it held solutions 1-7 in one process);
a1 of solution 5 front -9.567906 (forecast -9.568, ok).
## second at s = 1.0, solutions 1-7, one process per solution (written 2026-12-29 08:42 UTC)
Forecast: 75 min wall in all; peak of each process under 8e9 bytes; a1 by differences within 1e-5 (relative) of the table for every rate; a2 of solution 2's first pair Im near +274.
Score of second at s = 1.0 (09:40 UTC): wall 58 min (forecast 75, ok); peak per process at most 6.93e9 bytes (ok); a1 by differences against the table: at most 1e-6 on both blocks of
solutions 1-6 and on block (100,25) of solution 7 (ok), 1.1e-4 on block (80,21) of solution 7 (forecast 1e-5: MISSED); a2 of solution 2's first pair Im +273.74 (ok).
