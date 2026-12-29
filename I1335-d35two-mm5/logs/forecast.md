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
