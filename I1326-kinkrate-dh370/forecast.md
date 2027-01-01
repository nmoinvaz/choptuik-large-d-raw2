# Forecast, #1326 kinkrate (written 2027-01-01 13:17 UTC, before any run of this task)

Convention: s is the exponent of delta phi (phi ~ |1-X|^s), so H = phi + (2/n) X phi_X ~ |1-X|^(s-1). Rates per unit of s = -ln R,
multiplier over a half period h is (+-) e^(lambda h). a = kappa/h from flow_period_cone.csv.

| item | forecast |
| :-- | :-- |
| 1 | lambda = n/2 - a s, n = D - 2 (D 4: 1 - a s). The 1 is n/2 from the r^(-n/2) of a spherical wave; the sign is minus because rays leave the cone, so a kink of fixed v-width is stretched in 1-X. Sympy confirms the wave operator, the constraint orders and the transport law. Each mutation (plus sign, n/2 dropped, s-1 for s) exits 1. |
| 2 | half-period multipliers |m| = e^(lambda h), solution 1 (a 0.6139, h 1.7227): s 1.2: 1.57, 1.6: 1.03, 2.5: 0.398, 3.5: 0.138. Solution 2 (a 0.339, h 3.848, kappa 1.3045): s 1.2: 9.80, 1.6: 5.82, 2.5: 1.80, 3.5: 0.488. Agreement to 1e-3 relative for s >= 1.6 on a domain that ends at the cone; s 1.2 worse (1e-2) because Chebyshev holds y^0.2 of H poorly. A domain that passes the cone gives the same rate (the cone is a characteristic of the flow). Probability the formula is met by the evolution within 1e-2: 85%. |
| 3 | K far above 1/a in all programs (50 to 64; 80 to 320; 12 to 24 per domain), but all three hold analytic functions at the cone: no non-integer s. Sent to t5 at 13:12. |
| 4 | Read before writing this: growth_flow.csv has one complex pair per state at D 4 for solutions 5 and 6, Re lambda 0.0799 (s5 G2), -0.0064 (s5 G3), 0.2318 (s6 G2), 0.1601 (s6 G3). Inverted by s_eff = (1 - Re)/a this gives 6.53 (both solutions, G2) and 7.14 (both, G3): the same number for two solutions with a 0.1409 and 0.1176. That is an observation made before writing, not a forecast. Held-out forecast: the same relation on the G1 grid of solution 6 (s6_4_G1, nn 24, K 50): s_eff = 6.53 (24/30)^0.49 = 5.85, so Re lambda 0.31 (range 0.25 to 0.37) for solution 6, and the pair is absent or Re lambda above 0.17 for solution 5. Probability 40%: one point of the scaling in nn is a guess. |
| 5 | The counts 1, 3, 5, 7, 9, 11 are counts of discrete modes among perturbations with s above n/(2a) + 0 (no kink at the cone that grows); they stand in the class phi in C^s with s > n/(2a) (H in C^(s-1)), which the programs hold since K > n/(2a). They are not counts of all growing perturbations: for s < n/(2a) every lambda in (-inf, n/2 - a s_min) is a kink, growing where lambda > 0. |

## Addendum (13:20 UTC, before the growth_low_d runs of solution 6)

growth_low_d.csv has solution 5 at D 4 on grids a, d, e, each with several complex pairs; read before writing, inverted by s = (1 - Re)/a
with a = 0.14094: grid a 6.27, 6.49, 6.49; grid d 4.31, 6.12, 6.20, 7.13; grid e 6.08, 6.33. Held-out forecast: solution 6 (a = 0.117628)
on the same grids (growth_low_d.py rates s6_4_G3.txt 6 --grid=d|e|a) has complex pairs at the same s, so Re = 1 - 0.117628 s:
grid e: 0.285 and 0.255; grid d: 0.493 (the least smooth one), 0.280, 0.271, 0.161; grid a: 0.263, 0.237. Each within +-0.03 in Re, for
at least half of the listed pairs (40%: the pairs that appear depend on the solution's own functions, not only on the grid).
