# forecast.md: task srev (S of the closing test, #1326), written 2027-01-01 21:13 UTC, before any run of my own

Facts in hand when writing: hand.md (written before the code); cone_matrix.py `sweep_b` and `margin` read (the definition of the
sums, not run); the table of S by c of I1326-exmat-dh610/sw (S_float 5.19877e5 at c = 253, smallest over c 1.5022e5, margin
7.3754e5 at c = 253, 2.6 at c = 0); the group matrices (5.1 GB) are on dh610 only and not reachable from here (ssh host key).

## Design (may change; every change written below)

- Pilot: the groups' maps at the reduced size nc 150, k1 100 (their `cone_matrix.py group`, all 280 groups, about 1 CPU h), their
  sweep at that size, and my sweep from the definition in hand.md in double-double and ball arithmetic on the same U. If the
  full-size matrices become reachable, the same at nc 550, k1 400 for three values of c.
- Three values of c: the largest S_c (253), the smallest S_c (a quiet one), a window's end (145, the last group of the first window file).

## Forecast

| # | quantity | forecast |
|---|---|---|
| 1 | code against hand.md | differences: the norm is sup on E_eta* -> l1_eta* (0.95), T row and psi column not in S (0.7), Delta and the outside part not in S (certain) |
| 2 | S_float at nc 150 / k1 100 over S_float at nc 550 / k1 400 | 0.8 (range 0.5 to 1.05) |
| 3 | relative error of S_float against my exact-sum S (same U), at the three c | 1e-11 (range 1e-14 to 1e-8, probability 0.8) |
| 4 | first-order margin of their code at the pilot size, over that relative error | at least 1e6 (0.8) |
| 5 | abs-value products Q_c = sum_b km colsum | P(c,0)| |A| |J P(G,b)| | over S_c (the cancellation) at c = 253, full size | 1e9 to 1e14 (0.7) |
| 6 | margin / (u Q_c), the constant of their bound | between 1e2 and 1e4 (0.7) |
| 7 | the large margin comes from: cancellation in the sweep (abs-value products against signed), 0.7; the bound used (first order gamma of n and 2500 u terms), 0.2; size of the matrices (number of columns and groups), 0.1 |
| 8 | precision that makes the margin under 1% of S | u between 1e-19 and 1e-21, i.e. about 64 to 70 bits: long double or any double-double is enough (0.6) |
| 9 | a planted error is caught: one norm weight wrong (km with eta_a for eta*), one group left out | both change S_c by more than 1e-6 relative; both controls exit 1 |
| 10 | T row and psi column, if added to S | change S by less than 1% (0.5) |
| 11 | group-map time at nc 150 | 15 s (range 5 to 60) per group on one thread |
| 12 | a discrepancy with the notes found | 0.5 |

## Design as decided after the comparison (21:20 UTC, before my program ran)

"Their part" of S is the sweep: S_c = sum_b sum_j km_j sum_i |K(c,b)_ij| from the stored group maps U_a, the inverse A and the end
vectors. The maps U_a (and the end vectors vc, psi from the tangent class of the certified orbit) are inputs shared with their
code; my program (`solver/rt/s_review.py`) re-forms everything after them from hand.md: the scaling to eta* coordinates, the chains,
the bordered inverse, K(c,b) and the sums, in ball arithmetic (python-flint arb, 200 bits), plus a float64 run of my own code and a
double-double run of it. The groups' own error Delta (maps against the exact flow) is not in it.

Sizes: (a) pilot at nc 150, k1 100 with their group code on the same orbit (all 280 groups, one CPU h), my program on three c in balls,
full triangle. (b) the r1 set at nc 550, k1 400 when the checksums of both machines agree: c = 0 in balls (280 products), and c = 253 and the
window end in float64 and double-double on the b that carry the sum (decided from the float64 contributions, written down then).
Three c: the largest S_c of the table (253), the smallest of the table (a quiet one; found below), the end of the first window
file (145). The chosen c are not changed after looking at my values.

Pass criteria, written before the run: (i) my ball S_c agrees with their float S_c at the same size within the relative amount
margin_c / S_c of their code (that is their claim) and I report the actual relative difference; (ii) my float64 and their float64
S_c agree to 1e-9 relative (same algorithm, same bits of U up to the order of the sums); (iii) the ball radius of S_c is below 1e-12 S_c.
Planted errors (each exit 1, each with my ball or float64 S_c against their table at the same size, tolerance 1e-6 relative):
`--mutate=weight` (km_0 = 2 instead of 1), `--mutate=dropgroup` (U_100 left out of every chain).
Forecast for the controls: both give a relative change above 1e-4 (0.9); the weight error changes S_c by under 5% (0.8).
The proved double-double bound (|computed - exact| <= 2^-106 |sum| + 2^-143 sum |x y|, blocks of at most 127 columns) is checked on
one product P(c,b)[:, idx] = U_{c-1} P(c-1,b)[:, idx] of c = 253: exact (balls, 1000 bits) against dd_matmul; forecast: error
below the bound (0.95), at 1e-3 to 1e-1 of it (0.7).

## Pilot results so far, before the full ball run (2027-01-01 21:36 UTC)

The pilot set (nc 150, k1 100, 280 groups from their group code, 4 to 10 s each): their sweep gives S_float 5.1192e5 (worst c 253,
as at full size; full size 5.1988e5), smallest 1.4201e5 at c = 13 (full size 1.5022e5 at c = 13 as well), margin 2.02e5 at c = 253
(full size 7.38e5). Forecast 2 (ratio 0.8) scored: 0.985. The quiet group is therefore c = 13, the largest 253, the window end 145 (chosen
now, not changed). My ball run at 200 bits had ball radii above the values (the product of the abs-values grows by about 1e66 over the chain): 400 bits gives
radius 1e-52 on b = 1. So the run is at 400 bits. Forecast 3 scored on b = 1, c = 253: my float64 contribution is off by 1.5e-8, theirs by 1.1e-7 (forecast
1e-11: wrong by three orders).
