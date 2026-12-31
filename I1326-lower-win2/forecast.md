# forecast.md (times UTC, from date -u)

## 2026-12-31 09:30 top modes at indexes 43 and 73 (D = infinity), echo-free
Seen before writing: indexes 10, 12, 15, 20, 29.  Rule under test: r_j^2 (1 - x^2)/2 = j - m, nu = r_j^2 x (1 - x).
E = r_j^2 (1 - x^2)/2 - (j - m).  At 29: E = +0.0019 (k = 1), +0.0102 (k = 2).
Forecast: at 43, E(k=1) = +0.0022 +- 0.0008, E(k=2) = +0.010 +- 0.003.  At 73, E(k=1) in [0.0012, 0.0028]: |E| is falling there.
Run time: index 43 (K 780) 3 to 8 min, index 73 (K 1300) 15 to 45 min.

## 2026-12-31 10:06 complex pairs at indexes 11 to 20 (part 2)
No mode at these indexes has been computed by me except the top ones at 12 and 20, and the stored list at 15 up to growth 9.
The splitting was NOT derived, so this rests on a rule of thumb only: two formula values 2 + r_m (r_j - r_m) closer than
about 0.05 give a complex pair (seen: 0.010 at index 7 and 0.026 at 10 are complex, 0.060 at 10 is real).
Forecast, complex pair at (lower m, m'), growth: 11 (2,3) 7.443; 13 (6,1) 7.616; 14 (5,2) 8.681 and (4,3) 8.939;
15 (3,4) 9.436; 16 (5,3) 9.852; 18 (6,3) 10.727 and (5,4) 10.934; 19 (4,5) 11.430; 20 (1,11) 9.612 and (6,4) 11.862.
None at 12 and 17.  Low confidence: the formula values themselves are off by 0.03 to 0.2 there.
Run time: winding and Newton for all ten, 5 processes, under 40 min.

## 2026-12-31 10:08 modes command: top modes at 10, 12, 15, 20, 29, 43, 73 (one process)
A rerun in the committed script of values already seen.  Forecast: the same E to the last printed digit
(E(1) = -0.00616, -0.00092, +0.00192, +0.00209, +0.00175 at 10, 15, 29, 43, 73); under 60 min.

## 2026-12-31 10:19 straight and planted (reruns of values seen): straight PASS in under 5 min with mean step of the other
quantity within 0.03 of 1 at r = 64; planted PASS in under 3 min with ratios 1.4, 1.8, 2.5 at x = 0.95.

## 2026-12-31 10:24 part 4(b): echoing pairs against the lower solutions (solutions 6, 10, 15; 20 blind)
Seen: rows of mode_tones_table.csv for solutions 2 to 9 (at fixed dot the growth and freq - omega_k move little with k).
Not seen: the values of mode_tones_solved_20.csv.
Forecast: (a) among growth - 2 and freq - omega_k, the spread over k at a fixed dot is below that at a fixed distance
k - dot by a factor 3 or more; (b) no formula with nothing fitted tried here (the no-echo formula carried over with
r^2 = 2 L2, and the top formula counted by dot) gets all pairs of 6, 10, 15 within 0.15; misses above 0.3.
Run time: seconds.

Scored 10:25: (a) held (factor 24 and 32 by dot); (b) held, smallest of the three misses at solution 6 is 2.2.

## 2026-12-31 10:26 modes at index 73, k = 1..18: is (1 - x^2)/2 - k/r^2 at x = 0.9 zero in the limit?
Seen at x = 0.9: 0.00103 (index 29), 0.00119 (43).  Forecast at 73: 0.0010 to 0.0014, i.e. it levels off near 0.0012
to 0.0015 and does not go to zero like 1/r^2 (that would give 0.0007 or less).  Run time: 30 to 60 min, K 1300.

## 2026-12-31 11:00 top modes at 29 and 43 with the series 1.25 times longer
Forecast: no value moves by more than 1e-8; under 30 min.

## 2026-12-31 11:16 the center continued round y = -1 (indexes 10, 20, 39)
Question: at y = -1.5, reached on a half circle of radius 0.5, is C still 1 + y + g(y)/r^2?  Guess, low confidence: no,
the difference is of order 1 (that would explain why the line's level function fails in the bulk).  Under 5 min.

Scored 11:17: no, C is not 1 + y there: guess held.  C is real, small and positive (0.042, 0.014, 0.003).

## 2026-12-31 11:17 complex turning points C(y) = 4 mu y, and the level N = r^2 (1 - 2 mu)/2 - (r^2/4 pi) |int between them of c sqrt(c^2 - 4 mu y)/y^2|
Guess, low confidence: the pair exists near y = -1/(2x-1)^2 from above and below, and N at the computed modes (x about 0.9,
index 39 or 43) is r^2/2 - (j - m) within 0.5.  Under 30 min.

Scores 11:22:
pairs: 13 found; 11 forecast, 8 of them pairs; 11, 15 and 19 (4,5) wrong, five not forecast.  Run time held.
modes (first run): E at k = 1 as forecast to the printed digit; time held (35 min).
straight, planted: held.
index 73: 0.00127 at x = 0.9, inside 0.0010 to 0.0014; held.
series 1.25 times longer: no move; held.
turning points: the pair exists, and N = r^2/2 - (j - m) within 0.5 at index 43, k = 8 (0.003); but that comes from the
pole term, and deeper down the integral does not supply what is needed.
