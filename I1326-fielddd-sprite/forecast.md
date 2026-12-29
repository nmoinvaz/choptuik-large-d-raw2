# forecasts (written before the runs; scored in REPORT.md)

Times from `date -u`. Started 2026-12-28 22:12.

## F1 (22:40): dd spectrum of solution 5, blocks (80,29) and (90,31), --procs=1, dense starts from float64
- 13 rates with Re L >= -0.1 per block (the table's 11 spherical plus copies). dd rates agree with data/mode_field.csv (float64) to 1e-7 or better at every rate
  (the table's own block-to-block change is up to 2.8e-8).
- Two blocks: the change of the largest ten rates is below 1e-8, not below 1e-12 (it is truncation, not arithmetic).
- Time: about 15 min per block, nearly all of it the dense float64 eigenvalues (order 5824 and 3600).

## F2 (22:50): dd LU factorization time at orders 3000, 6000, 9000 (4 threads, keep=1)
- 2 s, 15 s, 50 s (cost grows with J^2 n^3; order 3000 measured 2-3 s).
- Peak memory 0.25 GB, 1 GB, 2.5 GB.
- Forecast for 16880 (J 210, n 80): 4-6 minutes, 8-10 GB with keep=1 (too big for the sprite); keep=0 (determinant only) is a few hundred MB.

## F3: solution 11 at (120,43), scalings
- float64's miss of the rate 0 at Im omega is not helped by a better tj: stays above 1e-2 at tj 0.5..0.9 (the rows are bad scaled by hundreds of orders of magnitude in the large-J corner; tj shifts the problem, it does not remove it).
- With exact entries rounded to float64 the miss drops by less than a factor 3 (the loss is in the elimination, not in the entries) -> only the dd LU helps.
- dd root is within 1e-6 of 0 at Im omega, or the miss is the block's: 70 / 30.

## F4 (00:10, after the restart): solution 7 at (100,33) and (110,37), starts from the table (+0.02 in rate, +0.01 in swing) by Arnoldi, --procs=2, 3 threads
- 17 table rates (15 spherical, 2 more at Im omega) found at both blocks; dd agrees with data/mode_field.csv (110,37 row) to its `change` column (1e-6 at rate 0, 1e-8 at 2) at (110,37).
- Block against block: rate 4.84 to 1e-9, rate 0 to 1e-6 (truncation, not arithmetic).
- Time: 20 min the first, 30 min the second. Peak memory under 2 GB a worker.

## F5 (00:15): solution 11 (the right one, M 57 J 180, omega 6.45908596569672) at (120,43), tj scan at 0.5..0.9, entries f64 / exact64 / dd, with Newton polish
- dd: nearest root to i omega within 1e-6 (likely 1e-12 or better) at every tj; float64 miss between 0.01 and 0.1 (the brief's 0.057 at tj 0.7), not removed by a better tj or by exact entries rounded to float64 (fewer than 3 times better).
- Earlier tjscan3.log was on the M 49 file of ~/outfielddd/states2 (omega 6.459085965827), dd miss 9e-15 there; the new file should do the same.

## F6 (00:35): solution 11 (right state) at (120,43), dd spectrum with starts from the table (+0.02, +0.01), --top=1.08, --procs=2
- All 10 pairs and rates 0, 1, 2 within 10 x the table's `change` (from the (140,51) row); the pair on the top side 6.67 is not near (top 1.08).
- lam = -2 + i omega (rate 0 at Im omega): off by the block's truncation, 1e-4 to 1e-3 (solution 7 at (100,33): 5.2e-4), not by arithmetic. lam = i omega (rate 2) within 1e-20.
- 25 min.

## F7 (00:45): dd walk at solution 5 block (90,31), 24 pieces a side, list = dd spectrum (17 roots), 2 procs (resumes 160 points of the earlier run)
- winding 17.000 +- 0.01, PASS, scalings differ below 1e-9; about 500 points in all at 5 to 9 s a point: 25 to 35 min with another job on the machine.
- Control: --mutate=drop (the list count minus one), same points, must exit 1.

## F8 (02:10): bench at (210, 57) of solution 11's M 57 file, N = 12238, keep=1, 4 threads, other job on the machine
- State (c and d at 426 bits, J 210, n 58): 1450 s (24 min) +- 40%, from 352 to 706 s at J 119 to 179 (n 50), scaled by (58/50)^2 and (211/180)^1.7 and the bits.
- Factorization: 54 s (6.2e-9 (J+1)^2 n^3) +- 20%; peak memory 2.4 GB + the state's, so under 3.5 GB.

## F9 (02:22): the same bench with --prec=0 (426 bits, the default of spectrum); F8's run turned out to use bench's default 192 bits
- State at (210, 57): 1600 s (27 min) +- 40%, from k J^2 n^2 with k = 6.6e-6 s at (120, 43) 306 bits and (426/306)^1.5 for the bits; radius below 1e-40 at the first try.
- The factorization and its memory as in F8 (the same N).
