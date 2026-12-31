# GAPS: what would join the results on the DSS solutions into one picture

2026-12-31. Read: README.md, the papers, the findings, the notes, the data tables, and the unfinished branches (unreviewed).
Everything here is *numerical evidence* unless a line says otherwise, and none of it is reviewed. n = D − 2, k is the number of the solution,
Δ its echoing period, ω = 2π/Δ, x the mean over a period of 2(dφ/d ln r)² on the light cone, J = (n/2) x/(1 − x). Picture: [picture.svg](picture.svg).
Tests: [relations.py](relations.py), [relations.csv](relations.csv), [l2_near_zero.py](l2_near_zero.py), [one_line_check.py](one_line_check.py).

## Verdict

1. There is no single picture yet. There are **two regimes of one family**, and **light** is a third subject that touches them in one place.
2. **A new link, predicted first and then found.** The critical exponent and the nonspherical modes at large D lie on one line in ℓ:
   rate = 2 − ℓ − a₁(ℓ − 1)/n. So solution 2 must have a slow growing ℓ = 2 mode that our table misses. It is there, with a₁ met to 0.14 %.
3. This is the best lead for D = 3.973. At infinite D the ℓ = 2 mode has rate exactly 0, and its first step is minus that of 1/γ.
   Stored but unmerged rates seem to join it without a break to the mode that starts to grow at 3.973.
4. *Large D:* k counts turns of a phase. There is one growing mode per half turn, with or without an echo. That the count of modes is this number is not derived.
5. *Low D (3.3 to 6):* solutions 2, 3 and 4 share one reversal of the field and differ in the length of the quiet interval after it.
6. **The three counts are not one.** Phase turns and growing modes are the same whole number. Pairs of light rings are 1 + the whole small oscillations of light
   in half a period. That number follows Δ, and equals k only near D = 3.05.
7. The coordinator's line for the growing modes is **two lines, one mode apart**: a numbering clash had joined them. Its slow drift is the angle of one known factor, and it stops near k = 125.
8. "Even steps" of the period are no law. At D = 4 the steps are 3.629 and 3.687. They rise with k from D 4 to 8 and fall from 10 to 19.
9. The Cauchy horizon, and what a tuned collapse ends on, are joined to nothing yet.
10. First to do: gap 1 (merge and check stored rates) and the first step of gap 2 (compare three stored solutions at D = 4). Both need little computing.

## A. Coverage

Each cell: the D where it is known, and how surely. **P** proved or certified, **2** two programs, **1** one program, **u** unreviewed, **—** nothing.

| quantity | solution 1 | 2 | 3 | 4 | 5 to 11 | 12 and up |
|---|---|---|---|---|---|---|
| period Δ | 3.0000056 to 10⁵ **2**; exists for D ≥ 175 and ∞ **P** | 3.00005 to ∞ **2**; exists for D ≥ 10,002 and ∞ **P** | 3.0017 to ∞ **2**; exists at ∞ **P** | 3.9 to ∞ **2** | from 6 (5, **u** below 6.25), 7.4 (6), 9.3 (7), 11.6 (8), 18 to 20 (9 to 11) to ∞ | 51 at ∞, up to 125; a few at D 48 to 1002 |
| growing spherical modes: count | one: D ≥ 772 and ∞ **P**; 3.003, 3.5, 4 to 61 **1** | three: ∞ **P**; 4.13, 18 to 2900 **2** | five: ∞ **2**, 24.5 to 2055 **1**; at least five at 4 | seven: ∞ **2**, 30.5 to 2900 **1**; at least seven at 4 | 2k − 1 at ∞ **2**; 5 also at 35 to 2200 | 12, 15 at ∞ |
| their rates | 3.00001 to ∞ **2** | 3.73, 4.13, 8, 12 to ∞ | 4, then **nothing from 4 to 24** | 4, then **nothing from 4 to 30** | above D 35 to 75 only | ∞ |
| critical exponent (needs one growing mode) | 3.00001 to ∞ **2** | none | none | none | none | none |
| scalar type, ℓ = 2 | 3.4 to 10 **2**, 55 to 10⁴ **1**; 10 to 55 only in the kit **u** | 10⁴, 2002 **1**; 142 to 1002 today **u**; near 4 running | **—** | **—** | **—** | **—** |
| scalar type, other ℓ: where growth starts | ℓ = 3 to 10 **2** | ℓ = 3, 4 at 10⁴; near 4 running | **—** | **—** | **—** | **—** |
| vector and tensor type | 3.2 to 10, 45 to 10⁴ | ∞ and 10⁴ | **—** | **—** | tensor, 6 and 7 at ∞ | **—** |
| light rings and their ends | 3.044 to 3.4627 **2**; end certified for the stored field | 3.005 to 3.7412 **2** | 3.006 to 3.8704 **1** | none at 5 to 16; one pair at 3.9 **u** | none for 6 at 7.4; else **—** | **—** |
| test waves: where growth ends | ℓ = 2 to 128 **2** | ℓ = 2 to 32 **1** (ℓ = 8 **2**) | ℓ = 16, 32, second program disagrees | **—** | **—** | **—** |
| averages on the past light cone (x, J) | 3.0000069 to ∞ **2** | 3.2 to 16, ∞ | 3.2 to 64, ∞ | 4, 5.2 to 74, ∞ | from 6.3 to 98, ∞ | ∞ |
| Cauchy horizon exponent | 3.075 to 150 | 3.2 to 120 | 3.2 to 100 | 8.5 to 74 | from 11 to 98 | **—** |
| what a tuned collapse finds | itself, D 4 (published), 12, 20 | leaves it after two periods or so at D 12 and settles nowhere **u** | **—** | **—** | **—** | **—** |

**Empty cells next to full ones**, in the order in which they matter:
- rates of solutions 3 and 4 between D 4 (all real) and D 24 or 30 (pairs);
- ℓ = 2 of solution 1 from D 10 to 55 (the numbers exist, outside main);
- every nonspherical mode of solutions 3 and up, and of solution 2 from D 6 to 142;
- light rings of solution 4 below D 3.9, and of solution 1 below 3.044.

## B. Relations tried

`python3 relations.py` repeats all of them. With `--mutate=shuffle` the solutions' numbers are exchanged, and all eight tests that use them fail.

| # | relation | free numbers | tested on | outcome |
|---|---|---|---|---|
| R1 | at large D: rate(ℓ) = 2 − ℓ − a₁(ℓ − 1)/n | 0 | solution 1, ℓ = 2, 3, 4, 6: within 0.01 %. **Solution 2, ℓ = 2 and 3, predicted before the run: −0.14 % and −0.05 %** | holds |
| R2 | the action −Re ν(iω) of the averaged mode equation goes up by one per solution | 0 | all 59 stored solutions from 2 to 100 | holds: k − 1.265 at k = 2, k − 1.068 at 100 |
| R3 | w = (1 − x)Δ/2 is the same for solutions 2, 3, 4 at one D | 0 | 11 dimensions, 3.3 to 30 | within 3 % from D 3.3 to 6; fails above 7; solution 1 is 19 % lower at D 4 |
| R4 | the step of the period at one D is constant | 0 | 9 dimensions, 3.9 to 16 | fails: a flat minimum in k |
| R5 | the number of small oscillations of light in half a period is a straight line in Δ | 2 per D | solution 3 from 1 and 2, five D, two averages | within 2.6 % to D 3.35, 5 % at 3.4. A line in k misses by up to 10 % |
| R6 | the lowest pair becomes real at one k/n | 0 | solutions 7, 9, 10 | 0.1375, 0.1376, 0.1377. The rival, one value of Δ/Δ∞, drifts by 0.9 % |
| R7 | near D = 4 the j-th slowest mode grows by the same factor per period in every higher solution | 0 | solutions 3 and 4, j = 1 to 4 | 2, 3, 5 and 6 %. Two solutions at one D |
| R8 | the step is one oscillation of the static scale-invariant solution, 2π/√(2n − n²/4) | 0 | D 3.5 to 6 | **refused.** 3.629 against 3.628 at D 4 is chance: 2.62 against 3.24 at D 5 |
| R9 | nonspherical modes start to grow at a simple fraction of ω | 0 | ℓ = 3 to 10 | **refused.** ℓ = 2 has 0.3334, the others 0.53, 0.53, 0.49, 0.42, 0.28, 0.10 |
| R10 | the end of a light-ring pair: half a turn more per solution; 4 − D halves | 1 | lower pairs | undecided, and solution 2's extra pair does not fit |
| R11 | toward D = 3 the period rises steeply, 1 − x does not | 0 | 56 dimensions, D − 3 from 6.9×10⁻⁶ to 4.9×10⁻⁵ | Δ 2.05 to 2.29, 1 − x 0.755 to 0.758 |
| R12 | growing modes M against the phase, with and without an echo (the coordinator's line) | 0 | 60 solutions, 22 mode counts, 14 cases at finite D, solutions 110 and 125 | **two lines, one mode apart**, below |

### R1 in full: the relation that predicted something

- At infinite D the scalar-type rate is 2 − ℓ for solution 1. This belongs to the rule about rates shifted by two (**on hold**).
- [L2_MODE.md](../../choptuik-large-d/notes/L2_MODE.md) section 9 shows, with named hypotheses, that the ℓ = 2 rate starts with minus the slope a₁ of
  the growing mode of rate 2, the one that gives γ = 1/λ. It checked solution 1. I see nothing in the argument that singles out solution 1.
- F1264 has a₁ for solutions 1 to 7: +3.03, −0.47, −3.66, −6.67, −9.57, −12.38, −15.12. **Only the first is positive.**
- So the prediction for solution 2 was a real ℓ = 2 rate of +0.4727/n: growth. `mode_scalar.csv` keeps only the three rightmost rates and does not show it.
- Found with the unchanged program, started next to 0 (about 8 seconds a case, float64, 42 to 54 powers agree):

| D | 10,000 | 2002 | 1002 | 702 | 502 | limit by a line | predicted |
|---|---|---|---|---|---|---|---|
| ℓ = 2: rate × n | +0.4432 | +0.3279 | +0.1862 | +0.0669 | −0.0895 | 0.4720 | 0.4727 |
| ℓ = 3: (rate + 1) × n | +0.8464 | +0.4529 | | | | 0.9448 | 0.9453 |

- It grows above D ≈ 600 and decays below. Beside it the known pair 0.207 ± 1.187i still grows at D 142 (0.187 ± 1.188i, [l2_pair.csv](l2_pair.csv)).
- So at large D solution 2 has three growing ℓ = 2 modes, not two. For solutions 3 and up the same is expected. Solution 3 was tried and is **undecided**:
  float64 does not resolve it, the rates scatter with the number of powers.
- Controls: another solution's a₁ misses by 116 %. With the coupling to the metric dropped no mode passes the constraints.

### R12 in full: the coordinator's line, taken apart

The forecast is [forecast_line.md](forecast_line.md). M is the number of growing modes, F the field's rate at the center, e = (1/π)[arg Γ(1 + iω) + ω ln(2θ₀/ω²)].

1. **The line joins two numberings.** `no_echo_phase.csv` calls r = 1 number 1. `no_echo_modes.csv` calls it j = 0 and finds no growing mode besides the shift of time.
   `one_line.py` takes the count from one and the number from the other. Without an echo number q has **q − 1** modes, not q.
2. **What is forced.** With an echo ⟨F²⟩/2 + e is twice the phase of the period condition plus 0.5000, in all 60 solutions (spread 10⁻⁷). So the step of 2 per solution is the
   condition itself. Without an echo r²/2 = q − 5/4 + … is the phase rule of F1133. The match "echoing k with no-echo number 2k − 1" follows from these two.
3. **What is not forced:** the two mode counts. They say that each half turn of the phase adds one growing mode, in both families.
4. **The two remainders do not meet.** M − phase is −0.50, −0.32, −0.22, −0.15, −0.11, −0.07, −0.05, −0.03, −0.01 for numbers 1 to 9 without an echo, and goes to +1/4.
   With an echo it is +0.70, +0.78, +0.83, … +1.05 at k = 10. At the same phase the echoing solution has one growing mode more (differences 1.01, 0.93, 0.90, 0.89).
5. **New counts** (`no_echo_modes.py --count`, under two minutes each): numbers 7, 8, 9 at infinite D have 6, 7, 8 modes, number 5 at D 12 has 4, number 4 at D 22 has 3.
   For number 8 the winding holds two rates more than the search on the real axis shows.
6. **Finite D.** Without an echo J takes the place of r²/2, and the line holds down to D = 3, where M − J = −1/2 for every number. With an echo ⟨F²⟩/2 + e fails (remainders 1.2 to 2.2), but
   the phase condition of that D holds it: solutions 2 to 5 lie within 0.05 of the value at infinite D at the same ω. Solution 1 is off by 0.26 at D 10.
7. **The drift** is the angle of the tail's own factor (LADDER_LAW.md), within 0.04 turn from k = 8 on: 1.095 against 1.086 at 12, 1.254 against 1.254 at 20, 1.379 against 1.374 at 28.
   That factor comes from three waves of the field meeting through the metric's nonlinear answer (*formal*, first order).
8. **It stops.** Per five solutions it adds 0.039 at k = 50, 0.010 at 95, 0.001 at 118: 1.8459, 1.8588, 1.8626 at k = 100, 110, 125. The last two were forecast (1.861 ± 0.003,
   1.867 ± 0.008). The first-order factor turns once per 21.8 in ω, so I expect a slow oscillation and no limit. That it comes down again is not seen yet.

### R3 in full: why the higher solutions look alike at low D

- The identity Δ = 2w(1 + 2J/n) is known (1 − x = 4πμ/Δ in Reiterer and Trubowitz's coordinates). w is the exponent that the light-cone ray collects
  in half a period, and J is the number that the phase condition fixes at large D.
- In the quiet intervals 2(dφ/d ln r)² is close to 1, so they add almost nothing to w. Only the reversal of the field counts.
- D = 4: w = 1.0575, 1.3045, 1.3155, 1.3172 for k = 1 to 4. So solution 1 is the odd one, and 2, 3, 4 share one reversal. The periods show the same exception:
  solution 1 leaves the common line below D ≈ 6 (F1243).
- With w fixed, the step of the period is (4w/n) times the step of J. J goes up by 2.0 per solution at D 7 to 10, but by 1.32, 1.35, 1.39 at D 4.
  **Why less than 2 there is the open point.** The leading phase condition gives 2.
- At leading order the period law gives w√n → 2. The data have 1.86 at D 4, 1.94 at D 6 and 2.00 at D 8 (highest solution solved).

### Known mechanisms elsewhere

- *Pairs of rings.* Every whole number between 0 and the rotation number of the stable ring should give a pair of fixed points of an area-preserving twist map: the Poincaré–Birkhoff
  theorem. Its textbook form (an annulus, at least two fixed points) was confirmed in a search. That its hypotheses hold here is not checked.
- *Quiet intervals.* The exponents of the static scale-invariant solution (γ² + nγ + 2n = 0) are those of Kol's double cone (s² + ns + 2n = 0,
  [KOL_MERGER.md](../../choptuik-large-d/notes/KOL_MERGER.md)). They are complex below D = 10. [EVEN_SPACING.md](../../choptuik-large-d/notes/EVEN_SPACING.md) has the
  same polynomial and does not say so. Nothing in our periods changes at D = 10, so it is a shared equation and not an explanation.
- *n/2 in three places.* The limit rate D/2 − 1 of waves on a stable ring, the rate at which the exponent (n/2 − λ)/(1 − x) at the cone is 0, and the pole
  of the relation for the static solution are one statement: along a light ray a wave falls like r^(−n/2).
- Three web searches were made. None gave a theorem for the mode count, or for ℓ = 2.

## C. Contradictions, leaps, disagreements

**Wrong or outdated in main**

1. `findings.csv:1076` (F1158) gives solution 2's rates at D 4.13 as 0.655, 1.036, 1.685 "per unit of log scale". Those are rates in RT's time
   (`solver/rt/data/rt_modes.csv:118`, column `rate`). λ is 1.109, 1.753, 2.851. F1176 and F1331 quote λ, so the three findings cannot be compared as written.
2. `findings.csv:1199` (F1281): the step "falls throughout at D 19 and below". It was tested from D 10 up. At D 8 it rises: 1.04156 (4 to 5), 1.04310 (5 to 6),
   and at D 7: 1.36157, 1.36998 (3 to 4, 4 to 5). `notes/EVEN_SPACING.md:54` ("negative for D ≤ 19") has the same slip, four lines after its own D 8.5 row.
3. `proof/A_all_modes_scalar.md:16` and `:119` and `findings.csv:1123` (F1205): of solution 2's scalar modes only the pair at ℓ = 2 is listed as growing. A real one grows too (R1).
4. `findings.csv:1161` (F1243): even steps "to 1.4 %" from D 4 to 20. Solution 4, solved later, makes it 1.6 % at D 4 (3.6287, 3.6865).
5. `paper/light/main.tex:112`: "Nothing is computed between D = 10 and 45, nor for ℓ = 2 between 4 and 5". `solver/newmath/why_two_zero.csv` has
   D 4.25, 4.5 and 4.75 (the rate is zero at ℓ₀ below 2, so ℓ = 2 decays), and the kit has rates from 4.25 to 56 (unreviewed).
   `proof/A_all_modes_scalar_grid.md`, verdict: "no state exists between 10 and 30", but `hp/data/states` holds many.

**Two notes disagree**

6. The solutions without an echo are numbered from 1 in F1120, F1133, F1134 and `no_echo_phase.csv`, and from 0 in `notes/NEW_MATH.md:326`, `no_echo_modes.csv` and
   `notes/CONNECTION_LAWS.md:22` ("j − ¼", which is q − 5/4). No note says so. The coordinator's line fell into this gap (R12).
7. `notes/PULL_STRENGTH.md` (F1293): the lowest pair follows Δ/Δ∞. F1283: it follows k/(D − 2). From solution 7 on only the second stays constant (R6).
8. `notes/CONNECTION_LAWS.md:29` fixes λ up to multiples of iω, line 192 of the same note up to 2iω. The second needs the symmetry after half a period. The note should say which one a table uses.
9. `README.md:271` counts solution 1's modes at "D = 3.003 and at six dimensions from 4 to 61". F1336 added D 3.5.
10. `notes/LIGHT_TURNS_COLLAPSE.md:69`: 11.524 half turns at D 3.475. The coordinator's own search found 11.543 (queued, not merged).

**Leaps**

11. *"One scaling function joins infinite D and D = 4."* Not shown. At D 4 (k/n from 1 to 2) the step × n^1.5 is 10.3 and 10.4, and F has slopes 13.2 and 13.9 there.
12. *"k pairs of light rings at D 3.05"* reads like a law. Solutions 2 and 3 have one more pair below 3.05, and solution 3 loses it again at 3.006 (RING_MAP.md section 6).
13. *"The ℓ = 2 mode starts where light can circle."* No. The ring formula puts test waves with ℓ = 2 at 3.600 (solved 3.551), and gravity's own ℓ = 2 starts at 3.973.
14. *The rule for k − 1 pairs* (branch moderule) needs −Re ν(iω) between k − 3/2 and k − 1/2. Up to k = 100 it is. But the distance to k falls from 1.265 to 1.068,
    nearly in proportion to ω at the end. Carried on, it would leave the window for k near 1000. So the averaged equation with the closed-form center may not be the full reason.
15. *The resonant drive* (branch ringswing) explains the 2/3 power. Its number for the ends is 0.04 to 0.05 low, and its blind forecast for solution 4 was 0.11 off.
    The last ends of neighboring solutions are 0.06 to 0.28 apart, so it does not yet predict where a pair ends.
16. *Seven modes at D 4* for solution 4, and five for 3, are lower bounds: complex rates were not searched (branch count4 is at it).

## D. The gaps, ranked

Ranked by what closing them would join, per effort. Tasks that already run are named, so that none is started twice.

### 1. Is the ℓ = 2 mode that starts to grow at D 3.973 the one with rate 0 at infinite D?
- **Joins:** the critical exponent, the shift of the center and the nonspherical instability of Choptuik's solution, on one line of modes from D = ∞ to 3.4.
- **Known:** the start, −3.0325/n, equals minus the slope of 1/γ (R1). The kit has the ℓ = 2 rates at about 100 dimensions from 3.4 to 10,000 (`n3/gap1060/draw_map3.py`).
  There the mode is real down to D ≈ 32, meets a second real one, and goes on as the pair that crosses zero at 3.973.
- **Smallest step:** move those rates into main, with a second program at D 8, 12, 20 and 40. Then expand the pair around D = ∞ with its sum and product, as
  `solver/inner_conv/large_d_rates.py` does for the spherical pairs. Does 3.973 come out without a fit?
- **Ruled out if** the line breaks between two stored D, or if the resummed pair misses the stored rates at D 10, 6 and 5.
- **Expect trouble** near D 5.9 to 6.07, where the pair locks to the period for a short stretch. A resummed series may lose its digits there.
- **Tools:** `mode_scalar.py`, `cone_match.py`, `grid_mp.py` (kit). **Size:** the series of solution 1's period took 49 minutes on 3 threads (DERIVED_PERIOD.md). No time is logged for ℓ = 2.

### 2. The solution with an endless quiet interval, at one low D
- **Joins:** the nearly even periods, the equal w, the slow modes that repeat per period, and the light oscillations that follow Δ. All four say the same: higher solutions
  differ only in the length of the quiet interval. The object behind them, k → ∞ at fixed D, has never been computed.
- **Smallest step:** minutes. Lay the stored solutions 2, 3 and 4 at D 4 on each other with the reversals aligned. Do the reversals agree, and
  does the difference shrink from 3 to 4? Then solve for one reversal alone, from +1/√2 at early to −1/√2 at late time.
- **Predicts, if right:** w(4) = 1.3175 ± 0.0005, and a last end of light rings for high k. The three known ends extrapolate to about 3.98, below 4.
- **Ruled out if** the aligned reversals do not converge, or if the quiet interval drifts so that no limit exists (STEP_FIXED_D.md saw 13 % drift per unit of time).
- **It must also explain** why J goes up by 1.35 and not 2 per solution at D 4.

### 3. Is Choptuik's solution the only one with a range of D where all nonspherical modes decay?
- **Joins:** the sign of a₁ (positive only for solution 1), the count of spherical modes, and what a collapse without symmetry can find.
- **Known:** solution 2 has three growing ℓ = 2 modes at large D (R1), and its pair still grows at D 142. A search near D 4 **runs** (branch sph2).
- **Smallest step:** solution 2, ℓ = 2, from D 142 to 6 with `mode_scalar.py` and the 160-bit grid program. Then solution 3 at D 10⁴ in more digits, where a₁ predicts +3.66/n.
- **Outcomes:** the pair decays somewhere between, or it never does. **Size:** 8 to 27 seconds a case in float64 (today). Solution 3 needs more digits.

### 4. Where do the second and third pairs of growing modes become real?
- **Joins:** the pairs at infinite D with the five and seven real rates at D 4. Only the lowest pair has been followed to its meeting.
- **Forecast from the stored rates, unsafe:** the second pair meets near D 15 for solution 3 and D 18 for solution 4 (k/n 0.18 to 0.33 over ten fits).
- **Smallest step:** `large_d_rates.py meet` on the second pair of solutions 3, 4, 5, with the series already stored. Then one solve on each side.
- **Ruled out if** k/n at the second meeting is not steady with k, or if a new pair forms between D 4 and 24.

### 5. Why does each half turn of the phase add one growing mode?
- **Joins:** the period condition and the mode count, for solutions with and without an echo (R2, R12). **Runs** for the echoing ones (branch moderule), which says that its last step is not derived.
- **Smallest step:** the case without an echo first. There is no tail, no drift, one real condition and a proved phase rule (F1133), and nine counts fit. Show q − 1 there.
  Then the extra mode of an echo, and the same integral at finite n: does it give the meeting at k/n = 0.1377?
- **Ruled out if** number 10 or higher without an echo has another count, or if the offset of leap 14 leaves its window where the solved count is still 2k − 1.

### 6. What does the metric's answer do to a nonspherical wave?
- **Joins:** two failures of the test field. It puts ℓ = 2 at 3.551 and not 3.973, and at finite D it never lets the lowest pair meet. In both the terms with
  derivatives of the perturbed metric carry the difference (WHY_TWO_LOBES.md section 3; term `lop` in MODE_REACTION.md section 6).
- **Smallest step:** the map from a test field to a full perturbation, proved for ℓ = 0 at finite D (F1289), written out for ℓ ≥ 2 with sympy. At infinite D it rests on
  the rule about rates shifted by two (**on hold**). Not for a paper.
- **Ruled out if** no such map closes for ℓ ≥ 2, because the metric then has waves of its own.

### 7. Does solution 4 have three pairs of light rings at D 3.3, or four?
- **Joins:** the count of rings with the periods. If light follows Δ (R5), solution 4 has 2.7 to 2.9 oscillations at D 3.3: three pairs. If it follows k: four.
- **Forecast, written before any solve:** three pairs at D 3.3, and the fourth ends between D 3.15 and 3.25.
- **Smallest step:** none new. An agent takes solution 4 below D 3.9 now (T_s4low.md). Then `light_rays_higher.py rings` on its states.
- **Ruled out if** four pairs are found at D 3.3.

### 8. Does 1 − x have a limit as D → 3?
- **Joins:** the unexplained rise of the period with the light cone. No limit of the period is in sight, while 1 − x stays at 0.757 ± 0.002 (R11).
- **Smallest step:** minutes. μ of the stored states of solution 1 below D − 3 = 6.9×10⁻⁶ (Δ up to 2.97), and of solutions 2 and 3 down to 3.00005 and 3.0017.
- **Ruled out if** 1 − x falls as steeply as Δ rises. It has already turned: its largest value, 0.7582, is near D − 3 = 1.1×10⁻⁵.

**Looked at and not ranked:** the conflict of the two programs on solution 3's waves (branch waves3 is at it), and which solution a tuned collapse ends on (cutpick is at it).

## E. What the one picture is

There is none yet. What the data support is two pictures of the family and a separate one of light.

- **Large D: a phase.** Solutions are the whole numbers of one phase condition, and each half turn adds a growing mode. Both live on k/n, with
  the lowest pair becoming real at 0.138 and neighbors crossing near 0.24 for high k. *Formal and numerical.*
- **Low D: a reversal and a wait.** From about D 6 down, solutions 2, 3 and 4 share one reversal of the field. The number k only sets how long the field stays
  near the static scale-invariant solution. Solution 1 has no such interval and is the exception everywhere. *Numerical, and only for k ≤ 5.*
- **Light.** Rings, their ends and the waves with large ℓ form one closed account. It needs the solution's metric and nothing else. Its only tie to the family is that a
  longer period holds more oscillations of light.
- **The bridge that is missing** between the first two is the step of J: 2 per solution at D 7 and above, 1.35 at D 4 (gap 2).
- **The bridge to γ** stands at large D only: 1/γ, the shift of the center and the ℓ = 2 mode lie on one line. If gap 1 closes, D = 3.973 is where that line,
  after a long way, comes back to zero. It would then be a consequence and no longer an isolated number.

## F. Least sure of

- That the ℓ = 2 line has no break from D = ∞ to 3.973. I read it from unreviewed rates of the kit, made by several programs that do not all overlap.
- Gap 2 as a whole: it extrapolates from three solutions at one D.
- R5 and R7: one test value per D, and two solutions.
- R1 for solution 3 and up. The first try failed for lack of digits, so "only solution 1" rests on the signs of a₁ and one tested case.
- Whether solution 2's nonspherical modes ever all decay. I went to D 142 only. My states below that left the true solution and were thrown away.
- That the drift of R12 turns back. Only its flattening is seen.
