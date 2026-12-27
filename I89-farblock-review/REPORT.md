# REPORT: farblockrev (#89, P12): review of the block's constants in balls

Started 2026-12-26 22:46 UTC, finished 23:35 UTC (about 50 min of the 4 h cap). Branch wip/i89-farblock-review from 77d5b5b0d; patches in ~/outfarblockrev/patches/.

## Verdict

Lemma R is proved (paper, section 1 of the note) and survives brute force. On the small case (c70, J 12, M 5, M2 11) a†, a, b_N, c, d_N, bQ, the rows outside the box and Y0 are *certified* as the
author says, given Lemma R, the strip lemmas, and LAPACK's Cholesky obeying the bound I prove (the Higham theorem's text could not be read; the inequality used is proved in the note), with two repairs.
My independent exact section in balls (own code, no nk_point.Matrices) matches the float section to 9.7e-16, and for every constant: author's cert >= my lower bound, my upper bound >= his float value.
Findings (none changes a digit at D 100; F3 changes the claim):
- F1 the omega column's rows beyond the box are in no term (3.7e-3 at N1 62 against c 0.135; 5e-9 at N1 140).
- F2 iter uses 1.5 where Amax(n_G r/2 + n_c n_W/2) = 2.98.
- F3 the factor 1.22 is not derived; the sum norm over the l2 norm of X' is 1.40 on J 12 (sqrt 2 proved). With sqrt 2 on a† and b the D 100 forecast margins are 4.5 (M2 160) and 8.5 (M2 168), not 7.9 and 12.7; M2 150 fails.
- F4 the author's controls cannot see a leave exponent doubled or a Cholesky shift 750 too small (planted: both pass his check).
URGENT.md was written for F1, F2, F3 (see ~/outfarblockrev/URGENT.md).

## Commits (patches/)
    f08147e5a far_weighted_block_review: usage in the docstring
    0e962facb proof: review of the block's constants in balls (second program, findings, assembly)
    e54b28ed3 far_weighted_block_review: check the Cholesky shift formula
    1c2e6a93f far_weighted_block_review: check with controls, planted-error hooks
    082cab8d7 far_weighted_block_review: Gram tests, leave exponents
    58cf56fb7 far_weighted_block_review: linearization by finite differences, exact section in balls, ball norms
    4f78cfcc0 far_weighted_block_review: complex and real, sum norm
    036ff1c72 far_weighted_block_review: Lemma R by brute force, factor controls

## Commands (exit, decisive line)
| command | exit | decisive line |
|---|---|---|
| far_weighted_block.py check (base), from ~/outfarblockrev/mut.sh | 0 | no FAIL line (mut/check_base.log) |
| same with --mutate=gram a weight field iter box tail round sqrt2 strip y0 | 1 each | the FAIL line of its own check (mut_results.txt) |
| far_weighted_block.py bounds J12 M5 M2 11 Lm 81 N1 40 J0 45 | 0 | cert c 0.21863, d_N 0.77896 (blk_C12_L81.json) |
| far_weighted_block_review.py second (J12, Lm 81, N1 40) | 0 | entries 9.7e-16, a† [104511.195690, 104511.195716], 650 s (second_C12_L81.log) |
| far_weighted_block_review.py complexreal | 0 | real/complex 0.9999999999999993; sum norm ratio 1.40 |
| far_weighted_block_review.py check (base) | 0 | final_results.txt |
| same with --mutate=shift noweight fdformula leave gramlow gramshift dropW | 1 each | mymut_results.txt |
| planted leave (fwb_leave.py): author's check / mine | 0 / 1 | mine: 3 FAIL leave exponent (302, 118, 142 against 152, 60, 72) |
| planted shift (fwb_shift.py, gam(1)): author's check / mine | 0 / 1 | mine: FAIL the shift formula (7.7e-14 against 2.0e-11) |
| wrap_prose.py --since, proof_status_lint.py, check_links.py, make_doc_index.py check, check_la_sites.py, check_csv_makers.py | 0 each | after the last commit |
The first of my random Cholesky-shift controls (c = 750 too small) did not fire: typical backward error is far below the worst case; I added the formula read-back.

## Not done
- No full-size run, no c90 section, no Y0 recomputation, no bQ/D1 re-derivation beyond reading it, no second implementation of D2/dH.
- Lm 161 / N1 62 in balls (memory ~1.5 GB, 10 min) not run; Lm 81 / N1 40 was.
- The monotonicity of D2 in nu1 (needed for M2 160 to 168 from the certified 147) is not proved.
- The 1.40 is the J 12 value; the D 100 value must come from the run's X'.

## Wrong in the notes
- A_far_weighted_block.md section 1: "complex norm bounds the real one with factor 1, up to sqrt 2 below": the norms are equal. Section 5 forecast: 20 GB peak (35 to 40 by array count); 1.22 (above).
- Section 2: "iter ... 1.5" (2.98). Higham Thm 10.3 stated for SPD A; the proof does not need it.

## Proposed findings row (400 characters): *numerical evidence*
far_weighted_block.py review (c70, J 12): constants agree with an independent exact ball section to 1e-9 (lower bound = float value to 1e-15, certs above). Two bounds incomplete (omega rows beyond the box, iter 1.5 vs 2.98), neither moves a digit at D 100. The factor 1.22 on a† is undervalued: 1.40 on J 12, margins at M2 160 fall 7.9 to 4.5. *Lemma R proved*; D 100 *conditional* on the repairs and a full run.

## Proposed issue comment
Review of the block's constants in balls (proof/A_far_weighted_block_review.md, far_weighted_block_review.py). Lemma R is proved and brute-forced. An independent exact section in balls (J 12, Lm 81, N1 40) matches nk_point's float section to 9.7e-16, and every certified constant is at or above my lower bound.
Three things to fix before a full run is called certified:
| scenario | expected behavior after the fix |
|---|---|
| omega column, rows beyond Lm or N1 | a term opz_col e^(-sigma (Lm+1)) and x^-(N1+1) opz_col(x) joins c in quadrature (3.7e-3 at N1 62, 5e-9 at N1 140) |
| iteration remainder | iter factor Amax(n_G r/2 + n_c n_W/2) = 2.98, not 1.5 |
| factor 1.22 | replaced by the sum-norm ratio computed from the run's X' (1.40 on J 12, at most sqrt 2): D 100 margin 4.5 at M2 160, 8.5 at M2 168; M2 150 does not close |
Not covered by the run: D2 at nu1 160 to 168 (certified at 91 and 147), the c90 enclosure at X 1.2, the assembly script.
