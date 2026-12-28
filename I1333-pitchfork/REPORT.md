# #1333 step 4: can a winding solution branch off an echoing solution? Report

Times by `uptime` (the system clock jumped by 7.5 hours at 16:51 on 2026-12-27, `clock_note.txt`): start 16:03 (`start.txt`), finished about 1 h 50 min later, inside the 4 h cap.

## Verdict

**No winding branch is found at an echoing solution, and none can start at solution 1 for D ≥ 10026/13 or at D = ∞ (certified, a corollary of `proof/A_all_modes_box.md`).**

- A branch needs a rate 0 in the opposite parity. The only one is the constant shift of φ. At D = ∞ it is the test field's exact eigenvalue −2 + iω (L = 0). It is simple (winding 1 at two radial scalings, solutions 1 to 7). Its image under the map of `A_all_modes_shift.md` is δφ = const, g = 0 (other entries 1.2×10⁻¹¹, 7×10⁻¹² of it). It moves no dφ, so it is absent from K, from hp's det M and from RT. It is a symmetry, not a branch. A branch would be its partner δφ = κτ + …, a double zero.
- The test field's other two copies, L = 1 and 2, are killed by the map. The shifts 0 and 1 and the physical mode 2 live in the solution's parity only.
- The corollary: the count's strip |Im λ| ≤ ω holds both parities (A_all_modes.md §1), its edge −0.1 is left of 0, and its three modes are real. So 1 − K has no zero at λ = iω, so det L(D) ≠ 0 (1.4). The theorem as written covers it; I quote its sentence in the note (3.2). The count is about dφ, which is what 1.4 needs.
- Rates (numerical evidence; the ± below is the spread of two block sizes, no error bound). D = ∞, nearest real opposite-parity rate below 0: −1.3817 (sol. 1), −2.0513, −1.59, −1.36, −1.19, −1.06, −0.93 to −0.99 (sol. 7). None above 0 besides the copies. Solution 1 in D: −1.3817 (∞), −1.3816 (10⁴), −1.3811 (2002), −1.3804 (1114), −1.3765 (500), −1.3470 (200), −1.3129 (150), −1.2274 (100), −1.106 or −1.149 (70, two boxes), then not followed. RT at D = 4: −0.8947. hp counts D 8.25 to 61: no zero right of Re λ = −0.06 to −0.15. No sign change in (−0.95, 2.95) at any D. No bisection was needed.
- Not covered: solutions 8 to 10 (the law states n8 to n10 are low resolution: period off by 5.4×10⁻⁶, 4.3×10⁻⁶, 1.3×10⁻⁴; n11 by 9.7×10⁻³; the copy L = 0 is lost on n8); solutions 2 to 5 at finite D (no states); D between 4 and 70; D < 4; complex opposite-parity pairs; branches far from the echoing solution.

## Branch `wip/i1333-pitchfork` (base 645e0ec79), patches in `~/outpitchfork/patches/`

| commit | what |
|---|---|
| acc660477 | `solver/newmath/winding_pitchfork.py`: scan, multiplicity, shiftmap, periods, table, check |
| 2b56a71a8 | `solver/newmath/winding_pitchfork.csv` (184 rows), the row in `data/csv_makers.csv`, `SOFTWARE.md` folder count |
| 20511d86b | `notes/WINDING_MODES.md`: section 3 (109 lines), 2.4 changed, header names the new script |

Raw output: `~/outpitchfork/I1333-pitchfork/` (README first line as AGENTS.md asks; 744 KB; copy to `choptuik-large-d-raw2`). The table is written from it: command in `data/csv_makers.csv`.

## Commands (exit code, decisive line)

| command | exit | decisive line |
|---|---|---|
| `mode_shift_review2.py numtest n1.txt --J=40 --M=41 --target=-2,ω` (the first probe; also −1,ω; 0,ω; −2,0) | not captured (a pipe); the program exits 1 on "FAILED" | −2+iω: "2 FAILED", wave residual 2.1×10⁻² (harmonic window 25), g = 0 at s = 0 passes; −1+iω and 0+iω: 5 FAILED (zero image); −2: PASS. The failure at −2+iω is the window: p is one entry (j = 0, μ = −1), 0.636, others 0.0 (`nt/tu_structure_n1_J30_M31.log`) |
| `winding_pitchfork.py shiftmap n1.txt --J=40 --M=41 --im=1` | 0 | other p 1.2×10⁻¹¹, g 7.1×10⁻¹² of the constant |
| same with `--im=0` (control) | 1 | "FAIL: the image is no constant", other p 1.0 |
| `mode_field.py spectrum nN.txt --J= --M= --line=-4.1 --top=1.08`, two blocks, N = 1 to 7 | 0 (s2, s3 first runs 1 on the near-top test; rerun with `--top=1.12` and `1.05`: 0) | `spec/sN/`, rates in 3.3 of the note; 14 runs |
| same on n8, n9 | 1 | copy L = 0 missed by 0.57 (n8); not used (`spec_unused/`) |
| `winding_pitchfork.py multiplicity nN.txt --J= --M= --list=` N = 1 to 7 | 0 each | winding 1.000000 at scaling 0.7 and 0.85, 1 listed eigenvalue inside |
| `multiplicity … --mutate=center`, `--mutate=double` | 1, 1 | winding 0, 2 |
| `winding_pitchfork.py scan STATE --shift=1` (K program), 11 D, boxes (36, 17) and (44, 17) | 0 | no sign change in (−0.95, 2.95); zero in (−2, −1): table in 3.3 |
| `scan --shift=0` (controls) | 0 | zeros 0, 1, λ_phys at D = ∞, 10⁴, 1114, 200, 45.05 |
| `winding_pitchfork.py periods` (all states) | 0 | `periods_Dinf.csv`, `periods_solution1.csv` |
| `winding_pitchfork.py table …` | 0 | 184 rows |
| `winding_pitchfork.py check` | 0 | 0 faults, 0 branch candidates |
| `check --mutate=swap`, `shifts`, `count`, `edge`, `rt`, `dict` | 1 each | 30, 42, 2, 9 candidates; 1 fault; 1 fault |
| `wrap_prose.py --since 645e0ec79`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check`, `check_csv_makers.py`, `check_la_sites.py` | 0 each | `final_checks.log` (it holds one early `wrap_prose` exit 1 from before the last re-wrap; rerun: 0) |

Forecast and score: `forecast.md`. I was wrong on time (15 min forecast, 90 min), on the movement of the rate (0.28, not under 0.2), and on the control bar (1e-2, not 1e-4).

## What is not done

- Solutions 8 to 10 and 11: the states of `~/inpitch/law_states/n8` to `n11` are not converged; needed are `s8h/s8_Dinf_M49_J170_a0.0205.txt` (raw `I1326-ninth-mm5`), `s9n0/s9_Dinf_M57_J170_a0.028.txt`, `s10_Dinf_M57_J250_a0.0171022.txt` (raw `I1326-s10-win2`).
- Finite-D states of solutions 2 to 5 (listed as missing). I made solution 1 states at D 150, 100, 70, 50, 45.05 with `conv.py go` (periods within 1×10⁻¹³ to 3×10⁻⁶ of the table; D 35 to 25 rejected, off by 3×10⁻⁵ and more) and solution 2 at 1000 to 200 (not used: at D = 1000 the K control's zeros 0 and 1 are off by 3×10⁻² and 9×10⁻³, at 300 they are not found).
- The rate of solution 1 is lost below D = 70: the boxes differ by 0.04 at 70 and no real zero is found at 50 and 45.05 (the rate sits next to the pole of K at L = −1, phase steps up to 0.19π). D 4 to 70 has no rate (RT D = 4 has one; hp has counts at 8.25 to 61).
- A winding count of det(1 − K) round a box at D = ∞, 50, 45.05: tried and not interpretable (the control gave 3 zeros where my pole count expected 2). The subcommand was removed (`windows_not_used/`).
- Transversality of a possible branch, and complex opposite-parity pairs.

## Anything wrong in the notes (reported, not fixed)

1. `mode_field.py` docstring and `notes/MODES_6_7.md`: "the test field also has −2, −1, 0 at Im ±ω, which are no spherical modes". True for L = 1 + iω and 2 + iω, which the theorem excludes. The theorem does not exclude L = iω (its list is λ ≢ 1, 1+iω, 2+iω), and there the map gives δφ = const: a mode of (δφ, g), none of K. `A_all_modes_shift.md` "The three known rates" omits it.
2. `mode_pilot.csv`: the rows at D = 45.05, J = 24 and 30 count 2 and 3 in Im 0.5 to 1.5 ω; J = 44 and 54 give 0. Nothing says the small J are unresolved.
3. `hp/data/modecount_D45.0507_M32.log` and `…D61.0264_M32.log` hold each box line twice (two runs appended). No number differs.
4. `rt_boxes.csv`: every box has its left edge right of 0 (rate 0.04 to 0.32, λ 0.07 to 1.07), so it excludes nothing at rate 0, and `rt_modes.csv` has opposite-parity rows only at D = 4 (solution 1) and 4.1313 (solution 2).
5. `law_states/n8.txt` to `n11.txt` (M = 25) are not the states of `MODES_6_7.md` (periods in the table above).
6. AGENTS.md says to use `la.polyfit` for a quoted fit, but `la.py` has no `polyfit`, and multidouble is not on this sprite. The only interpolation I quote (periods of D 500, 1114, 2002) is a Lagrange polynomial in 50-digit mpmath, no fit.

## Proposed findings row (389 characters; numerical evidence, solution 1 at D ≥ 772 certified)

At D = infinity the only rate 0 of the opposite parity on echoing solutions 1 to 7 is the constant shift of phi: simple, it moves no dphi, so no branch. The next real opposite-parity rate is below -0.9 (solution 1: -1.38, rising to -1.11 at D = 70 and -0.895 at D = 4, no sign change). Solution 1 at D >= 772: excluded (certified, corollary of the box count). Elsewhere numerical evidence.

## Proposed issue comment

Step 4 of #1333 (branches from the echoing solutions): none found.

A branch needs a mode of rate 0 in the opposite parity (even harmonics). The linearized equations have exactly one, the constant shift of φ. It is no branch: it moves no dφ, is a simple eigenvalue of the D = ∞ test field (−2 + iω, solutions 1 to 7), and its image under the shift map is δφ = const, g = 0. A branch would make it a double zero.

For solution 1 at D = ∞ and every real D ≥ 10026/13, the count of `proof/A_all_modes_box.md` covers both parities with its left edge at −0.1, so 1 − K has no zero at λ = iω. That excludes a branch there (certified).

| case | nearest real opposite-parity rate below 0 | status |
|---|---|---|
| D = ∞, solutions 1, 2, 3 | −1.3817, −2.0513, −1.59 | numerical, two blocks |
| D = ∞, solutions 4, 5, 6, 7 | −1.36, −1.19, −1.06, −0.93 to −0.99 (the two blocks differ by 0.01 to 0.06) | numerical |
| solution 1, D = 10⁴, 1114, 200, 100, 70 | −1.3816, −1.3804, −1.3470, −1.2274, −1.11 to −1.15 | numerical, K program |
| solution 1, D = 4 | −0.8947 (RT) | numerical |
| solution 1, D 8.25 to 61 | no zero right of Re λ = −0.06 to −0.15 | hp counts |

No sign change at any D. Not covered: solutions 8 to 10 (no converged state on the sprite), solutions 2 to 5 at finite D, D between 4 and 70, D < 4, complex pairs. Note 3 of `notes/WINDING_MODES.md`, table `solver/newmath/winding_pitchfork.csv`.
