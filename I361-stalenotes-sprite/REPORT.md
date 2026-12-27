# REPORT: audit of the all-harmonics notes for stale statements (#361, #89)

Start 2026-12-27 01:43 UTC (start.txt). Branch `wip/i361-stalenotes` in `~/wstalenotes`, from 7f10e5653. Patches in `~/outstalenotes/patches/`.
Raw output for the raw-data repository: `~/outstalenotes/raw/I361-stalenotes-sprite/` (README.md first; t5 copies and runs make_index.py).

## Verdict

**Stale statements were found and corrected in 25 notes; no argument that I read was wrong.** I read 281 statements (246 hits of the
grep list in the task, plus 35 found while reading) and the header and status paragraphs of about 45 of the 66 notes. I did not read
the 66 notes line by line (15 800 lines). Counts, by `statements.csv`:

| verdict | count | what it means |
|---|---|---|
| right | 149 | matches `facts.md` or is not a range or status |
| stale | 87 | 74 corrected in the notes by the 65 edit records of `changes.csv` (some records replace several sentences); 9 are rows of findings.csv, which I may not edit; 4 are sentences of reviews left in place under a new "Since this review" paragraph |
| history | 29 | the note says itself it describes an earlier state, or it is a review's own snapshot; left |
| unclear | 16 | not decidable from files in main (listed below); left |

All six known cases are settled (section "Known cases"). Two premises of the brief did not match the files: no scan of far_weighted.py
starts at 0.45, and notes/MODE_COUNT.md has no sentence "six dimensions from 4 to 61".

The phiabs window N = 100 is too small by a little: C is 0.41 to 0.78% low and √(CR) 0.21 to 0.39% low (table below). No quoted
certified number is affected.

## Branch's commits (6)

- f4972a410 notes: mark the cut at 90 harmonics and the N1 value in two notes
- 81bd2b6f0 notes: name the places of runs and update the remaining stale ranges
- 01b25b81e notes: update stale statuses and pointers in the all-harmonics notes
- 9bed769fb notes: bring the all-harmonics status tables and run pointers up to date
- 250e99dc7 notes: name the raw folders behind four review and tensor pointers
- 5ebef2f15 notes: update the ranges and mode counts in the smooth and shift notes

## Commands (exit codes; each from `~/wstalenotes` unless said)

| command | exit | decisive line |
|---|---|---|
| `python3 wrap_prose.py --since 7f10e5653` | 0 | `0 of 331 files gained prose lines over 120 since 7f10e5653` |
| `python3 proof_status_lint.py` | 0 | `proof_status_lint: 0 lines listed, 55 results in the reference` |
| `python3 check_links.py` | 0 | `2834 links checked, 0 broken` |
| `python3 make_doc_index.py check` | 0 | `check: pass` |
| `python3 solver/proof/check_la_sites.py` (from solver/proof) | 0 | `3215 sites, 3215 exempt ..., 0 left, 0 stale exemptions` |
| `python3 check_csv_makers.py` | 0 | `694 tracked CSVs: 618 named by a script, 119 covered by the registry` |
| `python3 make_doc_index.py write` | 0 | `wrote notes/README.md (158 notes) and SOFTWARE.md's folder list` (no file changed) |
| `paper/math/check_paper.py`, `paper/echofree/check_paper.py`, `paper/physics/check_paper.py` | 0, 0, 0 | `PASS` (run, since each quotes the notes; `check_numbers.py` was not run) |
| AST scan of check_numbers.py: every (note, quoted text) pair of the 25 edited notes still found | 0 missing of 151 pairs | |
| `far_weighted_quad.py phiabs u_13_90_100.npz --nu1=91 --N=100,130,160`; `--nu1=27 --N=100,130`; `--nu1=109 --N=100,130` (solver/inner_conv; state from raw I89-low-dh370) | run to the end in the background (7 logs; exit codes not captured, each log ends with its rows) | N = 100 reproduces `far_weighted_quad.csv` (C 0.216873, R 0.215146, √(CR) 0.216008) |
| `git ls-remote`, `git clone --depth 1 --filter=blob:none --no-checkout` of both raw-data repositories, `git ls-tree`, `git show HEAD:...` | 0 | INDEX.md of both read; folder and file names checked by `git ls-tree` |
| `curl https://api.github.com/repos/nmoinvaz/choptuik-large-d/issues/{361,89,366,1076}` | 0 | #366 and #1076 closed 2026-12-26 12:39 UTC; #361, #89 open |

I added no check script and no CSV to the repository, so there is no `--mutate=` to run. The phiabs comparison is an analysis of an existing
command with a different `--N`; its control is that N = 100 reproduces the stored rows to six digits.

## Known cases, one by one

1. **A_all_modes_smooth.md, Theorem A.** "D ≥ 2002" was stale; the note's own top paragraph and A_all_modes_energy_review.md (item 4, section 8) give D ≥ 10026/13, since the proof uses e‖c‖_r² < r, r ≤ ρ, R > X, ‖R₁‖ < 1 and `cone_range.csv` boxes 1 and 2 certify them to D = 771.23. Changed in the Result, in the sup|c| line, in Theorem A and in Theorem S. "Not reviewed" now says sections 1 and 2 are reviewed. Left: the k0 fit "for every D ≥ 2002" (*numerical evidence* over D 200 to 10000, labelled) and "No k0 holds for every D ≥ 2002" (true for any range).
2. **A_all_modes_shift.md section 3.** The table had solutions 1 to 7. Added rows 8 to 10 (rates from notes/MODES_6_7.md and `mode_field.csv`: 5.35177016, 5.856135928, 6.357585769), "Solutions 6 to 10", the count 2n − 1 for n = 1 to 10 (F1140; solutions 8 to 10 rest on one program), and section 4's list of counts (1, 3, …, 19). Tensor-wave rates l = 2: 1.3518, 1.8561, 2.3576.
3. **A_all_modes_tensor.md.** `~/outtensor/forecast.md` and `~/outtensor/REPORT.md` are the files of raw folder `I361-tensor-sprite` (diff exit 0), now named so. "Not reviewed" now says the equation of section 1 and the D = ∞ rule are reviewed in A_all_modes_shift_review.md section 6. "a table for solutions 1 to 5" is 1 to 10. What it says about finite D (the table only, no proof for all l ≥ 2, no tensor analogue of Theorem E) is still right: main has no such analogue.
4. **REPORT.md pointers.** Both are in the first raw-data repository: `I361-box-code-review-sprite/REPORT.md` (the note named a nonexistent `I361-box-code-review-t5`) and `I361-box4-review-sprite/REPORT.md`. Named in A_all_box_code_review.md (two places) and A_all_box4_review.md.
5. **A_far_weighted_lemmas.md section 3, K.** 88.6 and 44.7 are the sup over n ≤ 3J₀ + 40 (`far_weighted_quad.csv`: 88.5536, 44.7185; `far_weighted_quad.py` `K()`). The sup over all n is 89.958 at (348, 235) and 45.166 at (173, 118) (far_weighted_cert.csv `K_all`, A_far_weighted_cert.md section 3, A_far_weighted_cert_review.md). The prose above the table already said so; the column header now says it too. The table's other numbers are not recomputed with 89.96.
6. **A_far_d100.md, "closes from M2 109 (J₀ 90)".** Now says "with the measured float64 numbers" and that the certified strip (σ ≤ 0.19) needs M2 160 to 168, rows to 225 (A_far_weighted_block.md sections 5 and 7). Also line 60: "σ 0.32 where the bound stays finite" is float64 with fields cut at 90 harmonics (`far_weighted_whole.py` `high_terms`: Op_σ is infinite above σ 0.34 at 90 harmonics and above 0.26 at 123).
7. **A_far_weighted_block.md.** "t5" in "to be pushed by t5": the folder `I89-farblock-sprite` is in the second raw-data repository (named). Also stale and corrected: "No independent review has read this note or the code" (A_far_weighted_block_review.md reads sections 1 to 6), "unreviewed" on Lemma R (proved in the review, section 1), "an independent review of Lemma R" under Not done. Section 7 and `far_weighted_defect.py bound` are still unreviewed; the note now says so.
8. **far_weighted_quad.py phiabs.** The output powers are cut at N = 100 (`Mini(e, om, r, Nw, Ls)`); inputs go to J + 1 = 91, so the column of input power 91 loses its tail above 8 powers. Measured at J₀ 90 / 45 (state u_13_90_100.npz, Ls 100):

| ν₁ | quantity | N = 100 (stored) | N = 130 | N = 160 | change 100 → 130 |
|---|---|---|---|---|---|
| 91 | C, J₀ 90 | 0.216873 | 0.218473 | 0.218473 | +0.74% |
| 91 | C, J₀ 45 | 0.218668 | 0.220363 | 0.220363 | +0.78% |
| 91 | R, both | 0.215146, 0.216973 | same | same | 0 |
| 91 | √(CR), J₀ 90 / 45 | 0.216008 / 0.217819 | 0.216803 / 0.218662 | same | +0.37% / +0.39% |
| 91 | ℓ¹ column sum | 0.211553 | 0.212882 | 0.212882 | +0.63% |
| 27 | √(CR), J₀ 90 / 45 | 0.721325 / 0.739315 | 0.722812 / 0.740922 | not run | +0.21% / +0.22% |
| 109 | √(CR), J₀ 90 / 45 | 0.161914 / 0.163002 | 0.162508 / 0.163624 | not run | +0.37% / +0.38% |

   N = 130 and N = 160 agree to 8 digits at ν₁ 91, so 130 is enough there. Affected: the `phiabs` rows of `far_weighted_quad.csv` (C, √(CR), ℓ¹ column sum are low by at most 0.78%, 0.39%, 0.63%), the D2 values 0.2160 / 0.2178, 0.72 / 0.74 and 0.1619 / 0.1630 quoted in A_far_weighted_lemmas.md section 2 and A_far_d100.md, and the `--d2` argument of far_weighted_whole.py. With D2 at ν₁ 109 raised by 0.37%, d = √(dN² + D2² + dH²) = 0.7241 rises by 0.018% (my arithmetic from the table, not a run), so Z (0.774) moves by at most about 1×10⁻⁴. Not affected: the certified D2 (0.217 at ν₁ 91, 0.097 at 147: A_far_weighted_cert.md), which is 0.1% above the N = 130 value. I did not change the program (rule); the notes' numbers are left, and the D2 sentence in the lemmas note now points to the certified version. Harmonic window Ls = 100 and Lf = 40 were not varied.
9. **far_weighted.py sigma scan "starts at 0.45".** Nothing in far_weighted*.py starts there. The scans: `SIGMAS` 0 to 0.5 step 0.05 (cmd_sigma); `cut_curve` 0 to 0.61 step 0.01; `rows_lowest` {0, 0.1, 0.2, 0.3}; `rows_range` 0 to 0.69 step 0.01; far_weighted_whole.py `high_terms` and `scan_m2` 0 to 0.60 step 0.02. Dependent quoted numbers: (a) bQ and the cut terms are minima over a grid. Each grid point is a valid bound, so the minimum over the grid is a valid (not sharp) bound; "best σ" (0.36, 0.32, 0.22, 0.12 in A_far_d100.md) is the grid argmin, resolution 0.02, and the certified note's "best σ is the largest scanned, 0.19" says the minimum is at the end of the scan, not that it is the minimum. (b) "largest strip weight σ at which the near bound is finite" (A_far_weighted.md table: 0.32 / 0.20, `sigma_max_*` rows) is a sampled supremum (step 0.01) of a float64 bound on fields cut at 90 harmonics; it is not a bound. (c) the Lm model "min_σ" is a grid minimum. The brief's "a minimum over a scan is not a bound of the minimum" applies to (b) only.
10. **notes/OLD_ISSUES.md.** #366 and #1076 closed 2026-12-26 12:39 UTC (GitHub API). The note recommends "close" in its table (lines 15, 16): history. Not edited.
11. **notes/SECOND_SOLUTION.md lines 1 to 12.** "From D = 10002 up its existence is certified (A_all_second_box.md)" and "Numerical evidence, no bound" for the solves below it: right (nk_box_solution2.json: D ≥ 10002 and D = ∞, Z 0.9093, radius 3.23×10⁻¹⁵). "D 36 to 8000" (25 dimensions) against "D 7 to 8000" (own solves) is two different sets, not a conflict. Not edited.
12. **findings.csv (not edited).** Rows that say "not reviewed" and have been reviewed since:

| row | says | reviewed in |
|---|---|---|
| F990 | second program D ≥ 240.1 "Not reviewed" | proof/A_all_box_49_review.md |
| F1084 | second program D ≥ 200 "Not reviewed yet" | proof/A_all_box_second_d200_review.md |
| F1003 | double-double path of nk_second.py "no independent review" | proof/A_all_second_nk_review.md |
| F965 | nk_second.py "does not close it ... one program" | closes in dd (F1003); reviewed as F1003 |
| F1029 | D 175, 150 "One program, no review; nothing between ... up to D 200 certified" | D 175 to 200 certified, proof/A_all_box5_review.md; the points F1061, proof/A_points_review.md |
| F980 | "new code has no independent review yet" | proof/A_finite_D_close_review.md, proof/A_finite_D_cone_review.md |
| F1108 | shift-theorem proof "not reviewed yet" | proof/A_all_modes_shift_review2.md |
| F1146 | certified constants at D 100 "One program, not reviewed" | proof/A_far_weighted_cert_review.md |
| F1152 | "lemmas on the block have no review yet" | proof/A_far_weighted_block_review.md (sections 1 to 6) |
| F924 | "no independent review yet" (#361, Lemma U, P6) | maybe proof/lemmaU_review.md, route3_interval_review.md: not read |

## Other stale statements corrected

- A_all.md table: the mode row for D ≥ 772 now lists A_all_modes_box3_review.md for D 771.23 to 1113.11; the D = ∞ row says the next row gives D ≥ 772 (it said "no value").
- A_all_spacetime_review.md: "every real D ≥ 279.78" is D ≥ 175 (second program from 200); "Theorem M ... bound has no value yet" now points to A_all_modes_box.md; gap table rows 1, 3, 5, 6 say what was done since (second programs, count at D = ∞, boxes, (HF) proved by Theorem E for D ≥ 10026/13).
- A_all_spacetime.md: the D = ∞ enclosure was "conditional on its review"; a second program closes on it (A_all.md table).
- A_finite_D.md: "the certified family stops at D = 200" and "the lowest certified D is 200" are 175 (fifth box, A_all_box5_review.md); the review of the first program's code at finite D (item 3 of section 5) is done (A_all_box4_review.md, A_all_box5_review.md, A_all_box_code_review.md).
- A_all_modes_n1.md: "Since done" paragraph (the direct route made the boxes). A_all_modes_disc.md: the N₁ item. A_all_finite_second.md: "does not close" now points to the second program; "to be pushed by the coordinator" is the folder in the first raw repository. A_all_finite_review.md: "A blind second certificate is being written elsewhere" is done.
- A_all_modes_cut.md: 11 mentions of a session ("t5's ball run") replaced by the raw folder `I361-second-ball-dh610` (README, `go2.log`) or by "the ball run". A_all_modes_cut_review2.md and A_all_modes_ball_review.md: "t5's run is not reviewed" is checked against its logs by A_all_modes_cut_review3.md (14.2); a "Since this review" paragraph states that the run closed.
- A_all_truncation.md, A_all_truncation_review2.md, A_all_finite_review.md, A_all_truncation2_review.md, A_all_second_review.md: session names dropped; `~/out361trunc2rev/` is raw folder `I361-trunc2rev-sprite`; `REPORT_361s2.md` is in `I361-second-dh370`; `pilot_cut31_b.log` is in `I361-truncation-sprite`.
- A_all_box_second.md section 15: "e = 1/198 (D = 200) is not reached" now says section 16 reaches it.
- A_far_weighted.md: "the whole bound at D 100 was not run to its end" now points to A_far_d100.md. A_far_weighted_lemmas.md: the D2 tails "Not done" now names the certified version for ν₁ 91, 147.

## Unclear, left

- A_finite_D_cone_review.md section 5: "t5 measured the two runs' centers 7×10⁻¹⁷ apart" has no file or folder; the review says it could not check it. (Rows 238 to 246 of the statement list.)
- A_all.md lines 298, 425, 431 (hash 1b21213ef; nodes' `margin` values 1.0004, 1.00008, 1.00003): not recomputed.
- A_all_modes_box.md section 5 ("Open points": `fields` reads no certificate; `margin` not run on box1p); notes of branches `wip/i1326-rule` ("not reviewed"). The branches named in the 66 notes all exist on origin.
- "Six dimensions from 4 to 61 counted in floating point": notes/MODE_COUNT.md says D = 30 and 45, D = 61 at one resolution, D = 4 real λ only. Not a sentence of the notes in scope.

## Findings in the proofs (step 5; none fixed)

**Wrong:** none that I could establish.

**Gap**

1. A_all.md section 7, "E on its ball" (lines 422 to 431): for the first three boxes (D ≥ 299.6) the 2% that has to cover q on the whole ball is "measured by `nk_box.py margin`": the largest rise at 61, 25 and 25 nodes is 1.00039987, 1.00008032 and 1.00003128 against 1.02. That is a sampled maximum standing in for a bound over the ball and between the nodes (the ellipse argument interpolates the bounds, not this rise). The slack is 50 times. Boxes 4 and 5 (127a62bd8) assert it in the code instead, so the claim for D ≥ 299.6 rests on the sample. A_all_modes_box.md section 5 says the same measurement was not run for the second field file's box.
2. A_far_weighted_lemmas.md section 2 D2: "*Proved.* ... √(CR) = 0.216 and 0.218 for ν₁ 91" carries the status word of the reduction over float64 sums with a cut window; the sums are low by up to 0.39% (item 8 above). The tails are acknowledged under "Not done".
3. A_far_d100.md and A_far_weighted.md: σ 0.32 (best strip, "bound stays finite") is float64 on fields cut at 90 harmonics; the certified enclosure holds σ ≤ 0.19 (block note sections 5, 7 say so; the verdict of A_far_d100.md quotes M2 = 127 with σ 0.32). Everything there is labelled *numerical evidence*, so this is a gap only for anyone reading the M2 109 closing as a forecast of the certified case (now said in line 62).
4. A_finite_D_cone_review.md section 5: a number without a file (see Unclear).
5. A_all_modes_disc.md 4.3: "q(r) ≤ q(ρ) < 0.95, certified" for D ≥ 200 follows from `cone_range.py` line 275 (`q < 0.9` guard) times β = 20/19 (energy review, section 8: "at most 20/19 of the program's"), but `cone_range.csv` has no q column and the note does not give this derivation.

**Wording**

1. A_far_weighted_cert.md: "the best σ of D1 is the largest one scanned, 0.19" reads as a minimum; it is a valid bound at the end of the scan, not the minimum.
2. A_far_weighted.md table: "largest strip weight σ" values are a sampled supremum (step 0.01).
3. A_far_weighted.md last line: "the folder I89-weighted-sprite of the raw clone": the first raw-data repository (it exists there).
4. A_all_second_box.md section 11 ("Toward D ≥ 2002") is a forecast for a range the certificate does not reach (D ≥ 10002); labelled as a forecast.
5. A_all.md section 6 table rounds radii outward to two digits (2.2×10⁻¹⁵ for 2.14×10⁻¹⁵) where `nk_runs.csv` rounds to nearest; not an error.

## Not done

- No line-by-line read of the 66 notes; no proof re-derived; no certificate or review program run.
- The `t5` mentions in the reviews' own conditional sentences (A_all_modes_cut_review2.md lines 27, 278, 291, 331; A_all_modes_ball_review.md line 16) are left; the new "Since this review" paragraphs say how they resolved.
- notes/OLD_ISSUES.md, notes/SECOND_SOLUTION.md, findings.csv, the papers (D ≥ 1114) not edited, as instructed.
- The K column of the lemmas table is not recomputed with 89.96 / 45.17 (the note states +1.6% and +1.0% on K Z̃₂).
- ν₁ 27 and 109 were not run at N = 160.

## Proposed findings row (at most 400 characters)

`F1164,2026-12-27,"far_weighted_quad.py phiabs cuts the output powers at 100. At D = 100, J0 90 and 45, a window of 130 raises the column sum C by 0.41 to 0.78% and sqrt(CR) of D2 by 0.21 to 0.39% at nu1 27, 91 and 109; R is unchanged and 160 equals 130 at nu1 91. The stored phiabs rows are low by at most that; the certified D2 (0.217 at nu1 91) is not affected.",numerical evidence,result,Krawczyk certificates,#89,raw I361-stalenotes-sprite,`

(Characters in the finding: 355.)

## Proposed issue comment (#361 and #89)

Audit of the notes proof/A_all*.md, A_finite_D*.md and A_far*.md against the data files of main (7f10e5653). 281 statements read: 149 right, 87 stale, 29 history, 16 unclear. 65 edit records in 25 notes correct 74 of the stale ones. Findings.csv and the papers are not edited.

| scenario | now stated |
|---|---|
| solution 1, first program | every real D ≥ 175 and D = ∞ (boxes 1 to 5); second program every real D ≥ 200 |
| growing modes of solution 1 | exactly one, every real D ≥ 10026/13 (771.23) and D = ∞; smooth modes by Theorem E from the same D |
| solution 2 | every real D ≥ 10002 and D = ∞, one program |
| solutions n = 1 to 10 at D = ∞ | 2n − 1 growing spherical modes (numerical evidence beyond n = 2) |
| D = 100 weighted norm | float64 closes at M2 109; the certified strip needs M2 160 to 168; the test uses ‖X′PF‖ and G² |
| K of the weighted norm | 88.55 and 44.72 are the sup over n ≤ 3J₀ + 40; the sup over all n is 89.958 and 45.166 |

Ten rows of findings.csv still say "not reviewed" for work that has been reviewed (F990, F1084, F1003, F965, F1029, F980, F1108, F1146, F1152, F924 unread). `far_weighted_quad.py phiabs` cuts the output powers at 100 and under-counts √(CR) of D2 by 0.2 to 0.4%; the certified D2 is unaffected. One sampled maximum stands in for a bound: the 2% margin on q for D ≥ 299.6 (A_all.md section 7). The full list is in raw folder I361-stalenotes-sprite.

## Changes (file, line, old, new, source)

| file | line | old | new | source |
|---|---|---|---|---|
| A_all_modes_smooth.md | 3 | Not reviewed. Works through | Sections 1 and 2 are reviewed in [A_all_modes_energy_review.md](A_all_modes_energy_review.md);… | A_all_modes_energy_review.md header (reads sections 1 and 2 of this note) |
| A_all_modes_smooth.md | 28 | for every D ≥ 2002 and every k ≥ k_S(D) (1004 at D = 2002) | for every D ≥ 10026/13 and every k ≥ k_S(D) (1004 at D = 2002) | A_all_modes_energy.md Theorem E; energy_review item 4 and section 8 (Theorem A needs only e‖c‖_r² < r, r ≤ ρ, R > X); d… |
| A_all_modes_smooth.md | 51 | data/cone_range.csv box 1, D ≥ 2002) | data/cone_range.csv boxes 1 and 2, D ≥ 10026/13: m_upper 1.53757 and 1.53590) | data/cone_range.csv rows all of boxes 1 and 2 |
| A_all_modes_smooth.md | 69 | which hold for D ≥ 200). For D ≥ 2002 | which hold for D ≥ 200). For D ≥ 10026/13 | energy_review section 8 line 'Theorem A of smooth says D ≥ 2002 ... none needs that label' |
| A_all_modes_smooth.md | 152 | Let D ≥ 2002 and k ≥ k_S(D) | Let D ≥ 10026/13 and k ≥ k_S(D) | same |
| A_all_modes_shift.md | 113 | and, for solutions 6 and 7, `mode_field.csv` beside it | and, for solutions 6 to 10, `mode_field.csv` beside it | mode_field.csv has solutions 1 to 10; notes/MODES_6_7.md; findings F1140 |
| A_all_modes_shift.md | 124 | \| 7 \| 4.8439 \| 2.8439 \| 0.8439 \| | \| 7 \| 4.8439 \| 2.8439 \| 0.8439 \| \| 8 \| 5.3518 \| 3.3518 \| 1.3518 \| \| 9 \| 5.8561 \| … | notes/MODES_6_7.md table (L = 5.351770, 5.856136, 6.357586); mode_field.csv max spherical rate 5.35177016, 5.856135928,… |
| A_all_modes_shift.md | 133 | - **Solutions 6 and 7** (*numerical evidence*, [MODES_6_7.md](../notes/MODES_6_7.md)): a tenso… | - **Solutions 6 to 10** (*numerical evidence*, [MODES_6_7.md](../notes/MODES_6_7.md); solution… | notes/MODES_6_7.md verdict; findings F1140 |
| A_all_modes_shift.md | 134 | Solution n has 2n − 1 growing spherical modes for n = 1 to 10 (F1140). The forecast, written b… | Solution n has 2n − 1 growing spherical modes for n = 1 to 10 (F1140). The forecast for soluti… | wrap; forecast clause is about solution 6 |
| A_all_modes_shift.md | 145 | count 1, 3, 5, 7, 9, 11, 13 follows | count 1, 3, 5, …, 19 (n = 1 to 10) follows | notes/MODES_6_7.md; findings F1140 |
| A_all_box_code_review.md | 7 | of raw folder `I361-box-code-review-t5` (`selftest.log`, `diffs.log`). | of raw folder `I361-box-code-review-sprite` (`selftest.log`, `diffs.log`). | folder exists in choptuik-large-d-raw (INDEX.md line 221); there is no -t5 folder |
| A_all_box_code_review.md | 22 | Diffs are in REPORT.md. | Diffs are in `REPORT.md` of that raw folder. | I361-box-code-review-sprite/REPORT.md exists (git ls-tree of choptuik-large-d-raw) |
| A_all_box4_review.md | 25 | (text proposed in REPORT.md) | (text proposed in `REPORT.md` of raw folder `I361-box4-review-sprite`) | folder in choptuik-large-d-raw INDEX.md line 215, REPORT.md present |
| A_all_modes_tensor.md | 116 | `~/outtensor/forecast.md` | `forecast.md` of raw folder `I361-tensor-sprite` | choptuik-large-d-raw INDEX.md line 271; the file equals ~/outtensor/forecast.md (diff exit 0) |
| A_all_modes_tensor.md | 170 | exit codes in `~/outtensor/REPORT.md`) | exit codes in `REPORT.md` of raw folder `I361-tensor-sprite`) | same; REPORT.md equals ~/outtensor/REPORT.md (diff exit 0) |
| A_all_modes_tensor.md | 101 | with a table for solutions 1 to 5) | with a table for solutions 1 to 10) | A_all_modes_shift.md section 3 now has rows 1 to 10 |
| A_all_modes_tensor.md | 4 | data/mode_tensor.csv`. Not reviewed. | data/mode_tensor.csv`. The equation of section 1 and the D = ∞ rule are reviewed in [A_all_mod… | A_all_modes_shift_review.md section 6 (mode_shift_review.py tensor, exit 0) |
| A_far_weighted_lemmas.md | 128 | \| choice \| K \| K Z̃₂ (S 0.01) | \| choice \| K, n ≤ 3J₀ + 40 \| K Z̃₂ (S 0.01) | far_weighted_quad.csv K rows 88.5536 and 44.7185 (nmax = 3 max(Jp, Jm) + 40, far_weighted_quad.py K()); sup over all n … |
| A_far_weighted_block.md | 8 | **No independent review has read this note or the code.** The D 100 result is not certified. | Sections 1 to 6 and the code are reviewed in [A_far_weighted_block_review.md](A_far_weighted_b… | A_far_weighted_block_review.md header, Verdict and section 1 (Lemma R proved; reviewed at 77d5b5b0d); the review does n… |
| A_far_weighted_block.md | 14 | given the lemmas of section 2 (unreviewed) | given the lemmas of section 2 (Lemma R is reviewed) | A_far_weighted_block_review.md header, Verdict and section 1 (Lemma R proved; reviewed at 77d5b5b0d); the review does n… |
| A_far_weighted_block.md | 54 | Lemma R (*proved*, unreviewed). | Lemma R (*proved*, reviewed in the review's section 1). | A_far_weighted_block_review.md header, Verdict and section 1 (Lemma R proved; reviewed at 77d5b5b0d); the review does n… |
| A_far_weighted_block.md | 148 | a second implementation, an independent review of Lemma R (the row sums and the path variation… | a second implementation of the full case. Raw output: folder I89-farblock-sprite (JSON of the … | choptuik-large-d-raw2 INDEX.md lists I89-farblock-sprite; review sections 1 and 9 (Lemma R proved, own program far_weig… |
| A_far_d100.md | 62 | The contraction closes from M2 109 (J₀ 90) and 115 (J₀ 45); bQ stops dominating b_N at M2 ≈ 11… | The contraction closes from M2 109 (J₀ 90) and 115 (J₀ 45) with the measured float64 numbers; … | A_far_weighted_block.md sections 5 and 7 (M2 160 to 168, Lm 210 to 225; σ ≤ 0.19 against 0.32) |
| A_all.md | 12 | [A_all_modes_box2_review.md](A_all_modes_box2_review.md) \| | [A_all_modes_box2_review.md](A_all_modes_box2_review.md) and, for D 771.23 to 1113.11, [A_all_… | A_all_modes_box.md table (boxes 3 and 4 reviewed in box3_review); box3_review header (b1, b2 = D 771.23 to 1113.11) |
| A_all.md | 11 | gives every D ≥ some N₁ with no value \| | gives every D ≥ some N₁ with no value (the next row gives D ≥ 772) \| | A_all_modes_box.md: certified for every real D ≥ 10026/13; data/mode_box*_left.csv, mode_box_joins.csv |
| A_all_modes_cut.md | various | t5's `go2.log` | `go2.log` of raw folder `I361-second-ball-dh610` | raw folder I361-second-ball-dh610 of choptuik-large-d-raw (README, go2.log); no other session is named in a note |
| A_all_modes_cut.md | various | run made by t5 (`go2.log`, sol2_cert) | run in raw folder `I361-second-ball-dh610` (`go2.log`, sol2_cert) | raw folder I361-second-ball-dh610 of choptuik-large-d-raw (README, go2.log); no other session is named in a note |
| A_all_modes_cut.md | various | is t5's, not made here | was made in raw folder `I361-second-ball-dh610`, not here | raw folder I361-second-ball-dh610 of choptuik-large-d-raw (README, go2.log); no other session is named in a note |
| A_all_modes_cut.md | various | is the thing t5 makes and `compare` checks against | is what the ball run makes and `compare` checks against | raw folder I361-second-ball-dh610 of choptuik-large-d-raw (README, go2.log); no other session is named in a note |
| A_all_modes_cut.md | various | (t5's run of J = 80, N = 101 | (the ball run of J = 80, N = 101 | raw folder I361-second-ball-dh610 of choptuik-large-d-raw (README, go2.log); no other session is named in a note |
| A_all_modes_cut.md | various | (t5's branch wip/i361-ball-close, b3f89ff5b) | (branch wip/i361-ball-close, b3f89ff5b; raw folder `I361-second-ball-dh610`) | raw folder I361-second-ball-dh610 of choptuik-large-d-raw (README, go2.log); no other session is named in a note |
| A_all_modes_cut.md | various | (§9, t5's run) | (§9, the ball run) | raw folder I361-second-ball-dh610 of choptuik-large-d-raw (README, go2.log); no other session is named in a note |
| A_all_modes_cut.md | various | t5's run (`--circle=0.5 | the ball run (`--circle=0.5 | raw folder I361-second-ball-dh610 of choptuik-large-d-raw (README, go2.log); no other session is named in a note |
| A_all_modes_cut.md | various | in t5's run | in the ball run | raw folder I361-second-ball-dh610 of choptuik-large-d-raw (README, go2.log); no other session is named in a note |
| A_all_modes_cut.md | various | it is t5's (§14.2) | it is in raw folder `I361-second-ball-dh610` (§14.2) | raw folder I361-second-ball-dh610 of choptuik-large-d-raw (README, go2.log); no other session is named in a note |
| A_all_modes_cut.md | various | t5's ball run | the ball run | raw folder I361-second-ball-dh610 of choptuik-large-d-raw (README, go2.log); no other session is named in a note |
| A_all_finite_second.md | 5 | **It does not close.** Nothing here is a certificate | **It does not close.** (The second program of [A_all_box_second.md](A_all_box_second.md) close… | A_finite_D.md section 1 (D = 300, 1000, 10000, 100000 closed by two programs) and 'Every D ≥ 279.8'; A_all_box_second.m… |
| A_all_finite_second.md | 8 | (to be pushed by the coordinator; the commands and their exit codes are in section 7) | (first raw-data repository; the commands and their exit codes are in section 7) | I361-sprite/ is in choptuik-large-d-raw (git ls-tree) |
| A_all_modes_n1.md | 8 | ## 1. Verdict | ## 1. Verdict *Since done:* the direct route below made the boxes of [A_all_modes_box.md](A_al… | A_all_modes_box.md verdict (certified for every real D ≥ 10026/13); data/mode_box*_left.csv |
| A_all_spacetime_review.md | 13 | real D ≥ 279.78 (A_all.md 7, [A_all_box_second.md](A_all_box_second.md)). | real D ≥ 175 (A_all.md 7; the second program, [A_all_box_second.md](A_all_box_second.md), from… | A_all.md table rows 8 and 9 (D ≥ 200 and 175 to 200); data/nk_box5.json D 175 to 200 |
| A_all_spacetime_review.md | 21 | By Theorem M it serves every D above some bound, which has no value yet. | By Theorem M it serves every D above some bound, and [A_all_modes_box.md](A_all_modes_box.md) … | A_all_modes_box.md (certified for every real D ≥ 10026/13); data/mode_box_joins.csv |
| A_all_spacetime_review.md | 295 | (`proof/A_all_review.md` on wip/i361-nk-review, cd504f1a2) \| | (`proof/A_all_review.md` on wip/i361-nk-review, cd504f1a2). Done since: `nk_second.py` and `nk… | A_all.md table rows 1, 2 and 6: second programs close at D = ∞ and for every real D ≥ 200 |
| A_all_spacetime_review.md | 297 | \| 1.3 to 5 hours of computing, 15 with splitting, plus new code \| | \| 1.3 to 5 hours of computing, 15 with splitting, plus new code. Done: [A_all_modes.md](A_all… | A_all_modes.md status certified (mode_cert.py) |
| A_all_spacetime_review.md | 299 | \| the same count once per box \| | \| the same count once per box. Done: [A_all_modes_box.md](A_all_modes_box.md), every real D ≥… | A_all_modes_box.md verdict |
| A_all_spacetime_review.md | 300 | and at finite D a series that stops before the cone, reduced to the boundedness of the evoluti… | and, below D = 10026/13, a series that stops before the cone. From D = 10026/13 up the bounded… | A_all_modes_energy.md verdict (Theorem E: HF for every real D ≥ 10026/13); energy_review |
| A_finite_D.md | 194 | The certified family stops at D = 200, so that | The certified family stops at D = 175, so that | A_all.md table row 9 (every real D from 175 to 200, certified); data/nk_box5.json; this note's section 6 (D ≥ 175) |
| A_finite_D.md | 176 | the lowest certified D is 200 for the family (both programs, [A_all.md](A_all.md) 7) and 175 a… | the lowest certified D is 175 for the family (the first program; 200 for both programs, [A_all… | A_all.md table row 9 (fifth box, D 175 to 200, reviewed in A_all_box5_review.md); nk_box5.json; A_all.md section 6 (D 1… |
| A_finite_D.md | 180 | 3. **A review of the first program's code** (`nk_point.py`) at finite D since it changed. | 3. **A review of the first program's code** (`nk_point.py`) at finite D since it changed: done… | A_all_box4_review.md header (nk_point.py equal to the run's frozen copy 127a62bd8); A_all_box_code_review.md header (nk… |
| A_all_modes_cut_review2.md | 6 | t5's final run in balls is not reviewed. | The final run in balls is checked against its logs in [A_all_modes_cut_review3.md](A_all_modes… | A_all_modes_cut.md lines 29-31 and 43-45 (run closed, 3.154e-3, five outside; third review found no error in sections 9… |
| A_all_modes_cut_review2.md | 7 | so they are not blind; where I reached a step on my own the text says so. | so they are not blind; where I reached a step on my own the text says so. **Since this review.… | A_all_modes_cut.md lines 29-31 and 43-45 (run closed, 3.154e-3, five outside; third review found no error in sections 9… |
| A_all_modes_ball_review.md | 6 | t5's full run is not reviewed. | The full run is checked against its logs in [A_all_modes_cut_review3.md](A_all_modes_cut_revie… | A_all_modes_cut.md lines 29-31 and 43-45 (run closed, 3.154e-3, five outside; third review found no error in sections 9… |
| A_all_modes_ball_review.md | 9 | **Verdict.** The lemmas, the program | **Since this review.** The ball run closed at J = 80, N = 101 and the count is *certified*, wi… | A_all_modes_cut.md lines 29-31 and 43-45 (run closed, 3.154e-3, five outside; third review found no error in sections 9… |
| A_far_weighted_lemmas.md | 166 | *Not done:* the tails of D2's sums at D 100, which are float64 over 100 powers and shifts (nee… | *Not done:* the tails of D2's sums at D 100, which are float64 over 100 powers and shifts (nee… | A_far_weighted_cert.md lines 18-20 (D2 √(CR) 0.217 / 0.097 at ν₁ 91 / 147, certified); far_weighted_cert.csv D2 rows |
| A_all_spacetime.md | 159 | (A_all.md 5, *conditional on its review*) | (A_all.md 5; a second program closes on it too, A_all.md table) | A_all.md table row 1 (nk_second.py closes at D = ∞); proof/A_all_second.md |
| A_all_truncation.md | 419 | (to the raw-data repository by t5) | (raw folder I361-truncation-sprite) | choptuik-large-d-raw: I361-truncation-sprite/pilot_cut31_b.log (git ls-tree) |
| A_all_truncation.md | 425 | Written by t5 after the runs of 2026-12-24 on dh170. | Written after the runs of 2026-12-24 on dh170. | names a session, not a place of data; the folder of the runs is I361-oddm-dh170 for 9.2 (INDEX.md line 255), not confir… |
| A_all_truncation_review2.md | 7 | of the raw-data repository (placed by t5) | of the raw-data repository | I361-cutrev-sprite is in choptuik-large-d-raw INDEX.md line 230 |
| A_all_finite_review.md | 10 | **Note by t5.** | **Note added after the review.** | names a session |
| A_all_finite_review.md | 278 | A blind second certificate is being written elsewhere. | A blind second certificate was written afterwards ([A_all_box_second.md](A_all_box_second.md),… | A_all.md table rows 1 and 8 (second programs nk_second.py, nk_box_second.py) |
| A_all_second_review.md | 4 | and `REPORT_361s2.md`. This note itself | and `REPORT_361s2.md` (raw folder `I361-second-dh370`). This note itself | choptuik-large-d-raw: I361-second-dh370/REPORT_361s2.md (git ls-tree) |
| A_all_truncation2_review.md | 23,99,108 | ~/out361trunc2rev/{own_proof.md,author_mut.txt,author_mut2.txt,both/} | raw folder I361-trunc2rev-sprite/ (same file names) | choptuik-large-d-raw: I361-trunc2rev-sprite lists own_proof.md, author_mut.txt, author_mut2.txt, both/ (git ls-tree) |
| A_far_weighted.md | 11 | and the whole bound at D 100 was not run to its end.** | and the whole bound at D 100 was not run to its end here (it has been, in float64: [A_far_d100… | A_far_d100.md Verdict (far_weighted_whole.py at D 100: Z 0.774); data/far_weighted_whole.csv |
| A_all_box_second.md | 630 | e = 1/198 (D = 200) is not reached. | e = 1/198 (D = 200) is not reached here; section 16 reaches it. | A_all_box_second.md section 16; data/nk_box_second_wide.csv (e up to 1/198, D 200) |
| A_far_d100.md | 60 | at the strip width σ 0.32 where the bound stays finite. | at the strip width σ 0.32 where the bound stays finite (float64, fields cut at 90 harmonics). | far_weighted_whole.py high_terms docstring (Op_σ is inf above σ 0.34 at Lop 90 and above 0.26 at Lop 123); A_far_weight… |
| A_all_modes_disc.md | 161 | (c) non-spherical modes; (d) a value of N₁. | (c) non-spherical modes; (d) a value of N₁ (given since: every real D ≥ 10026/13, A_all_modes_… | A_all_modes_box.md verdict |
