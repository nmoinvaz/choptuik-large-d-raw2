# facts (written during the review; each from a script output in ~/outlogrev/t or runs)
- eqs: 11 sympy checks ok (exit 0); --mutate=e exit 1; --mutate=hprime exit 1.
- resid in-band (harmonics<=M), max over 5 bands, all seven states: r1 <= 6e-13 (D7.5 N132; others <=4e-13), r2 <= 5e-11 (at the first Gauss point U~1e-6; LD noise N^2*eps), cone r5 in-band: D12 1e-13, D10(s5) 1.3e-10, D8.5 8e-12, D8 3.5e-11, D7.5 1.5e-11 (identical N132/N148: aliasing of G=2M), D6(s3) 3.4e-9.
  r3 (E eq) <= 1e-12, r4 (c eq) <= 3e-15. Out of band (harmonics>M): r1 1e-10..5e-6, r2 2e-8..3e-4 (largest D6 s3) = truncation in theta.
- Newton residual of the program at the stored state: 3.5e-24 (D12), 1.5e-21 (D7.5 N148): converged.
- N92 state at D8.5 (period error 7.4e-8): my in-band residual 1e-11, same as N116: the residual does not see the period error.
- constraint K: D12 4e-12, D8.5 2.3e-10, D8 1e-9, D7.5 5.2e-10 (N132 = N148 digits), D10s5 3e-9, D6s3 1.2e-7 ; terms 0.1..0.6.
- p: D12 12.33, D10s5 13.01, D8.5 9.88, D8 9.51, D7.5 9.12, D6s3 5.87 (notes: 12.3,13.0,-,-,9.1,5.9). rho U q_U uniform in theta to 1e-5 (n1 maps).
- outer end slow min: D12 (plain map) -0.0474 (ENTERS), n1 states 0.052..0.074; fast min 1.12..1.26; cone speed <=2e-8 (D6), 1e-10 else. program 'leave' agrees 7e-6 (lattice).
- D8.5 M65: N 92 100 108 116 124 132: 5.4476327625820 5.4476328279972 5.4476328355046 5.4476328363237 5.4476328363166 5.4476328363495 (noise 3e-11; Newton tol)
- D8.5 N132: M 41 49 57 65 73: 5.4476109141684 5.4476327810632 5.4476328379766 5.4476328363356 5.4476328362701
- radial tail (45 digits) a_N: N92 1e-22, N100 1.2e-24, N108 2e-26, N116 6e-28; error ~ 7e3 sqrt(tail_N) (D8.5); check D7.5 N132 tail 1.7e-25 -> 2.9e-9 vs observed step 2.45e-9
- harmonics ratio per +8: D8.5 y 0.062 z 0.072; D7.5 y 0.093 z 0.105.
- irregular fit D8.5 N116 p=9.88: alpha_fit ~1e-12 (noise), alpha_max <= 1e-10..1e-11 per part; at U=1.3: <1e-15. No algebraic floor above 1e-27 in the 45-digit coefficients.
- series comparisons: D12 -2.8e-8 (stale series), D10 -3.1e-10, D8.5 +9.2e-10, D8 +7.7e-9 (series errors 8e-8, 6.6e-8, 2e-6). RT D6 s3: mine 6.694770371217 vs RT 6.694770372137: -9.2e-10 (RT err 1.7e-7)
- D12 plain-map state period 3.8811168056290923 vs series J800 3.881116805639 (-1e-11) vs row 3.881116805972 (+3.3e-10, row error 3.4e-10)
- faults: tau, hprime, rho, dim, harm, period, e1, y2u all exit 1 at tol 1e-9 on D8.5 N116 (in-band residual 7e-1,7e-1,1.5,3e-6,3e-5,6e-7,2.8,32); baseline 1e-11.
- D7 (my runs, uend 1.3): M65 N132/140/148: 6.9083033075591 6.9083111860879 6.9083104227679; N148 M57 6.9083172183921, M73 6.9083102767793 (5.0 GB); N140 M57 6.9083171830132.
  author's (73,148) uend 1.2: 6.9083100732515 (hp/data/log_colloc_solves.csv); row (81,164) 6.908310122774. D7.25 (65,132) 6.9910...: 6.5991257176756
- D7.25 (73,132) STOPPED: small system 8e-20 vs error 8e-26 (too little precision).
- D10 walk (mine): (57,96) 4.5889315183178 (65,96) 4.5889315182920 (65,108) 4.5889315182681; row 4.588931518346. Newton noise ~5e-11.
- D12 walk (mine, n1): (41,80) 3.8811174952465 (57,96) 3.8811168053122 (8 steps, 7 LU, last 7e-10: no quadratic convergence; iterates wander +-7e-10); (65,96): wanders (3.88111680721, ...59983, ...68892, ...75138, ...6652, ...62086).
  author's D12 solves (hp/data/log_colloc_solves.csv): (57,72,n1) 3.8811168056349, (57,76, map1) 3.8811168056291, (57,84,n1)=row 3.8811168059720 (tail_N 3.6e-32 = dd floor), series 3.881116805639.
  => the D12 row's N step +3.4e-10 is double-double floor noise (N 84 worse than N 72), not truncation. true value ~3.88111680563(5).
- D6 s3 vs RT -9.2e-10; D8 tails_mp alpha_max 1.1e-7, field at U=1.3 1.2e-12; D7.5 N148 alpha_max 2.2e-8, 3.7e-13; D8.5 N116 2.0e-8, 1.4e-13.
