# Report: independent check of the run at D = 100 in the weighted norm (#89)

Start 2026-12-27 05:39 UTC, end 06:06 UTC (`date -u`). Branch `wip/i89-d100-run-review`, worktree `~/wd100run`, patches in
`~/outd100run/patches/`. Nothing pushed (no credentials).

## Verdict

**The claim holds as written.** One zero within 2.32×10⁻¹⁵ of c90_73r in |·|_*, real, period 1.7450264844328232 ± 1.2×10⁻¹⁵
(mine: 1.7450264844328231643 ± 1.1239×10⁻¹⁵). No fault found. **The light cone of the zero is proved** (*certified* in balls
from the center's ℓ¹ norms): e‖c‖₁² ≤ 0.0229347 < ρ = 0.04 and |Y(0, 1)| ≥ 2.7432 for every point within the radius. The
step to a spacetime stays *conditional* on (H) of A_all_spacetime.md, as for the other solutions. No URGENT.md written.

| rank | finding |
|---|---|
| gap 1 | section 8 calls the cone *numerical evidence*; it is *certified* (note section 5, text below) |
| gap 2 | `far_weighted_block_join.py join` never checks the sha256 of f90r.pkl, f90rx12.pkl; far_weighted_cert.csv has no sha column |
| wording 1 | "32.7 times": join.log, the raw README and join_full3.json give 32.8 (32.7977) |
| wording 2 | Lemma 2: "real when X′ commutes with the reflection"; uniqueness of the zero in the symmetric ball gives it without |
| wording 3 | join.log "iteration factor 2.979" is the factor on the base term, which already holds the block program's 1.5 |

## Branch (from ef19451f6)

```
0f7e62aab proof: review the run at D = 100 and certify the zero's light cone
bfbe545ec review_d100_run: lower bounds of the block's norms from my own columns
a55ec92a3 review_d100_run: own center fields and d Phi, checked against differences
b731c0d24 review_d100_run: add the period and the light cone of the zero
b7d2e80c4 review_d100_run: join of the block's, the defect's and D2's constants
```

Files: `proof/A_far_d100_run_review.md` (110 lines), `solver/inner_conv/review_d100_run.py`,
`solver/inner_conv/data/review_d100_run.csv`; `make_doc_index.py write` changed SOFTWARE.md (one line). No author file edited.
Scratch outside the repository: `/tmp/d100cols` (1.9 GB of columns), logs in `~/outd100run/`.

## Commands (all from solver/inner_conv, `~/venv/bin/python -I`, RAW = `~/ind100`)

| command | exit | decisive line |
|---|---|---|
| sha256sum of both npz; jq on the four JSON; pickle load of both pkl | 0 | all equal 7600ed7d3dbf2651…; meta.fields = sha256 of f90r.pkl |
| `review_d100_run.py fields RAW` | 0 | fields agree to 1.6e-14; dΦ columns agree with central differences to 2.9e-11 |
| `review_d100_run.py join RAW` | 0 | CLOSES, margin 32.495, Z 0.763443, λ 0.79986, every constant equal to 1e-6 |
| `review_d100_run.py cols RAW /tmp/d100cols --numax=83 --procs=4` (2 min, 4 procs) | 0 | 185 files |
| `review_d100_run.py bounds RAW /tmp/d100cols --numax=83 --out=lower.json` (3 min, ulimit -v 5 GB) | 0 | a† 8.900204e7, b 0.5447284, c 0.0706996, d 0.3523992 |
| `review_d100_run.py cone RAW` | 0 | e m² 0.0229347; rt 1.372e-13; the radius could be 4.07e11 times larger |
| `review_d100_run.py planted RAW` | 0 | actual change / bound at most 0.13 |
| `review_d100_run.py period RAW ../../hp/data/delta_all.csv` | 0 | 2π/ω …31643, error 1.1239e-15, difference to the CSV 5.173e-17 |
| `review_d100_run.py all RAW ../../hp/data/delta_all.csv --lower=lower.json --csv=data/review_d100_run.csv` | 0 | writes the table |
| `join --mutate=wrongcenter` / `noG2` / `nosectiona` / `nosection` / `iterf` / `sha` | 1 each | margin 0.021 / disagrees / disagrees / disagrees / assertion / assertion |
| `cone --mutate=cone1.4` ; `planted --mutate=rows` ; `all --lower=… --mutate=col` | 1 each | e m² 0.0450 > ρ ; bounds ÷ 100 fail ; b above its bound |
| `wrap_prose.py --since ef19451f6`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check`, `check_la_sites.py` (in solver/proof), `check_csv_makers.py` | 0 each | |

## What is answered

1. **Forecast** (`forecast.md`, scored): I guessed the (1 + a)/1.02 rescale as the weak seam; it is exact. The assertion and
   the period were right, the cone closes with room. The weak seams were the missing sha checks.
2. **The test from Lemma 2:** R is |X′F(x₀)| in |·|_*, Z the linear part in |·|_*, C = a† K Z̃₂ G² (quadratic part in the plain
   weighted norm, G² = (1 + 1/λ)²). My join of the same JSON constants closes, margin 32.49 (K Z̃₂ 6965.5 from the S = 0.01 row,
   theirs 6900.8; λ 0.79986 against 0.79997). Iteration factors up to 1000 still close (20.7).
3. **The assertion:** `errors` carries 1.5, `exact_block` adds 2 × that term = 3.0 base units; the join needs 2.979. The new
   `f2 <= 2` (1.986 against 2) is right, with 0.7% room; the old `1.5 * f2 <= 2` counted the 1.5 twice.
4. **The block's constants:** own matrix-free columns (3864, powers 0 to 91, harmonics 1 to 83) and dense SVD of the section:
   a† 8.900204×10⁷ (bound 8.9002036×10⁷), b 0.5447284 (0.579992, ×1.065), c 0.0706996186 (0.0706996195, ×1.0000000), d 0.3523992
   (0.362651, ×1.029), a 2.3×10⁻⁷ for my own X′ (0.036454). All below their bounds. c is the tightest.
5. **The light cone:** note section 5. Σ w⁻² ≤ 1364.913 (block 550.066, rest ≤ 814.85, S_F ≤ 28.546), rt ≤ 1.3721×10⁻¹³, E contracts
   on ‖E − E₀‖₁ ≤ 6.71×10⁻¹² (q 0.369), ‖Δc‖₁ ≤ 2.01×10⁻¹³. Room: the weight sums may be 2.4×10¹³ times larger.
6. **The period:** correct, 5.17×10⁻¹⁷ from delta_all.csv at D = 100.0 (read as the CSV's full decimal).
7. **Planted faults:** 9 mutations, each exit 1.

## Not done

- The defect (|X′PF| 1.9×10⁻¹⁶, ‖(1 − P)F‖_w 3.4×10⁻¹⁶) is not recomputed: float64 gives F to 1.7×10⁻¹⁴, and X′ (9×10⁷) amplifies
  noise; a 200-bit F in my arithmetic would need hours.
- No second implementation of the block's certified bounds (the float64 ones are reproduced; the rounding and leave-the-box
  terms are the program's; my columns differ from its section by ≤ 10⁻¹⁵, against its bound 4×10⁻¹⁰ for c).
- The cone's center norms are float64 sums (standard-model error 7×10⁻¹² relative, inflated by 10⁻⁹), not interval sums.
  The remainders of the pickle are taken as the reviewed center constants say.
- The cert csv's quantities (K, M_s, dH, K_Z2) are used as read; their review is the earlier one.

## Anything wrong in the notes

Nothing that changes a result. Wordings and gaps above. A_all.md's table row for D = 100 says "certified"; section 8's own
text says "no second implementation", and the light cone there is still called *numerical evidence*.

## Proposed text changes for section 8 of proof/A_far_weighted_block.md

Replace "32.7 times the room" by "32.8 times" (or "32.79 times") wherever it is quoted. Replace the light-cone bullet by:

> - **Light cone.** For the zero, |x − x₀|_* ≤ 2.32×10⁻¹⁵ gives ‖ΔY‖₁ + |Δω| ≤ 1.372×10⁻¹³ (Cauchy–Schwarz; Σ w⁻² ≤ 1364.9
>   over all coefficients and 550.07 over the block). The four rows of A_finite_D_review.md section 3 then give ‖Δc‖₁ ≤ 2.1×10⁻¹³,
>   e‖c‖₁² ≤ 0.022935 < ρ and |Y(0, 1)| ≥ 2.743, with E a contraction on ‖E − E₀‖₁ ≤ 6.7×10⁻¹². *Certified* in balls
>   ([A_far_d100_run_review.md](A_far_d100_run_review.md) section 5); the rows stay valid up to 4×10¹¹ times that radius.

Replace the last sentence of the status paragraph by: "The block's a†, b, c, d at this center were reproduced to 2×10⁻¹⁰ from
own float64 columns ([A_far_d100_run_review.md](A_far_d100_run_review.md)); the certified bounds have no second implementation."
In Lemma 2 of A_all.md, "and it is real when X′ commutes with the reflection" can read "and it is real", since the reflected zero
is a zero of F in the same ball and the ball has one fixed point of G.

For gap 2, in `join`:

```diff
+    for pk in (f90, f90x): assert fb._Unpickler(open(pk, "rb")).load()["center_sha256"] == o["meta"]["center"], "fields of another center"
+    assert hashlib.sha256(open(f90, "rb").read()).hexdigest() == o["meta"]["fields"], "f90 is not the block run's fields"
```

and a `center_sha256` column in far_weighted_cert.csv (the join looks its rows up by file name).

## Proposed findings row

> F11xx (review of the run at D = 100, #89): the claim holds. A second join, own float64 columns of dΦ (a†, b, c, d within 2×10⁻¹⁰
> of the program) and an ℓ¹ bound for the zero's c (rt 1.37×10⁻¹³, e‖c‖² ≤ 0.022935 < ρ) agree. Light cone of the zero *certified*;
> period 1.7450264844328231643 ± 1.12×10⁻¹⁵ *certified*. Gaps: pickles' and cert.csv's sha unchecked.

## Proposed issue comment

> Independent check of the run at D = 100 (#89). A second join from the same JSON constants closes (margin 32.5; 32.8 in the
> author's). Own float64 columns of dΦ give a† 8.900204×10⁷, b 0.54473, c 0.070700, d 0.35240 on the section, the program's
> values; each lies below its certified bound (b ×1.065, d ×1.029, c ×1.00000001). The corrected assertion is right: the defect's
> section takes 3.0 base units of the iteration term, the join needs 2.979. Period: 2π/ω = 1.7450264844328231643 ± 1.12×10⁻¹⁵, 5.2×10⁻¹⁷
> from the direct solve. Light cone of the zero: ‖ΔY‖₁ + |Δω| ≤ 1.37×10⁻¹³ from the weighted radius, E contracts on 6.7×10⁻¹²,
> ‖Δc‖₁ ≤ 2.0×10⁻¹³, e|c|² ≤ 0.022935 < 0.04 and |Y(0, 1)| ≥ 2.743 (balls). Gaps: the join does not check the pickles' sha256, and
> far_weighted_cert.csv has none. The defect was not recomputed. Note: proof/A_far_d100_run_review.md.
