# Report: independent review of the box certificate for D 175 to 200 (#361, P2)

Started 2026-12-26 23:13 UTC, finished 23:50 UTC (`date -u`). Branch `wip/i361-box5-review` from 0253196bf.

## Verdict

**The claim stands for every real D in [175, 200]: one solution within 6.03e-13 of the center polynomial.** I found no wrong bound.
Where I computed a bound myself (the step from nodes to box, the high harmonics beyond M2 = 161, the high powers, tau, tF), the
program's number is never smaller than mine. Nothing fails near D = 175, so there is no D down to which only a part stands.

Not reproduced: the near columns at the 61 nodes (0.9076, set by the column j = J+1, |mu| = 1) and the ellipse bounds B. Both need
the inverses X.npy, which are not stored. Evidence instead: the single-D certificate at D = 175 (`data/nk_runs.csv`, its own exact
inverse) has near 0.9076, high powers 0.7392, C 8.97e9, equal to node 0 (D 175.004) with 0.9076, 0.7392 and the box's C 9.01e9; at D = 200 the
nodes of range 4 (0.8261) and range 5 (0.8262) come from two different X' and agree to 1.2e-4; my own Op at the real tip of the
ellipse (D 139.8) is 238.9 while B implies 669.

Real room (Lemma 2 needs (1-Z)^2 > 2 C R, so it fails at Z = 0.9857, not at 1): B 419 times larger, tV 54 times, tF 3.4e6 times,
C 6.9 times (to 6.2e10), the nodes' near columns 0.9295 instead of 0.9076.

Findings, ranked:

| # | kind | finding |
|---|---|---|
| 1 | gap in the argument | Near columns at the nodes and B not reproduced (X.npy not stored). Range 4 remade four samples on arm64; range 5 did not. Suggest the same for samples 0, 30 and 60. |
| 2 | gap in the argument | The tree's `nk_point.py` (sha256 f8bd206b17cbe5af) is not the run's (653ff95e8380b9cb). 127a62bd8 is not an ancestor of the tree; it is on wip/i360-cut-second-review, wip/i361-chain-review, wip/i361-modes-s2-review. The record's hashes equal `git show 127a62bd8:...`. `nk_box.py join` in the tree would refuse the samples (the tag hashes the three files). |
| 3 | wording | A_all.md: "All 31 stored solutions ... and the single certificate at D = 200". The author's log (`box5-compare.log`) has 32 rows. `nk_box_compare.py` on the tree has 33: also the certificate at D = 175 (difference 1.9e-13, allowed 6.2e-13). |
| 4 | wording | Section 7: the 2% on q needs no `margin` run only for "D 200 to 299.6"; range 5 was made by the same version, 127a62bd8, which asserts the constant on the ball. |
| 5 | wording | "The run of this range has no independent review yet" is out of date. |

Two things that look like findings and are not: the neighborhoods of the end nodes reach s = 1.0006 and -1.00099, beyond the box, where
|T_k(s') - T_k(s)| <= k^2 |s' - s| is not exact; only points in the box are used, and ω of the polynomial there is above the stored
lower bound (smallest ω/w0 - 1 = 2.2e-11). The node values of the near columns have bumps up to 2e-3 at nodes 16 to 22 and 40 to 48
(the choice of weights); they are upper bounds and the maximum is at node 0.

## Branch commits (patches in ~/outbox5rev/patches/, from `git format-patch 0253196bf..HEAD`)

```
5de920486 cone_range: add the three rows of box 5 (D 175 to 200)
62058e12f review_box5: add the checks of the box certificate for D 175 to 200
7d84799f5 proof: add the review of the box certificate for D 175 to 200
```

Files: `solver/inner_conv/data/cone_range.csv` (3 rows appended, boxes 1 to 4 unchanged), `solver/inner_conv/review_box5.py`,
`proof/A_all_box5_review.md` (129 lines), `SOFTWARE.md` (file count of `solver/inner_conv/`, from `make_doc_index.py write`).

## Commands (inputs: ~/inbox5 = BOX and LOGS; box 4 from the raw-data folder I361-box4-win2 in ~/dl4/inputs/box4)

`R = ~/venv/bin/python -I solver/inner_conv/review_box5.py`. All under `nice -n 10`.

| command | exit | decisive line |
|---|---|---|
| `forecast.md` written first | | two places named; scored in the file |
| `R join BOX LOGS` | 0 | near 0.9626 (ellipse 10, degree 13, eps 5.8e-4, factor 1.0588), X'F 1.128e-14; room 419 in B |
| `R cover BOX` | 0 | smallest g/need - 1 = 1.00e-09, lowest s -1.000994; w0 below omega at both ends, 2.2e-11 |
| `R tau BOX LOGS` | 0 | tV is the rounding part (0.9821 of it); room 54 in tV, 3.36e6 in tF |
| `R tauweights BOX 90 130 CACHE 0,1,2,3,4,10,20,30,45,60 LOGS` | 0 | my tF equals the stored to 3 digits; weight 1.15 alone would give tF 5.2e-10 |
| `R wide BOX 90 130 CACHE 0,1,2,3,4,10,20,30,45,60` (3 procs, 10 min) | 0 | 30 points, mine below the program's at all, largest ratio 0.9674; node 0 0.7897 vs 0.8481 |
| `R centres BOX BOX` | 0 | 10 centers to 2.51e-32 |
| `R center BOX 90 135` (3 procs, 1 min) | 0 | F = 9.73e-16 (D 175), 8.73e-16 (D 200), 9.40e-16, 8.92e-16 |
| `R curv BOX LOGS 90 130` (3 procs, 5 min) | 0 | cZ second differences times XA: 2.4e6 to 6.9e6 against C 9.01e9 |
| `R ellipse BOX LOGS 90 130` | 0 | Op at the real tip 238.9, B implies 669 |
| `R end BOX LOGS` | 0 | R + (Z-1)r + Cr^2/2 = -9.64e-15, Z + Cr = 0.9680; C may be 6.9 times larger; Z up to 0.9857 |
| `R delta BOX hp/data/delta_all.csv` | 0 | 31 rows, 0 outside, largest diff/allowed 1.6e-8 |
| `R join45 BOX ~/dl4/inputs/box4 7.11e-13` | 0 | centers 4.12e-25 apart; r5 + that < r4 |
| `R record BOX LOGS CODE127` (CODE127 = the three files of `git show 127a62bd8` and COMMIT) | 0 | 61 rows, Z, C, radius, tau, w, controls (Z 12502, 208637), hashes: 0 differences |
| `nk_box_record.py 5 BOX 61 LOG --center=.. --inverse0=.. --code=CODE127 --Jc=130 --Mc=71 --M2=161 --dN=170 --d1=28 --check` | 0 | the stored record and rows are what BOX gives |
| `nk_box_compare.py data/nk_box5.json` | 0 | 33 rows, 0 outside (the author's log: 32) |
| `nk_box_compare.py data/nk_box5.json --mutate=shift` | 1 | 33 rows, 33 outside |
| `cone_range.py run --sub=32 --procs=2 --csv=OUT --box=5,1/198,1/173,BOX/poly.json,LOGS/box5-join.log` (4 min) | 0 | e m^2 <= 0.013273049, rho/(e m^2) >= 3.0166, Y(0,1) >= 2.7314; the three rows appended to cone_range.csv |
| `review_cone_range.py box --box=5,... --sub=32 --only=first,last --N=80 --L=48 --procs=1` | 0 | e m^2 0.0116879, 0.0132729 |
| `wrap_prose.py --since 0253196bf`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check` (after `write`), `check_csv_makers.py`, `check_la_sites.py` (in solver/proof) | 0 each | |

Planted faults (`~/outbox5rev/mut.sh`, `mutations.log`), all as required exit 1: `join --mutate=nofactor` (mine 0.9080), `join --mutate=dropnode`,
`join --mutate=endpoint`, `cover --mutate=gap|dropnode|endpoint`, `tau --mutate=tauF|tauV` (tF or tV of sample 17 times 1e4),
`tauweights --mutate=tauF`, `wide --mutate=wrongnode` (ratio 1.018), `centres --mutate=centre`, `end --mutate=end`,
`delta --mutate=csvshift|endpoint`, `join45 --mutate=shift`, `record --mutate=row`, `center --mutate=omega` (F 5.6e-9).
Not detectable, exit 0: `join --mutate=cosround` (the dN 2^-30 term, below 1e-6 of Z), as in range 4.

Forecast scored in `forecast.md`: both places named (the step from nodes to box; the high harmonics beyond M2 = 161) held. Not forecast: the
dependence of tF on the weight 1.25.

## Not done

- The near columns at the nodes, B, and the constant C were not reproduced; they need X.npy (C also needs the program's `grow`). For C I
  give a lower estimate only (`curv`, three orders below C).
- My `wide` and `tauweights` use the node's own fields (window j <= 130, |mu| <= 90 at 110 bits), not the fields raised for the neighborhood; I
  evaluate at the node and at both ends of the neighborhood instead, as the review of range 4 did. 10 of 61 nodes.
- No solver was rebuilt and no sample remade. I did not run `nk_box.py join` itself (the tag needs the three files of 127a62bd8 and X.npy).
- `nk_point.py` of the tree against 127a62bd8: I read the diff; I did not check that its default path gives the same numbers.

## Anything wrong in the notes

Proposed text changes (I did not edit the author's files):

1. A_all.md, "The fifth box": replace "The run of this range has no independent review yet." with "Reviewed in
   [A_all_box5_review.md](A_all_box5_review.md): no wrong bound. Lemma 2 would hold up to Z = 0.9857 and for C up to 6.9 times its value; the near
   columns at the nodes and the ellipse bounds were not reproduced (they need the inverses X.npy)."
2. A_all.md, same paragraph: "All 31 stored solutions between D = 175 and 200 and the single certificate at D = 200 lie inside" ->
   "All 31 stored solutions between D = 175 and 200 and the single certificates at D = 175 and 200 lie inside (`nk_box_compare.py`, 33 rows, exit 0; the
   run's own log has 32, without D = 175)".
3. A_all.md, "The range D 200 to 299.6 needs no such run": add "or D 175 to 200" (same version 127a62bd8).
4. A_all.md line 9 (status table): add [A_all_box5_review.md](A_all_box5_review.md) to the reviews, and state in the fifth-box paragraph that 127a62bd8
   (not in this branch's history) made the run; put the three files, or a merge of that commit, in the tree so `nk_box.py join` reproduces the log.
5. A_finite_D.md section 6: add box 5 to the cone: e m^2 <= 0.013273 on D 175 to 200, rho/(e m^2) >= 3.017, Y(0,1) >= 2.731, three rows in `data/cone_range.csv`.

## Proposed findings row (395 characters; status certified)

An independent review of the fifth box (D 175 to 200, 61 nodes, Z 0.9626) found no wrong bound: its own join, cover, tau, centers, high harmonics (below the program's at 30 points), Lemma 2 (C may be 6.9 times larger), Delta and the light cone (e m^2 at most 0.01327, 3.0 times below rho) agree. The near columns at the nodes and the ellipse bound B need X', not stored, and were not reproduced.

## Proposed issue comment

Independent review of the box certificate for D 175 to 200 (P2, `proof/A_all_box5_review.md`, `solver/inner_conv/review_box5.py`): the claim stands for every real D in [175, 200], one solution within 6.03e-13 of the center polynomial. No wrong bound found.

| part | result |
|---|---|
| step from nodes to box (near columns, X'F) | 0.9626 and 1.128e-14, the program's 0.9626 and 1.13e-14 |
| high harmonics beyond M2 = 161, high powers | mine 0.7897 and 0.7278, the program's 0.8481 and 0.7392; mine is below at 30 points |
| tau | tV is the float rounding of X' (room 54), tF needs the weight 1.25 (room 3.4e6; 1.15 alone would give 5e-10) |
| cover, centers, residual of F | 61 cells covered, 10 centers equal to 2.5e-32, F 9.7e-16 at D 175 |
| Lemma 2, Delta, join to range 4 | closes up to Z = 0.9857 and C 6.9 times larger; Delta(175), Delta(200) as claimed; centers 4e-25 apart |
| light cone | e m^2 <= 0.01327, 3.0 times below rho; three rows added to `data/cone_range.csv` |

Not reproduced: the near columns at the nodes and the ellipse bounds (they need the inverses X.npy, which are not stored). The tree's `nk_point.py` is not the file of 127a62bd8 that made the run. Five findings (two gaps in the argument, three wording); details in the review.
