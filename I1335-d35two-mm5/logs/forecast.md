# Pass bars and expectations, written 2026-12-29 18:19 UTC, before any run

## Step 1, the second rate program
Pass bars:
- B1 reading: integrating a stored node state in x to the next node reproduces it to 1e-8, and (d/dtau + x d/dx) a = c a (p^2 - m^2)/(2x) holds at the nodes to 1e-8. With the sign of d/dtau flipped both must fail.
- B2 flat space: the two leading rates are -l, -l-1 to 1e-6, at l = 0, 2, 4, 8, 16.
- B3 the field of solution 1 (l = 0): one rate with |Re| <= 1e-3 and Im = pi/T, and its eigenfunction is p/x of the state to 1e-3.
- B4 where ring_waves_rates.csv has rows (D 3.4, 3.5; l = 2, 4, 8, 16): |difference of leading Re lambda| <= 0.005.
- B5 my own resolution: leading Re lambda moves by <= 0.002 under more nodes and under half the time step.
Expected: B1-B5 pass. No rows exist at D 3.45, 3.55, 3.6: I expect Re at 3.45 between the 3.4 and 3.5 values, |Re| < 0.1 for l = 4 to 8 at 3.55, and Re < 0 for l = 2, 4, 8, 16 at 3.6. Time: under 2 min per (D, l).

## Step 2, energy balance
Pass bar: background input minus cone outflux over half an echo equals 2 Re lambda to 1e-3 (B6).
Expected: the input from the background falls with D and the outflux changes less, in the Kodama energy (weight a^-2). I am unsure that the same side carries the change in the flat weight (1) and in the weight with no volume factor (x^-n).

## Step 3, quantities against D (3.2 to 4)
Expected: most turns falls with D, smoothly and steeply; time inside falls; max 1 - 1/a^2 falls smoothly; min of c at the centre rises smoothly; the echo length rises smoothly. The light ring ends between 3.4 and 3.5. Nothing passes a threshold at 3.5 itself.

## 2026-12-29 18:47 step 3
Ray runs (samples, ring search, most turns) take under 15 min. Ring ends between D 3.4 and 3.5; most turns at 3.55, 3.6, 3.7 lies between the published 4.104 (3.5) and 1.731 (3.8), falling smoothly. Flat space must give crossing time ln 2 and time at x < 0.5 of ln 3.

## Score, 2026-12-29
- B1: node to node passes (<= 4.7e-9). Momentum constraint FAILS its 1e-8 bar (7.0e-6, 1.1e-6, 2.2e-4 at D 3.4, 3.5, 3.6); it falls with the harmonics the state keeps. The flipped-sign control fails both, as asked.
- B2 to B6: pass (B4 worst 1.1e-3, B5 worst 2.6e-4, B6 worst 1.4e-5).
- Step 1 expectations: met, except |Re| < 0.1 for l = 4 to 8 at D 3.55 (l = 8 is -0.178).
- Step 2 expectation (the input carries the fall in the Kodama energy): WRONG. The outflux carries most of it there.
- Step 3: met for turns, time inside, compactness, c, ring end (3.45 to 3.475). WRONG for the echo, which peaks near D 3.7 and is shorter at 4.

## Step 4, comparison with the other branch (2026-12-29 19:14 UTC, written before the run)

- Quantity: their flux column (-F(1)/E, weight c x^p, p = 0, 1, 2) against the same ratio from my discretization, and their
  leading Re lambda at D 3.45, 3.55, 3.6 against my rates.
- Bar: rates within 0.005; flux ratio within 0.01. Expect all to pass, within 3e-3.
- Control: --mutate=weight (weight 1 in place of c) must fail.
- Expect the split at p = 0 to give the input a share of the fall of 2 Re lambda (3.4 to 3.6, l 2, 4, 8) under 15%, far below
  my a^-2 (19 to 29%) and flat (32 to 42%) weights. Time: under 3 min on 4 processes.

## Item 2, forecasts, written 19:25 UTC, before any run at l = 32

law,l,D_end,constants,fitted_to
power,32,3.4923,A=0.1681 p=0.4982,l=8 and 16
log,32,3.4893,K=0.5675,l=16
power,64,3.4836,A=0.1681 p=0.4982,l=8 and 16
log,64,3.4811,K=0.5675,l=16
power,128,3.4775,A=0.1681 p=0.4982,l=8 and 16
log,128,3.4762,K=0.5675,l=16
log constant at known l,2,3.5511,K=0.2063,
log constant at known l,4,3.5397,K=0.3852,
log constant at known l,8,3.5212,K=0.5038,
log constant at known l,16,3.5044,K=0.5675,

Expectation: the constant of the log law still rises at the known l (0.21, 0.39, 0.50, 0.57), so the log law from l = 16
should put the end a little low at l = 32. My guess is D_end(32) between 3.488 and 3.494, D_end(64) between 3.478 and
3.487.

## Item 2, zero search, 19:34 UTC

About 45 minutes (l = 128 at 9600 points is the slow one). l = 8 and 16 should land within 0.0005 of 3.5212 and 3.5044; l = 32
below 3.5, since the rate there is -0.157 at D = 3.5.

## Item 1, momentum constraint, written 19:35 UTC before looking

Bar at each node x, from the state's own last harmonics. T_f(x) is the sum of |f_k(x)| over the top eighth of the kept
harmonics. bar(x) = |omega| M T_a + (c a / x) (max|p| T_p + max|m| T_m). The first term is what dropping the harmonics
above M does to d a / d theta, the second what it does to the product c a (p^2 - m^2) / 2x.
Expectation: |residual| <= bar at every node of every state; at D 3.4 and 3.5 the residual falls from M 160 to 192 to
256, by at least a factor 3 from 160 to 256; more than half of the residual's power is in the top quarter of harmonics.

## Inner edge at l = 128, written 20:37 UTC
Re at D 3.476215, N 9600: x_in 0.025 and 0.035 agree within 1e-3 and differ from 0.05 (-0.000019) by about -0.023, so 0.05 is too far out. About 8 min.

## Scoring the inner edge forecast and the rerun, 21:13 UTC
Edge: right, -0.02268 +- 0.00002 for x_in 0.0125 to 0.042 against -0.000019 at 0.05 (lobes_edge128.log).
Rerun of zeros with x_in 0.035 at l 128: l 8 to 64 unchanged, l 128 ends at 3.47575 +- 0.00002, edge shift below 5e-5. About 70 min at 3 processes.

## vector type (written 2026-12-29 21:25 UTC, before the run)

`rates --field=vector`, 56 jobs, 2 processes: 25 min (l=8 took 19 s, l=12 95 s).  Exit 0.  The ends agree with the given copy
within 0.0002: vector 3.4776, 3.5166, 3.5238, 3.5221, 3.5173, 3.5093, 3.5035 and test 3.5511, 3.5462, 3.5396, 3.5288, 3.5210,
3.5108, 3.5043 for l = 2, 3, 4, 6, 8, 12, 16.

zeros rerun, scored 22:26: l=128 3.47575 (forecast 3.47575 +- 0.00002), l=8 to 64 unchanged, largest shift 1.0e-5 (< 5e-5). Right.

## above each end (written 22:27, before the run)
`above`, 2 processes, 30 min: every leading rate negative, exit 0; `--mutate=below` exit 1; `zeros --l=64 --mutate=edge` exit 1.

## scores, 23:10 UTC
vector: right. Exit 0; the ends equal the given ones to four decimals. About 13 min against 25 forecast.
above each end: right. All 17 leading rates negative, exit 0; `--mutate=below` exit 1; `--mutate=edge` exit 1. 40 min against 30 forecast.
