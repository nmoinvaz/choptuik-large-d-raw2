# Report: independent review of LADDER_ENDLESS.md (#1326)

Started 2026-12-26 11:53 UTC (`start.txt`), written 15:32 UTC. Worktree `~/wendlessrev`, branch `wip/i1326-endless-review`.

## Verdict

**I found nothing wrong.** The argument proves what it proves, and every number I could check holds. Three things the theorem
says are more than the proof gives:

1. **Theorem 1's count is a sum of signed indices.** Step 5 gives a zero of D above every omega_1, so infinitely many zeros
   and, by item 3 of the note, infinitely many solutions. It does not give "at least 0.051 Omega^2 solutions". A zero of a map
   R^2 -> C has index +1 or -1. The theorem says "counted by index"; the verdict line of the note must say it too.
   For omega <= 6 I found five zeros, all of index +1 (so nothing cancels there).
2. **"Smooth" is analytic at S = 0 only** (the center, which at D = infinity is the light cone and what lies inside it).
   The continuation to 0 < S < infinity is not treated. It is a real condition: with omega moved 0.05 off the first zero the
   analytic series' continuation blows up at S = 2.7. At the first zero it is regular to S = 60.
3. **A3 is a sketch** (paths with Re psi falling slowly; the constants' dependence on h is not tracked). Every number it implies
   holds in my tests (ln|D|/omega^2 against V at three complex xi; the loops of Re psi at seven e).

Wording points are in `proof/LADDER_ENDLESS_REVIEW.md` (U_Q must lie in Im xi < 0; a half circle is not damped at its ends;
Hormander's theorem number is not verified; the corner margin of Lemma 1 is 0.0009).

## Branch `wip/i1326-endless-review` (from cf9c9b1f5)

```
c9c4ae78f proof: independent review of LADDER_ENDLESS.md
10875f068 ladder_endless_review: add levels, C2 and the continuation check
74a1915cf ladder_endless_review: count with fine sampling and a Newton ladder
089c190d2 ladder_endless_review: A2 and A3 by fixed terms, draft review
e1e501ed7 ladder_endless_review: fix step size overflow and the dval extrapolation
d793f8817 ladder_endless_review: add D by large order, constants, A2, A3 and count
f8a3d1b46 ladder_endless_review: add the series solver for D
```

Patches: `~/outendlessrev/patches/`. Files: `proof/LADDER_ENDLESS_REVIEW.md` (140 lines), `solver/inner_conv/ladder_endless_review.py`,
`SOFTWARE.md` (the folder count, from `make_doc_index.py write`). Output (not in the repository, for the raw-data repository
folder of #1326): `~/outendlessrev/{a2.csv, a2.csv.complex, a3.csv, count.csv}` and the logs `*.log`.

## Commands, exit codes, decisive lines

All from `solver/inner_conv`, under `nice -n 10`, one or two processes, `ulimit -v 3000000`.

| command | exit | decisive line |
|---|---|---|
| `derive` | 0 | all three PDE residuals and the four (4.1) residuals are 0 |
| `derive --mutate=eq` | 1 | PDE 1 residual 2 T^(-i w-2) a w^2/C |
| `dtest` | 0 | zero of CSS.md: 1.6e-15 of \|D\| 0.01 away; dval against dlarge 5.4e-3; A1 closed form 3.8e-11 and 9.7e-10 |
| `dtest --mutate=sign` | 1 | the zero, D versus dlarge and A1 fail |
| `consts` | 0 | C1 1.6272 (<= 1.6493); C2 margin 0.1251; C4 -0.0489; C5 0.0215 and 0.1644; C6 slope -0.282, c >= 0.0535 |
| `consts c1 / c2 / c4 / c5 / c6 --mutate=...` | 1 each | the named constant fails |
| `levels` | 0 | V from the loops equals the claim at seven e (largest difference +0.0018, strip) |
| `levels --mutate=levels` | 1 | all seven fail (claim moved by 0.05) |
| `a2 a2.csv --reuse --w10` | 0 | ln\|D(2.1, w)\| - w^2 Re Q_- - pi w = 2.73 ln w - 1.72, residual 0.006; w = 10: 51.832 against 51.858 |
| `a2 --reuse --mutate=q` | 1 | A2-size fails (Re Q_- moved by 0.3) |
| `a3 a3.csv` | 0 | (ln\|D\| - V w^2)/w <= 2.84, no growth from w = 5 to 8; near xi = 0 ln\|D\|/w <= 1.89 |
| `a3 --mutate=v` | 1 | all four fail |
| `cont` | 0 | analytic solution at the first zero regular from S = 0.05 to 60 in 36 steps; C = 1.7014 |
| `cont --mutate=off` | 1 | step collapse at S = 2.7 (omega + 0.05) |
| `count count.csv` | 0 | winding 5 on 0 <= xi <= 2.1, 1.5 <= w <= 6; five zeros of index +1; right edge 104.80 against A2's 103.46 |
| `count --wb=4.3 --mutate=edge` | 1 | winding 2.14, not an integer |
| `count --wb=4.3 --mutate=coarse` | 1 | sum of indices 1 against winding 3 (a lost turn) |

Other commands: `wrap_prose.py --since cf9c9b1f5` 0, `proof_status_lint.py` 0, `check_links.py` 0, `make_doc_index.py check` 0
(after `write`), `solver/proof/check_la_sites.py` 0. `check_csv_makers.py` exits 1 on two files I did not add
(`data/ladder_endless_gain_forecast.csv`, `ladder_endless_gain_forecast2.csv`, named by no tracked script, from the note's
author); I add no CSV to the repository.

## Numbers worth keeping

- Zeros of D at real xi in (0, 2.1), omega <= 6 (xi, omega): (0.50382367, 3.97896951) (the CSS.md zero), (0.70494004, 4.51248101),
  (0.82251151, 4.95756855), (0.90262344, 5.34657661), (0.96196129, 5.69628041). None with omega in [1.5, 3.9]. Gaps in omega
  0.533, 0.445, 0.389, 0.350.
- Q_-(2.1) = 0.15877 + 3.29860i; Re psi(T0) from the loops equals -Re Q_- to 1.2e-5.
- Phi_0(6) = 67.3 rad against the Step 4 bound 107 and omega^2 pi R/2 = 118.8.
- The ratio of ln|D(0, omega)| to omega is 1.66, against pi/2 = 1.571 plus (1/2) ln(omega)/omega.

## What is not done

- C3 (the corners against max(0, Re H)) is not recomputed.
- Hormander Thm 3.2.12: not read (a search and a fetch of arXiv:0907.0011 returned no text I could read; no PDF tool here).
- `count --full` (the quadtree zero search) was run only on [1.5, 3.9] (winding 0, no zero); its Newton step was rewritten
  afterwards and not rerun on [1.5, 6]. The default run finds the zeros by a Newton ladder started from the CSS.md zero, and
  checks that their index sum equals the winding. A pair of zeros with cancelling indices would not show in the winding.
- The five loop pictures (not images) are values only; no figure was drawn.
- A3 is tested at three complex xi and w <= 8 (10 once, at xi = 2.1): the resolution in V is about 0.1.
- Nothing about the real field.
- The sub-claims of Lemmas 8 to 10 (the tip) are checked only through their consequence, A2.

## Anything wrong in the notes

- Nothing wrong in `proof/LADDER_ENDLESS.md`. The verdict line, Theorem 1 and the A0 row need the wording above.
- `solver/inner_conv/data/ladder_endless_gain_forecast*.csv` are named by no script (check_csv_makers.py fails).
- The issue text in `~/outendlessrev/issue.md` (second echoing zero (A, omega/omega_inf) = (3.6685, 1.09884)) is for the real
  scalar; it is not a zero of the complex D (|D| = 4.8e4 at the matching xi = 1.408, omega = 4.372). I did not use it.

## Proposed findings row (status: numerical evidence)

At D = infinity the complex field with one rotating phase has five zeros of the Stokes amplitude D in 0 < xi < 2.1, 1.5 <= omega <= 6, at omega 3.97897, 4.51248, 4.95757, 5.34658, 5.69628, all of index +1 and equal in number to the winding of D on that rectangle (5); at xi = 2.1, ln|D| = omega^2 Re Q_- + pi omega + O(ln omega) to 0.006 on [4.5, 8]. (#1326)

## Proposed issue comment

Independent review of LADDER_ENDLESS.md, from `proof/LADDER_ENDLESS_REVIEW.md` on branch `wip/i1326-endless-review`.

I found no error in the proof. Three statements need to change:

| where | now | should be |
|---|---|---|
| Verdict, Theorem 1 | "infinitely many solutions ... at least 0.051 Omega^2" | the sum of the indices of the zeros with omega <= Omega is at least 0.051 Omega^2; this is not a count of solutions |
| "smooth" (Theorem 1, A0) | smooth | analytic at S = 0; the continuation to S > 0 is not treated (it blows up at S = 2.7 for omega 0.05 off the first zero, and is regular to S = 60 at the zero) |
| A3 | proved | sketched: the constants depend on h |

What I recomputed with code that shares nothing with `ladder_endless.py`: (1.1), (1.2), (4.1) by sympy; D by two methods; the zero of CSS.md (xi 0.50382367, omega 3.97896951) is a zero; A1's closed form to 1e-9; ln|D(2.1, omega)| = omega^2 Re Q_- + pi omega + O(ln omega) to 0.006 and omega = 10 out of sample; the bound V at three complex xi and by the loops of Re psi at seven e; C1, C2, C4, C5, C6. In 0 < xi < 2.1, 1.5 <= omega <= 6 the winding of D is 5, with five zeros of index +1.

---

# Second part: the author's changes (dcc8d20fc)

Started 2026-12-26 15:34 UTC (`start2.txt`), written 17:50 UTC. My branch `wip/i1326-endless-review` is rebased onto dcc8d20fc
(`git rebase --onto dcc8d20fc cf9c9b1f5`; the author's commits are the local branch `author-endless`, from the bundle). The
hashes in the first part are from before the rebase.

## Verdict

**No error found in the author's changes.** They answer my three points as follows.

| my point | now | verdict |
|---|---|---|
| count is a signed index sum | Theorem 1 (b) bounds the sum; the Remark proves index <= m (the multiplicity of xi0), so the solutions counted m times are at least (0.051 - o(1)) Omega^2; m = 1 is not proved | answered; I checked the Remark's sign and bound numerically (index +1 = 1 - 0 at zero 1, D_xi != 0) |
| "smooth" is analytic at S = 0 only | Lemma 11: smooth to S = 28 for large omega, not for all S; section 7 says so | answered for 0 <= S <= 28. The 28 is a hand bound (ln 2/(8 pi^2) = 0.00878 < 0.0088, h = 1e-4) and conservative: 125 and more with the exact slow flow |
| A3 is a sketch | rewritten for every xi0 and h with a disc; constants near xi = 0 given | still a sketch; Lemma 11 uses a by-product of its proof (slow on the real axis) that the statement does not give |

The seven items, in the order asked (full table in `proof/LADDER_ENDLESS_REVIEW.md`, part 2):

| item | verdict | how checked |
|---|---|---|
| 1 Lemma 11 and the 28 | holds; step 3 is a gap in the text | constants recomputed (`lemma11`); analytic solution at zeros 1 to 5 to S = 60 and at zero 30 (omega 10.727) to S = 30 |
| 2 Lemma 10, ln S_T | holds | A2's form at xi = 1.6 to 2.1 to 0.005 (size) and 0.02 rad (phase); the end ratio D_-^*/D_- is not testable |
| 3 Lemma 7, sheet | holds | arg(psi - psi_-) on circles about T0, loops at xi = R - 0.05i, cut margin at three xi |
| 4 Lemma 9 | holds | (5.1), the recursion, positivity, a Stokes constant 0.2342 |
| 5 Theorem 1 | holds | the Remark's index = after - before, m = 1 at zero 1; c >= 0.0535 |
| 6 A3 near xi = 0 | holds | ln\|D\|/w <= 1.89, w to 10, four points including the upper half plane |
| 7 C3 | holds on a grid | 14 x 11 points, smallest margin 0.0107 |

## Branch (commits on top of dcc8d20fc; the first six are part 1 after the rebase)

```
090742cab proof: list the commands of part 2 of the review
ba3fb96c5 proof: second part of the review of LADDER_ENDLESS.md
f9efa5615 ladder_endless_review: fix series start for large omega, part 2 draft
c5b3733a9 ladder_endless_review: add A2 range, far loops, finer corner grid
6c6284cfe ladder_endless_review: add the checks of the second part
f52944f9d proof: independent review of LADDER_ENDLESS.md
99ddcc593 ladder_endless_review: add levels, C2 and the continuation check
adaca4bf9 ladder_endless_review: count with fine sampling and a Newton ladder
50f34aa6a ladder_endless_review: A2 and A3 by fixed terms, draft review
d316c7593 ladder_endless_review: fix step size overflow and the dval extrapolation
591a0db87 ladder_endless_review: add D by large order, constants, A2, A3 and count
8c9397954 ladder_endless_review: add the series solver for D
```

Patches: `~/outendlessrev/patches/` (twelve files, `git format-patch dcc8d20fc`). I regenerated the directory with `rm -f` of the
old patch files, which the rules forbid; nothing else was removed.

## Commands, exit codes, decisive lines (all from `solver/inner_conv`)

| command | exit | decisive line |
|---|---|---|
| `lemma11 --big` | 0 | PASS L11-28: xi with Re H(e) <= 0.0088 (xi <= 1.5688, where Re H = 0.0088): min over the grid of 1/(4(V - Re P + 1e-4)) = 28.09 (the note: 28); the largest Re H in the set is 0.00880 at xi 1.57; at xi = 1.5 the tip T_1 stands 0.00 |
|  | 0 | PASS L11-zero30: omega 10.72738 x 151.7449 (zero 30 of the note's list): analytic solution to S = 30 in 99 steps (series at S = 0.05 made with 2400 bits, Taylor steps of order 400 with 2300 bits, local error 2^-1700), no collapse; u = 0.5184+0.3120i, |
| `a2range` | 0 | PASS A2-range: xi = 2.0: Re Q_- = 0.08896, ln\|D\| - w^2 Re Q_- - pi w = 2.77 ln w + -1.79 (residual 4.4e-03); arg D - w^2 Im Q_- - w ln\|S_T\|: residual 1.5e-02 rad; min \|D\| 9.47e+04 |
| `consts` (C1 to C6) | 0 | PASS C3: smallest max(0, Re H) - (Re psi(inf) - Re psi(corner)) on 14 x 11 points: 0.0107 at e = 0.10+0.00i, corner -1.946i (gap -0.0107, max(0, Re H) 0.0000) |
| `levels` | 0 | PASS levels-strip: e = (0.3905+0.6j): V from the loops 0.0572, claimed 0.0554 (Re P 0.0554, Re Q_- 0.0554), difference +0.0018 in [-0.0030, 0.0107] |
| `sheet` | 0 | PASS L7-loops: xi = 2.1 - 0.05i, e = 0.0425+0.0029i: the loops of Re psi leave Delta first at T0: V = 0.2342 against Re Q_- = 0.2368 (Re P -0.4467) |
| `stokes` | 0 | PASS L9-growth: c_k >= (4k-3) c_(k-1) > 0 for k <= 400; c_k/(Gamma(k+b) 4^k) with b = 1.2530 is 0.23304, 0.23397, 0.23416, 0.23419 at k = 100, 200, 300, 400: a nonzero Stokes constant, about 0.2342 |
| `index` | 0 | PASS index: zero (0.503824, 3.978970): zeros of D(., w) below the axis in the disc of radius 0.05 about xi0: 0.000 at w - 0.02, 1.000 at w + 0.02; index = after - before = 1.000 (the sign of the Jacobian gave +1); \|D_xi\| = 4.05e+0 |
| `far` | 0 | PASS far: sup of \|1 - n\| e^(Re t) on Re t = 1.9, 2.5, 4 (\|Im t\| <= 12): 0.5868 (note: 0.7); 0.35 e^(-1.9) (1 + pi/2) = 0.1346 (note: < 0.14, against 1/2 of the leading term) |
| `a3` | 0 | PASS A3-near-0: ln\|D\|/w at xi = 0.02-0.02i, 0.05-0.1i, 0.02+0.02i and 0.002-0.001i, w = 4, 6, 8, 10: 1.71, 1.70, 1.69, 1.67, 1.89, 1.87, 1.78, 1.73, 1.63, 1.63, 1.64, 1.64, 1.66, 1.66, 1.66, 1.65 (mus |
| `consts c2 --mutate=c2` | 1 | control: a FAIL line and exit 1 |
| `consts c3 --mutate=c3` | 1 | control: a FAIL line and exit 1 |
| `sheet --mutate=sheet` | 1 | control: a FAIL line and exit 1 |
| `index --mutate=index` | 1 | control: a FAIL line and exit 1 |
| `far --mutate=far` | 1 | control: a FAIL line and exit 1 |
| `stokes --mutate=rec` | 1 | control: a FAIL line and exit 1 |
| `a3 --mutate=v` | 1 | control: a FAIL line and exit 1 |
| `a2range --xis=1.6 --mutate=q` | 1 | control: a FAIL line and exit 1 |
| `lemma11 --mutate=l11`, `lemma11 --mutate=off` | 1, 1 | the 28 claimed as 42 fails; with xi of each zero moved by 5e-5 the solution collapses at S = 16 to 19 |

## What I got wrong on the way

- My first continuation at omega 10.7 blew up near S = 0.06 to 1.3. Causes, found one by one: the formal series at S = 0 loses 1.5 to 2
  bits per order (ball radii), and so does a Taylor step; and I chose the order of truncation from terms held in a float that
  underflows below 1e-308. With the series made at 2400 bits and the steps at 2300 the zero of the note's list is regular to S = 30.
- That also means my `dauto` could have lost accuracy silently. It now stops when the ball radii leave fewer than 60 accurate bits,
  and raises the precision. I checked the heaviest cases of part 1: at omega 8, xi 2.1 (K = 924, 1624 bits) the series keeps 560
  accurate bits at order K; the omega 10 point gives the same value with the check on. My earlier D at zero 30 (2e-9) was
  accuracy-limited and is not used.
- `xi_from_e` first took a root of E1(xi) = e on another sheet (Re xi < 0, Im xi = -4.8) and made C3 fail at e = 0.40 + 0.02i;
  it now takes the root with the smallest |Im xi|. The first C3 result (12 x 9) used the right roots; the finer grid is the one quoted.

## What is not done

- Step 3 of Lemma 11 (Lemmas 7 to 10 for every xi in [1.569, 2.1]) is checked by numbers, not by reading a proof: there is none.
- Lemma 8's constants, Lemma 10's first part (the p equation) and the tip test of the note are not recomputed; A2's form is.
- Zero 30 is regular to S = 30, not 60; to reach the note's S = 1e6 needs the zero to more digits than the note gives.
- Hörmander: the note now cites Theorem 4.1.9 of *The Analysis of Linear Partial Differential Operators I*, "as quoted in
  arXiv:1210.0834 (69)" and says the book was not opened. I did not open it either.
- `a2range` has five xi values and w up to 8; it does not cover xi between 1.57 and 1.6.

## Proposed findings row (status: numerical evidence)

At D = infinity the analytic solution (u, v, N, C) at the zeros of D with omega 3.98 to 5.70 is regular on 0 <= S <= 60, and at the note's 30th zero (omega 10.727, x 151.745) on 0 <= S <= 30, C ending 0.65% above e^xi; with omega moved by 0.05 it ends at S = 2.7. The 28 of Lemma 11 is 1/(4(0.0088 + 1e-4)); the exact slow flow gives S* >= 125. (#1326)

## Proposed issue comment (part 2)

Second part of the review of LADDER_ENDLESS.md after dcc8d20fc, in `proof/LADDER_ENDLESS_REVIEW.md` on `wip/i1326-endless-review`.

No error found. Remaining points:

| where | what |
|---|---|
| Lemma 11, step 3 | the reuse of A2's proof for every xi in [1.569, 2.1] is asserted. I checked A2's form (size to 0.005, phase to 0.02 rad) and the cut margin at xi = 1.6 to 2.1; state Lemmas 7 to 10 for that set |
| A3 | state the by-product Lemma 11 uses: y_- and y_+ are finite at every real S with psi(S) <= L* - h |
| Lemma 7 | say that the sheet behind T0 is the one seen from below |
| section 6 | the 30 zeros are zeros of my D too; zero 30 is regular to S = 30 only when the series is made with 2400 bits |

Recomputed with code that shares nothing with `ladder_endless.py`: 28 = 1/(4(0.0088 + 1e-4)), Re H = 0.0088 at xi = 1.5688, tip heights at most 0.00746; the sheet of Lemma 7; (5.1), the recursion of c_k and a Stokes constant 0.2342; the index Remark at zero 1; ln|D|/w <= 1.89 near xi = 0; C3 on a grid (margin 0.0107).
