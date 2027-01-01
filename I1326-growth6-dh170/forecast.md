# Forecasts, written before the runs (2027-01-01 03:46 UTC)

## Stage 1: solution 5 at D 4, grid a, from s5_4_G2.txt (running since 2027-01-01 03:45 UTC)
- Time: about 50 min for the run, about the same with --shift=1e-3, beside two other jobs of ours.
- Result: the nine rates of the note (3.287906 ... 0.417735) to 1e-6, none complex. With --shift=1e-3 no rate moves by
  more than 1e-3; solution 4 at D 4 moved by 0.0002 for the same shift, so I expect 2e-4 or less.

## Stage 2: the rule's rates for solution 6 (growth_low_d_forecast.csv, rows 6,7 and 6,6, from `forecast`)
| D | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 7 | 0.3441 | 0.5399 | 0.7872 | 1.0076 | 1.2866 | 1.5361 | 1.8541 | 2.1417 | 2.5144 | 2.8604 | 3.4898 |
| 6 | 0.3531 | 0.5522 | 0.8014 | 1.0218 | 1.2991 | 1.5463 | 1.8605 | 2.1447 | 2.5141 | 2.8598 | 3.5083 |

Modes that will not settle (two grids within 1e-3 fail). In the table solution 4 settles from a rate of about 1.31
(D 7) and 0.87 (D 6), solution 5 from 1.33 and 0.97. So:
- D 7: modes 1 to 5 (rule rates up to 1.29) do not settle; modes 6 to 11 settle. Count 6 of 11.
- D 6: modes 1 to 3 (up to 0.80) do not settle; modes 4 to 11 settle. Count 8 of 11.
- Misses of the rule: within 3 % for modes below the fastest at D 6; the fastest misses by up to 5 %.
- Time per grid: 1 to 2 h at D 6 and 7.

## Stages 3 to 5: set when the results of 2 are in, below.

## Stage 1 follow-up (05:30 UTC): linearity of the shift
Shift 1e-3 moved the slowest mode by -3.1e-3 and the other eight by 1.6e-4 or less (r1/s5_4_a_shift.csv).
Forecast for --shift=1e-4 (grid a, running since 05:30, about 100 min): slowest mode -3.1e-4, others 1.6e-5 or less,
i.e. a linear response (slope -3.1 per unit h for the slowest mode).

## Scores (06:30 UTC)
- Shift 1e-4 forecast (slowest -3.1e-4, others 1.6e-5 or less): MISSED in size. Slowest -2.44e-4, others 2e-5 or less.
  Response is linear to 25 % (the ratio of the 1e-3 to the 1e-4 shifts is 7.4 to 12.5, not 10). Slope of the slowest mode:
  -2.44 (shift 1e-4), -3.05 (shift 1e-3) per unit of h.
- Settling, solution 6 (seven grids a, b, c, d, e on two files): D 7 forecast 6 of 11 (modes 6 to 11), found 6 (3.5283
  2.9804 2.5848 2.2237 1.9084 1.6124, every grid within 2e-4): HELD. D 6 forecast 8 of 11 (modes 4 to 11), found 7 (mode 4
  wanders 1.0044 to 1.0241 over five grids and 0.806 on grid d): MISSED by one.
- Rule's rates, D 7 (modes 11 down to 5): -1.1 -4.0 -2.7 -3.7 -2.8 -4.7 -4.3 %. D 6: +3.1 +0.5 +1.5 +1.1 +2.1 +1.2 +2.1 %.

## Sink of the slow modes (written 07:0x UTC, before r3 and before the check at solution 5 D 6.25)
Hypothesis: the rate a grid gives is off by about  d(lam) = eps * K * exp((lam_max - lam) h) / h,  eps = 1.1e-16, h the half
period, K = sigma_1(half-period map) / exp(lam_max h) (the note says about 1e10). Reason: an error eps in the entries of the
factors moves the multipliers by eps times the norm of the map, and a mode of rate lam has the multiplier exp(lam h).
Forecast 1: the errors |mine - other program| on the runs of r2 lie within a factor 10 of this, with K measured in r3
(s6_7 a, s6_6 a, s6_7_G2 b; K between 1e8 and 1e12).
Forecast 2 (solution 5 at D 6.25, h and lam_max from growth_low_d.csv, K taken from solution 6): the error at lam = 0.4528
is above 0.1, i.e. the rate is lost, and the rates of the table above lam = 1.27 are good to 1e-3.

## Forecast 3 (written 06:4x UTC 2027-01-01, after the r3 norms of s6_7 a, s6_7 b and s6_6 a, before the norm of s5 D 6.25)
Measured so far, log10 sigma_1 of the half-period map: s6_7 a 10.155, s6_7 b 8.717, s6_6 a 10.443 (largest multiplier 7.396
and 9.141). So forecast 1 (K between 1e8 and 1e12) was wrong: K = sigma_1 / largest multiplier is 1e1.3 to 1e2.8. The
sink of forecast 1 is eps * largest multiplier = 2.5e-9 at D 7, which is no sink for multipliers of 7 and more. Hypothesis A
is refuted by numbers already in hand, and I say so before the check.
Hypothesis C (made after seeing them, so weaker): the factors carry errors of the size of the joints left after closing
(joint_after in the table: 2e-10 s6_7 a, 3e-9 s6_7 b, 1e-11 s6_6 a, 4.2e-11 s5 D 6.25 b), so the multiplier noise is
N = joint_after * sigma_1 and a rate moves by N / (exp(lam h) h). The sink is the rate where that reaches 1e-3.
Forecast: s6_7 a sink 1.3, s6_6 a 0.6. For s5 D 6.25, grid b, h = 4.909, sigma_1 between 1e9.5 and 1e10.5 gives N between
0.13 and 1.3 and a sink between 0.67 and 1.14: the rate 0.452826566 (multiplier 9.2, rate move 0.003 to 0.03) is lost on
this grid, and the lowest rate that grid b settles is above 0.67.

## Score of forecast 3 (06:5x UTC; r3/s5_6.25_b.log, state walk/M128/6.25.rts, period 9.81863088 as in the table)
sigma_1 = 1e8.49, not 1e9.5 to 1e10.5: the guess was wrong by one to two orders. With it, C gives noise 0.0094 and a sink
of 0.131, so the rate 0.452826566 should have been settled. The run gives 0.4890 in that place (+8 %), and 0.7168 where
the table's run gave 0.7078. Forecast 3 (lost on this grid, sink above 0.67) is met in its outcome (the mode is lost) and
missed in its cause: C does not explain it. Forecast 1 (A) is refuted by the numbers of section above.
