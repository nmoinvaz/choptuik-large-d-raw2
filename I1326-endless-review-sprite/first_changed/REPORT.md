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
