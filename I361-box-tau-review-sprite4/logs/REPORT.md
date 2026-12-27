# REPORT: independent review of the raised cutoff N₀ in solution 2's box certificate (#361)

Independent reviewer, branch `wip/i361-taurev` (from 75621f038). Start 2026-12-27 00:01 UTC, end 01:09 (the cap was 4 hours).
Note: `proof/A_all_second_box_tau_review.md` (120 lines). Code: `solver/inner_conv/review_box_tau.py`. Raw output (logs, norms, the copies of the
author's program, the stand-in `X.npy`): `~/outtaurev/raw/I361-box-tau-review-sprite4/` . Patches: `~/outtaurev/patches/`.
FIRST.md and URGENT.md were not needed: no step of the argument failed.

## Verdict

**May N₀ be raised: yes, to any power at or above the window (J_c + dN = 210).** It is not free below it. For N₀ ≥ N the frozen map Φ̃ = H̃Φ₀ maps the very
ball E was enclosed in into itself (the window's powers see the same H, the remainder bound uses |H| ≤ 1, true of H̃), so every stored weighted norm bounds the
H̃ fields; for N₀ < N the powers N₀+1 to N change and nothing bounds them. `assert at >= p.N` is therefore a condition of the proof, not a convenience.

**Are the new numbers bounds: yes.** Two checks that share nothing with the author's chain agree: (1) my chain in `arb` (own derivation) gives 0.953 of the
author's tF and 0.987 to 1.000 of his tV on the same weights, at N₀ = 210 and 300, for samples 0, 13, 26 (the 0.953 is 1/1.01⁵, the author's five 1.01 factors);
(2) a dense small case (section 5 of the note) has the change of every stage, of V's columns and of X′F below my bound at 16 settings. What they share: the field
enclosures (`State`, `Exact`) and `grow`, which this review does not cover, and the 7 stored samples. My ellipse stage reproduces the stored B at 300 from B at 210
to 4 digits (nine ellipses, both columns), and the author's own program, run on a copy, reproduces the stored sample 13 (tV, tF, B to 10⁻¹³) and sample 26.

**Does anything else depend on N₀ = 210: no.** In all `nk_*.py` N₀ enters `nk_box.py` lines 138, 139 (the exponents of τ) and 150 (`last` in `ellipse`, from
`ex.N`); `nk_box_probe.py` has copies for a sizing probe (its n₀ = 20 to 48 lie below the window, so those τ are not bounds by 2a; nothing quotes them as bounds).
The samples' own bounds, `high`, `wide`, C and the polynomials are for the true H. Texts that say "frozen above N" or dN = 80 now read as 210 (findings 4).

The join with my own program, on the seven samples (the other 20 are not here; the quantities are monotone in e over these), closes at 300: Z = 0.9093, R = 1.464×10⁻¹⁶,
ellipses 30 (degree 12 and 22), (1−Z)² = 8.2×10⁻³ against 2CR = 6.1×10⁻⁴; at 210 it does not (R = 5.4×10⁻¹¹). Z could rise to 0.975 and R grow 13×.

## Findings (ranked)

| # | rank | where | what | cost |
|---|---|---|---|---|
| 1 | gap in the argument | docstring of `nk_box_tau.py`, A_all.md §7 | "N₀ is a free choice" is true only for N₀ ≥ the window; the reason (same ball) is written nowhere | docstring, 3 lines (diff 1) |
| 2 | gap in the argument | `nk_box.py join` | `freeze` is ignored: samples of f210 and f300 mixed give a verdict; B at 300 with τ at 210 is not a bound | 6 lines in the wrapper (diff 2) |
| 3 | wording | docstring | "the norm beyond the window times 1 + that bound": it is |H̃′ − H| ≤ 1 + g_H on every power above the window, times the argument's remainder; the factor 1 + max η is not needed (η ≤ 0.78 < 1 + g_H ≥ 2.0 anyway) | docstring |
| 4 | wording | `nk_box_record.py`, `data/nk_box_solution2.json`, A_all_second_box.md | the record keeps dN = 80 and no N₀, so it reads 210; the note says "H frozen above the power N" | diff 3 and text 4 |
| 5 | wording | the controls `--mutate=XA|power|freeze` | all compare at N₀ = 210 only and shift both calls: a fault in the dependence on N₀ passes (TE one power too high at 300: tF 1.21×10⁻²⁶ for 1.63×10⁻²⁶, exit 0; the pole read at 210 for the new B only: exit 0, B(35) finite for ∞) | add the check of the note's section 4 to the procedure |
| 6 | wording | `nk_box_tau.py` weights | `good[-1:-6:-2]` keeps 1.40, which has no enclosure, so samples 6, 13, 23 get weights 1.30, 1.20 and tF(210) 1.75×10⁻¹¹ where 1.35 gives 9.0×10⁻¹⁵ (3000× lower); at 300 no effect on the join | none needed |

Nothing is wrong in a stored number. Not a finding but worth knowing: |Δ| ≤ 1 loses nothing at e ≤ 10⁻⁴ (H_N₀ ≈ 0.94); each integral loses 1/(j+1), so tF at 300 is about 10⁻³ above what it could be.

## Diffs and text changes (proposed, nothing applied)

Text 1, docstring of `nk_box_tau.py` (not in the tag). After "N0 is a free choice." add: "At or above the window: then H and the frozen H agree on every power of the
window, the remainder bound |H| <= 1 holds for both, and the ball E was enclosed in holds the frozen fixed point too, so every stored norm bounds the frozen fields.
Below the window the powers N0 + 1 to N change and nothing bounds them." Replace "For powers between the window's end and N0 the norm beyond the window, times 1 + that
bound, holds the change of H already." by "On every power above the window the frozen H at e' differs from H at the center by at most 1 + g_H (|H| <= 1, |frozen H| <= g_H); that times the
remainder of the argument is the term of `change` that holds them."

Diff 2, `nk_box_join_curv.py` (a wrapper, not hashed), after the line `assert [v for v in sys.argv[1:] if not v.startswith("--")][:1] == ["join"], "only join"`
(run on the seven stored samples of f300 by my test: prints 300; on f210 (no key) it prints "the window"):

```diff
+import numpy as np  # noqa: E402
+_a = [v for v in sys.argv[1:] if not v.startswith("--")]
+_fr = {float(v["freeze"]) if "freeze" in v.files else None for v in (np.load(os.path.join(_a[4], f"s{_a[7]}_{i}.npz")) for i in range(int(_a[7])))}
+assert len(_fr) == 1, f"the samples are frozen at different powers: {_fr}"
+print(f"H frozen above the power {_fr.pop() or 'the window'} in every sample", flush=True)
```

Diff 3, `nk_box_record.py` (untested; the key `freeze` is in the f300 samples), in the dict `record` after `"nodes"`:

```diff
+              "N0": int(float(samples[0]["freeze"])) if "freeze" in samples[0].files else int(opt["Jc"]) + int(opt["dN"]),
```

Text 4, A_all_second_box.md, the paragraph on τ: "from H frozen above the power N, which grows with ‖X′A‖" → "from H frozen above the power N₀ (the window's 210 gives 3.5×10⁻² at sample 13;
300 gives 1.12×10⁻², the rounding of X′; samples frozen at 300 are in `box10002_f300`)". A_all.md §7, after "H̃ equals H for j ≤ N₀": "N₀ must be at least the window N = J_c + dN: only then do
the stored weighted norms, enclosed over E's ball, hold for the H̃ fields." The "first order" sentence of the τ paragraph needs no change (the 1.01 factors cover it).

## The branch

- `76abf0a10` review_box_tau: add an independent bound of H frozen above a power
- `2b183c9b3` proof: review of the raised cutoff N0 in the second solution's box

## Commands (all under `nice -n 10`; every run of mine under `ulimit -v`; logs in the raw folder)

| command | exit | decisive line |
|---|---|---|
| author's copy (tag assertion removed, stand-in `X.npy`), sample 26, `--freeze=300` (486 s) | 0 | "frozen above 210: tau 1.150593e-02, 8.766078e-15; stored 1.150593e-02, 8.766078e-15: the same"; "frozen above 300: tau 1.12e-02, 1.63e-26" |
| the same, sample 13 with the ‖X_k‖ solved from the stored B (467 s) | 0 | 18 ellipse bounds "the same"; the output equals the stored f300 sample: tV 8×10⁻¹⁴, tF 0, B 3×10⁻¹⁶ relative, ∞ at the same places |
| `review_box_tau.py norms` 13, 0, 26 (1259 s, 604 s, 603 s) | 0 | the enlarged unit norms at weight 1 equal the stored `n` bit for bit (relative difference 0.0, three samples); weights 1.40 and 1.45 have no enclosure at 13; remainder 2.4×10⁻³¹ at 1, 1.7×10⁻⁸ at 1.3 |
| `review_box_tau.py tau` samples 0, 13, 26 | 0 | sample 13, author's weights, 210: mine 3.4336×10⁻², 1.6687×10⁻¹¹ for stored 3.4800×10⁻², 1.7516×10⁻¹¹; 300: tF 9.278×10⁻²² for 9.739×10⁻²² |
| `review_box_tau.py ellnorms` 13, `ellipse` | 0 | from B(210) to B(300): x1.0000 at all nine ellipses, both columns; R = 70 beyond the pole refused; η ≤ 1 + g_H |
| `review_box_tau.py ellipse --mutate=pole` | 1 | R = 70 "NOT refused" and the refusal of R = 35 differs from the stored |
| `review_box_tau.py join` f300 (seven samples) | 0 | author's cosine: Z 0.9093, R 1.464×10⁻¹⁶, "CLOSES", 8.2×10⁻³ against 6.1×10⁻⁴ |
| `review_box_tau.py join` f210 | 1 | "DOES NOT CLOSE": 1.3×10⁻³ against 2.3×10² |
| `review_box_tau.py direct` (`direct1.log` to `direct3.log`; selftest runs one e) | 0 | 16 settings, every stage below its bound; no "a stage is above its bound" line |
| `review_box_tau.py ez` | 0 | the largest ratio 1.1115, 1.4224, 1.8110, 2.3619 against 1/cos 1.119, 1.457, 2.525, 5.759 |
| `review_box_tau.py selftest NORMS13 NORMS0 ELL13 j210 j300` | 0 | 14 lines "ok": seven planted faults exit 1 (`exponent --mutate=highN0`, `ez --mutate=cosine`, `tau` with `dropdelta`, `nocontract`, `x0`, `ellipse --mutate=pole`, `join --mutate=mixed`) |
| author's copy with `FAULT=Tdlow` (sample 26) | 1 | "NOT THE SAME": tau 1.160644e-02 for 1.150593e-02 |
| `FAULT=Twlow` (26) | 0 | numbers the same: Tw is never the larger of Td, Tw |
| `FAULT=TEhigh` (26; one power too high at N₀ ≠ 210) | 0 | tau at 300 1.21×10⁻²⁶ for 1.63×10⁻²⁶, regression "the same" |
| `FAULT=polenew` (13; pole read at 210 for the new B only) | 0 | B(35) 5.1×10¹⁶ for ∞ |
| `FAULT=noguard` (26; a weight without an enclosure) | 1 | traceback, `Norms` has no attribute `n`: no control, a crash |
| `wrap_prose.py --since 75621f038`, `proof_status_lint.py`, `check_la_sites.py` (solver/proof), `check_csv_makers.py`, `make_doc_index.py check` after `write` | 0 | "0 of 327 files gained prose lines over 120"; "0 left"; "pass" |
| `check_links.py` | 1 | proof/A_all.md:289 `A_all_box.md`: missing file. Not from this branch: it is the same at 75621f038 (A_all.md is untouched) |

## The code against the derivation (nk_box_tau.py at 75621f038)

| lines | what | copy or new |
|---|---|---|
| 21–22, 30–36 | options read off the command line, imports, `assert mutate...` | new |
| 40–43 `Frozen` | `Exact` whose `.N` is N₀, read by `ellipse` in `last` only | new |
| 46–52 | `tau`, loop over weights: TE, Td, Tw | copy of `nk_box.py` 134–139 with p.N → N three times; `N -= mutate == "power"` and `if TE == np.inf` are new |
| 53–57 | tE, dc, dW, dZ, ds, dG, dP, dd, tV, tF | copy of 140–142; the two asserts → `return inf`; o["w0"] → mt.w0 |
| 62–72 | read the sample, check N and i (the tag test was removed in my copy only) | new |
| 73–77 | the state without X′, k2, de, low, w1, k | copy of 124–128 of `sample` |
| 74–76 | `near`, `far`, XA, `norms` | copy of 127–128 |
| 78 `bound` | τ and B at N₀ | new; `ellipse` is the unchanged `nk_box.py` function |
| 79–81 | regression at p.N against the stored values to 1e-9, exit 1 | new |
| 83–90 | `assert at >= p.N`, bound at N₀, save | new |

`Frozen.__call__` passes to `Exact` unchanged. `ellipse` reads `ex.N` once (`last`), and `change` never reads it, so N₀ enters B only through g_H.
The stored sample's tag was not checked (`X.npy` and 1b30b671c are not in this checkout); this `nk_box.py` has the sha256 `nk_box_join_curv.py` names (a9d27153bcfc).

## Not done

- The real inverses and the 20 other samples: the join is on seven. My `join` treats the others as not larger; Z has 0.066 of room.
- The author's time and memory (17 min, 2.6 GB): my copy ran 8 min and under 0.6 GB (sampled, not `VmHWM`) because the stand-in `X.npy` holds only the ‖X_k‖.
- The pole read at 210 everywhere (`FAULT=poleall`): a third process of the author's program was refused by the permission check; my own `ellipse --mutate=pole` covers it.
- The tag of the samples, the fields' enclosures and `grow` (outside this review), a second implementation of `Exact`.
- My dense test has N₀ below its window: it tests the chain, not the ball argument of 2a; that argument is by hand only.

## Forecast, scored (forecast.md)

The most likely error I named was a factor (1 + max η) from the window's rows too small for the powers above it, and `last` read from the window N. Neither is an
error (the first is not needed, the second is read from N₀ through `Frozen`): wrong. What I missed and found: N₀ ≥ window is needed for the same-ball argument, the join does not read
`freeze`, and the controls do not test the dependence on N₀. Run times: the author's copy 486 s for 950 ± 150 (wrong, no X′ loaded); my norms stage 1259 s for 1000 to 1500
(right); tF(300) in 10⁻²⁷ to 10⁻²¹ (right, 1.7×10⁻²⁶); the ratio 1.3^−90 right for the author's weights, 1.35^−90 for mine.

## Proposed findings row

`F-361-tau | N0 of tau and B in solution 2's box may be any power at or above the window: E's ball holds the frozen fields. At 300 the seven stored samples join (Z 0.909, (1-Z)^2 8.2e-3 > 2CR 6.1e-4). join ignores freeze; the controls test 210 only | conditional (nk_point.py's field enclosures) | proof/A_all_second_box_tau_review.md`

## Proposed issue comment

Review of the raised cutoff N₀ in solution 2's box: the stored samples frozen at 300 are bounds, and N₀ may be raised to any power at or above the window (210). For N₀ ≥ the window the frozen map has E's own ball, so the stored weighted norms hold for it; below the window they do not.
My own chain (ball arithmetic, own derivation) gives 0.953 of the author's tF and 0.987 to 1.000 of his tV on the same weights for samples 0, 13, 26; a dense small case has every stage's change below my bound at 16 settings; the author's program on a copy reproduces the stored sample 13 and 26. On the seven samples the join closes at 300 (Z 0.909, (1−Z)² = 8.2×10⁻³ against 2CR = 6.1×10⁻⁴) and does not at 210. Two gaps: `join` ignores `freeze` (a mix of f210 and f300 passes; a six-line check in `nk_box_join_curv.py`), and the controls compare only at 210, so a fault in the dependence on N₀ passes (shown by two planted faults). Note: proof/A_all_second_box_tau_review.md, code: solver/inner_conv/review_box_tau.py (`selftest`).
