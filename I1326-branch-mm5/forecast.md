
## Backward-turning part of g along ln_size = +1.8 (written 2027-01-01 20:48 UTC, before any line was computed)

Forecast: it belongs to the solution's linearization, not to the truncation.
- The ratio |backward| / |turning| at J 30, 44, 60 agrees to within 0.03 at each number's fit; J 44 vs J 60 closer than J 30 vs J 44.
- M 13 vs M 17 at J 44: g agrees to better than 1e-3 relative at every point.
- Reason: harmonics +1 and -1 are coupled by the background (E = Y^2/2 has harmonic 2), so g answers real-linearly, not
  complex-linearly, to a change of the center. An ellipse, not a circle.
- What would refute it: a ratio that falls steadily with J toward 0.
- The line 8 to 12 runs, with the states of solutions 1 to 9; above number 9 the axes are extrapolated.
- Wall time: all five lines under 10 minutes on 4 processes.

## t5's second question, written 2027-01-01 21:03 UTC, before any line above number 12

Seen when writing: backward/turning 0.37, 0.39, 0.44, 0.50 at numbers 2 to 5 (J 44, 60); 0.61, 0.63, 0.65 at 8, 9, 10 (J 90).
- number 15: 0.71 (0.68 to 0.74); number 20: 0.75 (0.71 to 0.79). Below 1, slow approach: 1 - c falls about like n^-0.45.
  Whether it tends to 1 cannot be decided from numbers up to 20.
- J: 44 is short above 8; 76 is short above 10.  I expect number 15 to need J >= 130 and number 20 J >= 180.
- wall time: under 90 min for both windows at two J on 3 processes.
Score of the first forecast: wrong at J 30 (35% left over, ratio not determined); J 44 and J 60 agree within 0.05, not 0.03;
M 13 and M 17 agree within 1e-3 in the ratio (g itself within 5%, not 1e-3); 8 to 12 at J 44 was truncated, which I had not
foreseen; wall time under 10 min (held).

## Written 2027-01-01 21:29 UTC, before the scan and the bound
- scan (30 points x 272 starts, 1 process beside the lines): 25 min; one distinct solution at every point; some points with no random start of size 3 or more coming back.
- bound (30 points, 3 processes): 40 min; 1/L between 1e-18 and 1e-10 of a harmonic's size, norm at half of it below 1. It will not separate anything beyond round-off.

## Written 2027-01-01 21:36 UTC, before the new order's solves (A and C)
- A: at ln_size 0 |g| dips to zero within 0.01 of numbers 8, 9 and 10 and nowhere else on the three lines; J 100 and J 140 agree within 1 % in the zeros' places, not in the size of g (the normalization depends on J). Wall 25 min.
- C: (1 - c) omega^2 = 13.5 is not constant to the last digit: c = 0.73 at 15, 0.78 at 20, 0.83 at 30, each +- 0.02.

## Written 2027-01-01 21:44 UTC, before any read value of solution 30 and before miss_share.py has run
- The formula c = |second harmonic of 1/K| / mean of 1/K, K = exp[(1/(2 omega)) int (E0 - mean E0)], from the stored centers: 0.7016 at 15, 0.7470 at 20, 0.8013 at 30 (state n30, M 65; first typed here as 0.814 before the script had printed, corrected right after).
- My forecast for the read share: within 0.02 of the formula at 15 and 20, where the orders reach it; at 30 within 0.03, or no settled reading.

## Written 2027-01-01 21:54 UTC, before the ln_size +1.8 line 8 to 11.5 at J 120 and 150
- The fit reads 0.61, 0.63, 0.65 at 9, 10, 11, but only within 0.02, not 0.01: a window fit differed by 0.02 to 0.03 between J 76 and 90, and M 13 may be too few harmonics at 11. Wall 5 min.

## Written 2027-01-01 22:19 UTC, before the share runs (B, C)
- Pilot: solution 30 at M 25, orders to 346: 30 min; solution 20 at M 21, orders to 242: 9 min; solution 30 at M 13: 6 min, the same at 692 and 1000 bits to 1e-3.

## Written 2027-01-01 22:32 UTC, before the share table (B)
- miss_share.py run, 2 processes then up to 4: 100 min. Settled (spread below 0.03 over orders and over M) for solutions 2 to 20 except possibly 1; 30 unsettled at M 33. Read within 0.03 of the formula for 5 to 20.

## Written 2027-01-01 23:27 UTC, before the bound run (6 points, 1 process, machine at load 34)
- 60 to 100 min; radius 1/L near 1e-15 at every point, norm at half of it below 1.

## Written 2027-01-02 00:23 UTC, before the bound at 320 bits
- At (5.5, -2.4) 212 bits do not place the root (last Newton step 9.5e-21, radius 1.1e-20). At 320 bits the norm at half the radius is below 0.5 there and at (5.5, 2.4). 30 min.

## Scores, written 2027-01-02 00:35 UTC
- Scan: 25 min forecast, about 38 taken. One distinct solution at every point (held). Size 3 starts fall to 70% at worst.
- Bound, first forecast: 40 min, norm below 1 at 30 points: run at 6 points only, about 53 min.
- Pilot at solution 20: 9 min forecast, 12.4 taken.
- A: places agree within 1% (held). Wall 25 min forecast, about 80 with the zeros. Zeros within 0.01 of 8, 9, 10: only at M 21.
- C, first: 0.73 at 15 read 0.720 (within 0.02); 0.78 at 20 read 0.770, not settled; 30 not read.
- Formula forecast: within 0.02 at 15 (0.018, held); at 20 off by 0.023 (refuted, unsettled); 30 not read.
- Late line: 9, 10, 11 read 0.63, 0.65, 0.67, not within 0.02 of 0.61, 0.63, 0.65 at every number (off by 0.02 to 0.023).
- Share table: settled for 2..20 refuted for 2..5 and 20. Within 0.03 of the formula held for every settled one (0.021 at most).
- Bound at 6 points: radius near 1e-15 refuted (1e-20 to 1e-3); norm below 1 refuted at one point.
- Bound at 320 bits: not scored, stopped at 00:32 before a row.
