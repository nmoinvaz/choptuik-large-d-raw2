# facts.md: current values of the headlines (main 7f10e5653, read 2026-12-27)

Source paths are relative to `solver/inner_conv/data/` unless they start with `proof/` or `notes/`. "Room" is
(1 − Z)² / (2 C R) with C and R from the same JSON (the second program's CSV has Z2 and Y0: (1 − Z)² / (2 Z2 Y0)).
Each ± is the radius of the file's own enclosure.

## Solution 1 (first program: nk_box.py, nk_point.py, nk_fixed.py)

| range of D | e = 1/(D − 2) | Z | radius | room | Δ at the ends | file, key |
|---|---|---|---|---|---|---|
| 2002 to ∞ | [0, 1/2000] | 0.7009 | 6.14e-13 | 1474 | 1.649069145382 ± 2.92e-13 / 1.643893745125 ± 6.22e-13 | nk_box1.json: box, D, Z, radius, Delta |
| 771.23 (10026/13) to 2002 | [1/2000, 13/10000] | 0.8577 | 3.35e-11 | 7.7 | 1.6572993860 ± 2.24e-11 / 1.6490691454 | nk_box2.json |
| 299.6 (6292/21) to 771.23 | [13/10000, 21/6250] | 0.8824 | 2.45e-12 | 24.8 | 1.67821421736 ± 4.61e-12 | nk_box3.json |
| 200 to 299.6 | [21/6250, 1/198] | 0.9589 | 7.11e-13 | 10.2 | 1.695088752462 ± 5.21e-13 (D 200) | nk_box4.json |
| 175 to 200 | [1/198, 1/173] | 0.9626 | 6.03e-13 | 6.9 | 1.702296195606 ± 4.68e-13 (D 175) | nk_box5.json |

So: **exists for every real D ≥ 175 and at D = ∞** (box 1 holds e = 0). ρ = 41/1024 for all five. D = 175 and D = 150 each
alone: proof/A_all.md section 6 (and proof/A_points_review.md). D = 200, 300, 500, 1000, 10000, 100000 each alone:
nk_certificates.csv. The older records of boxes 1 to 3 (radii 6.14e-13, 3.35e-11, 2.45e-12) are the JSONs above; the later
runs have 8.26e-15, 1.31e-14 and 2.71e-13 (proof/A_finite_D.md section 6, cone_range.csv column r = 1.01 × those).

## Solution 1 (second program: nk_box_second.py, nk_box_second_wide.py, nk_second.py)

| quantity | value | file, key |
|---|---|---|
| D range | every real D ≥ 200 (e in [0, 1/198]) and D = ∞ | nk_box_second.csv rows 1 to 49 (e up to 21/5000, D ≥ 240.095), nk_box_second_wide.csv rows 1 to 3 (to e = 1/198) |
| rows | 49 (D ≥ 240.095) + 3 (D 200 to 240.1) = 52 | the two CSVs |
| largest Z | 0.9667 (rows 1 to 49), 0.9152 (wide) | column Z |
| least room (1 − Z)² / (2 Z2 Y0) | 1.37 (e = 2753/850000), 2.21 (wide, e = 7079/1485000) | columns Z, Z2, Y0 |
| ρ | 5/128 | column rho |
| D = ∞ | nk_second.py is the second program at D = ∞ (proof/A_all_second.md, reviewed in A_all_second_review.md); for solution 2 it closes only with its block in double-double (A_all_second_nk.md section 8, A_all_second_nk_review.md) | proof/A_all.md table rows 1 and 13, lines 573 to 576 |

## Reviews of solution 1 (by range)

| range | review file |
|---|---|
| boxes 1 to 3 of the first program | proof/A_all_box_review.md, proof/A_all_finite_review.md |
| D 200 to 299.6 | proof/A_all_box4_review.md |
| D 175 to 200 | proof/A_all_box5_review.md |
| second program, D ≥ 279.8 | proof/A_all_box_second_review.md (e in [0, 1/2000]), proof/A_all_box_low_review.md |
| second program, D ≥ 240.1 | proof/A_all_box_49_review.md |
| second program, D ≥ 200 | proof/A_all_box_second_d200_review.md |
| single D 300 to 100000, cone condition | proof/A_finite_D_review.md, A_finite_D_close_review.md, A_finite_D_cone_review.md |
| D 175 and 150 | proof/A_points_review.md |

## Growing spherical modes of solution 1

| quantity | value | file, key |
|---|---|---|
| range | **every real D ≥ 10026/13 = 771.23… and D = ∞: exactly one growing physical mode** (three right of Re λ = −0.1, one right of 1.5) | proof/A_all_modes_box.md; mode_box_left.csv, mode_box2…4_left.csv; mode_box_joins.csv |
| pieces on Re λ = −0.1 / largest column | 43 / 0.9661 (D ≥ 2002); 53 / 0.9657 (to 1113.11); 57 / 0.9668 (to 911.09); 61 / 0.9657 (to 771.23) | mode_box*_left.csv (columns near, high, wide) |
| pieces on Re λ = 1.5 / largest column | 17 / 0.7552; 17 / 0.9491; 18 / 0.9680; 19 / 0.9526 | mode_box*_right.csv |
| join of box 1 and 2 at D = 2002 | centers 1.49e-17 apart, radii 6.14e-13 and 1.31e-14 | mode_box_joins.csv |
| smooth (C^∞) modes | Theorem E holds for every real D ≥ 10026/13 | proof/A_all_modes_energy.md; mode_energy.csv (first row D 771.230769, box 2) |
| program / reviews | one program (mode_box.py); reviewed in A_all_modes_box_review.md (box 1), A_all_modes_box2_review.md (box 2), A_all_modes_box3_review.md (boxes 3, 4); smooth/energy in A_all_modes_energy_review.md | proof/A_all_modes_box.md |
| D = ∞ | three modes with Re λ > −0.1 (0, 1, 2) certified | proof/A_all_modes.md; mode_cert.csv |
| floating point, low D | notes/MODE_COUNT.md summary: D = 30 and 45, and D = 61 at one resolution, one physical unstable mode; D = 4 real λ only. The brief's "six dimensions from 4 to 61" is not a sentence of that note; I did not recount them | notes/MODE_COUNT.md lines 12, 60, 160 |
| solutions 1 to 10 at D = ∞ | solution n has 2n − 1 growing spherical modes, n = 1 to 10; certified for 1 and 2, else numerical evidence; 8 to 10 one program | notes/MODES_6_7.md; findings F1140; mode_field.csv has solutions 1 to 10 |
| solution 2 at D = ∞ | exactly three growing modes besides the two shifts (certified, modes in 𝒫) | proof/A_all_modes_cut.md 13 to 15; ball_final_review.csv |

## Solution 2

| quantity | value | file, key |
|---|---|---|
| range | **every real D ≥ 10002 and D = ∞** (e in [0, 1/10000]) | nk_box_solution2.json: box, D |
| Z, radius, room | 0.9093, 3.23e-15, 13.4 | same: Z, radius; (1 − Z)²/(2 C R) with C 2.10e12, R 1.46e-16 |
| ρ, J, M | 1/36, 90, 41 | same |
| Δ | 1.49771214554642 ± 5.96e-15 (D 10002), 1.49602278100774 ± 3.71e-15 (D = ∞) | same: Delta |
| program | one program (nk_box.py + nk_box_tau.py); no second program on the box; code and settings reviewed twice | proof/A_all_second_box.md; A_all_box_code_review.md, A_all_second_box_tau_review.md |
| at D = ∞ | one zero by nk_point.py (ρ 1/36), second program nk_second.py --dd closes on the same zero (ρ 1/48) | proof/A_all_second.md, A_all_second_nk.md, A_all_second_review.md, A_all_second_nk_review.md |
| notes/SECOND_SOLUTION.md | "From D = 10002 up its existence is certified" (lines 7 to 8): right | |
| third solution | D = ∞ only, ρ 1/56, nk_second.py --dd, Z 0.8956 | nk_third.json; proof/A_all_third.md, A_all_third_review.md |

## D = 100 (weighted norm H; #89), float64 unless said

| quantity | value | file |
|---|---|---|
| test | R = max(\|X′PF\|, λ‖(1 − P)F‖_w) < (1 − Z)² / (2 a† K Z̃₂ G²), G² = (1 + 1/λ)² for λ ≤ 1, 2(1 + 1/λ²) for λ ≥ 1 | proof/A_far_d100.md (Correction), proof/A_far_weighted_block.md section 7 |
| K | 88.55 / 44.72 (n ≤ 3J₀ + 40, far_weighted_quad.csv: 88.5536, 44.7185); **89.958 / 45.166** (sup over all n, certified, far_weighted_cert.csv K_all 45.16634, cert note 89.958 at (348, 235)) | far_weighted_quad.csv, far_weighted_cert.csv |
| Z (measured, M2 127) | 0.774 (λ 0.70), J₀ 90 | far_weighted_whole.csv |
| defect, stored centre c90_73 | \|X′PF\| 4.6e-13 (float64 X′), 4.838e-13 (balls, any X′ within 0.02) | far_weighted_defect.csv, far_weighted_defect_ball.csv |
| defect, refined centre c90_73r | \|X′PF\| ≤ 1.868e-16, ‖(1 − P)F‖_w ≤ 3.430e-16 (balls) | far_weighted_defect_ball.csv |
| M2 where the float64 contraction closes | 109 (J₀ 90), 115 (J₀ 45) | A_far_d100.md |
| M2 the certified strip (σ ≤ 0.19) needs | 160 to 168, Lm 210 to 225, N1 140: *numerical evidence* forecast | A_far_weighted_block.md section 5 and 7; far_weighted_block_forecast.csv |
| reviews | cert: A_far_weighted_cert_review.md; lemmas: A_far_weighted_lemmas_review.md; block (sections 1 to 6): A_far_weighted_block_review.md; section 7 and defect balls: none | |

## Cone condition (A_finite_D.md section 6)

cone_range.csv, rows `all`: box 1 m ≤ 1.53757, e m² ≤ 1.1789e-3; box 2 1.53590, 3.0537e-3; box 3 1.53450, 7.8296e-3; box 4
1.52558, 1.16603e-2; box 5 1.51783, 1.32731e-2 (D ≥ 175). ρ/(e m²) ≥ 3.016. |Y(0, 1)| ≥ 2.719. All ok = 1.

## Issues (GitHub API, public, read 2026-12-27)

| issue | state |
|---|---|
| #361 | open |
| #89 | open |
| #366 | closed 2026-12-26 12:39:34Z |
| #1076 | closed 2026-12-26 12:39:36Z |
