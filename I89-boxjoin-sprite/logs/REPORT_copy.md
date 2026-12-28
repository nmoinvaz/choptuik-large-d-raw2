# Report: the ends of the new box and its light cone (#89)

Started 2026-12-28 02:09 UTC, written 03:45 UTC (1 h 36 min of the 4 h). Branch `wip/i89-boxjoin` of `~/wboxjoin`, from 9d778f488. Patches: `~/outboxjoin/patches/`
(7 files). Raw output, ready for `choptuik-large-d-raw2`: `~/outboxjoin/raw/I89-boxjoin-sprite/` (README.md first, 37 MB).

## Verdict

**Both joins can hold with the numbers at hand. No join and no cone bound is claimed for the box: its center and its radius do not exist.**

For the author, now (the task asked for this in the first hour; I have no channel to send it earlier):

1. **The rule of A_far_box.md 5.6 fails at 1/98 with the settled ρ_new = 41/1024.** (a) needs ρ_old ≥ ρ_new and the D 100 proof is at ρ = 1/25. (b) needs
   r_new ≤ 1.449×10⁻¹⁵, below the box's expected 2×10⁻¹⁵.
2. **The old proofs are unique in much larger balls than their radii** (Lemma 2's contraction, section 1 of the note), and a join needs only that:
   D 100 unique below 7.6074×10⁻¹⁴ (32.8 × 2.3195×10⁻¹⁵), box 5 below 4.1431×10⁻¹² (6.9 × 6.035×10⁻¹³). Then dist + κ r_new ≤ r′ allows
   r_new up to 4.7523×10⁻¹⁴ at 1/98 (κ 1.6008) and 6.95×10⁻¹⁴ at 1/173 (κ 59.154), on the test centers at hand.
3. Your numbers are right: 4.15×10⁻¹² and 7.6×10⁻¹⁴ (the first is 4.143×10⁻¹² with the printed Z, C moved outward).
4. The cone is not binding: on a stand-in polynomial through float64 centers at the 7 nodes of [1/173, 1/98] (D 100.5 to 173.4), e m² ≤ 0.02457 against
   ρ = 0.04004 in **3 pieces** (|Y(0,1)| ≥ 2.733); the test holds for any r_t up to 9.5×10⁻³, i.e. r_new up to 1.6×10⁻⁴.
5. A conv.py state (`c90_73r`) and an `nk_point.py` center are the same point to 2.5×10⁻¹⁴ at D 100 after the ρ^p conversion (28 apart if ρ is mixed up), so the
   new box's conv-format center can be compared with box 5's polynomial directly.
6. c90_73 is 4.64×10⁻¹³ from c90_73r in the D 100 star norm (1.7×10⁻¹² in ℓ¹): six times the uniqueness radius. It cannot be the join's center.

## Commits (git log 9d778f488..HEAD)

```
93ef8e292 far_box_ends: uniqueness radii of box 5 and D 100, distances in balls
1e1bb0f16 far_box_ends: planted ends and the mutations of the checks
715e21390 far_box_cone: the light cone over the new box by cone_range's pieces
cfb597e55 notes: the ends of the new box and its light cone, first part
e002b5fca far_box_ends: refusal checks, --out; far_box_cone: outcome wording
0e025d3ce notes: A_far_box_ends cone mutations; SOFTWARE.md index
dea34b6a5 notes: A_far_box_ends section order and the cut pieces' reason
```

Files: `solver/inner_conv/far_box_ends.py`, `solver/inner_conv/far_box_cone.py`, `proof/A_far_box_ends.md`, `SOFTWARE.md` (the index `make_doc_index.py write` makes).
No file of the author is edited.

## Commands, exit codes, decisive lines (all from `~/outboxjoin/raw/.../logs/`, run from solver/inner_conv)

| command | exit | decisive line |
|---|---|---|
| `far_box_ends.py unique` | 0 | box 5 unique in 4.1431e-12 (printed values unrounded: 4.1509e-12); D 100 in 7.6074e-14, C(r) 3.1094e12, C(r′) 3.1095e12 |
| `far_box_ends.py check` | 0 | 24 ok |
| `far_box_ends.py check --mutate=shift` / `rho` / `tail` / `J0` / `norms` / `unique` | 1, 1, 1, 1, 1, 1 | each prints its own FAIL lines (shift: dist 1.0e-11 > 1.0e-12; rho: conversion differs by 5.9e-4; tail: 1.67e-5 against numpy 5.58e-4; J0: refused; norms: star 3.9e-12 inside, l1 4.0e-11 outside; unique: the 3e-9 case refused) |
| `dist box4 box5 --e=1/198` (ℓ¹, 41/1024) | 0 | 4.119575e-25 (stored 4.12e-25) |
| `ends e98_73r.json` (new = old = c90_73r, r_new 2e-15) | 0 | dist 1.6e-59, κ 1.6008, holds for r_new up to 4.7523e-14 (`far_box_join.py numbers`: 1.449e-15) |
| `ends e98_73.json` (new = c90_73) | 1 | dist 4.636e-13 > 7.607e-14 (forecast: fail; the size was forecast 4.6 times too small) |
| `ends e173.json` (new = float64 nk_point center at D 175) | 0 | dist 3.17e-14, κ 59.1542, holds for r_new up to 6.9502e-14 |
| `ends e98_73r.json --mutate=shift` / `rho` / `J0` / `unique` | 1, 1, 1, 1 | dist 1.0e-11; dist 2.04; REFUSED J0 45 against 90; need 3.20e-15 > 2.32e-15 |
| `ends e173.json --mutate=shift` / `unique` | 1, 1 | dist 1.0e-11; need 6.23e-13 > 6.035e-13 |
| `refusals.py` (12 specs) | 11 × 1, 1 × 0 | wrong old M, λ, J0, new J0, old center file, either sha256, ρ_new < ρ_old, box 4's polynomial at 1/173, e outside box 5, block beyond the center: each REFUSED; equal ρ 1/25 at D 100: ok |
| `dist` nk_point D 100 against c90_73r | 0 | ℓ¹ 2.52e-14; star (D 100) 8.05e-15; `--mutate=rho` 28.09 |
| `dist` nk_point at D150 node 0 against the conv node (M 21) | 0 | ℓ¹ 6.2e-5 (2.1e-6 on the common support: the M = 21 system differs) |
| `mkcheb` + `dist` on D150nodes (13 nodes) | 0 | K_c 13: 3e-15 to 2e-14 from the node; K_c 6: 4e-13 to 1.1e-12 |
| `far_box_cone.py run box5_poly.json --box=1/198,1/173 --rnew=1.0296e-14 --sub=32` | 0 | the stored row of A_finite_D.md 6 again: m 1.5178264, e m² 1.3273e-2, ρ/(e m²) 3.0166, Y(0,1) 2.7314, up to r_t 4.76e-2 |
| `far_box_cone.py run test_poly7.json --box=1/173,1/98 --rnew=1e-14 --sub=16` | 0 | 16 pieces, e m² 0.023351, defect 1.2e-11 |
| the same with `--sub=1 --maxdepth=6` | 0 | **3 pieces**, e m² 0.024572 (ρ/(e m²) 1.6295), Y(0,1) ≥ 2.7331545, closes up to r_t 9.5e-3 |
| `far_box_cone.py check box5_poly.json` | 0 | 4 ok |
| `... check --mutate=nochange` / `nodes` | 1, 1 | the ball accepted (m = n_c); the peak and the ball accepted (nodes only) |
| `far_box_cone.py run box5_poly.json ... --mutate=cone` | 1 | e m² 0.122 > 0.0400, 2 pieces do not close |
| lints at the root: `wrap_prose.py --since 9d778f488`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check`, `check_csv_makers.py`, `solver/proof/check_la_sites.py` | 0 each | no CSV is added; `make_doc_index.py write` changed SOFTWARE.md |

The centers: `nk_point.py ... --centre=1` walks (float64 goal, |F| 5e-15 to 1e-14), D = ∞ → 300 → 250 → 200 → 175, then 7 nodes and D 100, `chain.sh`, `node_one.sh`, `d100.sh` in the raw folder.

## Forecasts scored (`forecast.md`)

Right: c90_73r against itself; c90_73 fails; box 4 / 5 distance; the cone's numbers. Wrong: c90_73's distance (4.6 times larger); the number of pieces (60 to 200
forecast, 3 to 16 needed) and the time of the cone run (2 min, not 5 to 15); the chain's time (40 min, not 10 to 30); the D 100 format check (2.5e-14, better than 1e-12 to 1e-8).

## What is not done

- The joins and the cone for the box itself (no center, no radius): `ends` and `run` wait for a `conv_cheb` center, its sha256, the declared J, M, J₀, λ, ρ and r_new.
- The unrounded Z, C of box 5: `nk_box.py join` on `box5_join_inputs.tar.xz` of raw `I361-box5-win2` prints only the rounded ones; I used the printed values moved outward (−0.19% on r′).
- A conv.py solve at D 175 for the conv-against-nk comparison: `conv.py go` from c90_73r (M 73, J 90) used 4 GB and ran 20 min without output; I killed it. The comparison was
  made at D 100 and D 150 instead.
- No second implementation. `far_box_ends.py` shares with the author's `far_box_join.py` the conversions κ (`kappa_star`, `kappa_l1`) and with `review_d100_run.py` the sums S_B², S_tot²;
  the κ are derived again in the note and tested by the author's planted vectors, not by mine. `far_box_cone.py` runs `cone_range.py`'s `certify_interval` unchanged. The distances,
  the ρ conversion, the uniqueness radii and the refusals are mine.
- The cone's windows (100 powers, 64 harmonics) and the 100-bit balls are `cone_range.py`'s; the 3-piece result is for the stand-in, a float64 polynomial.
- The independent review of this note and these programs.

## Wrong or stale in the files of the other agent

1. A_far_box.md 5.6, rule (b): uses r_old where the uniqueness radius is enough; (a) is unavailable for ρ_new > ρ_old. The text "so (a) applies" at 1/98 is for equal ρ only.
2. `far_box_join.py end()` does not compare J₀ of two star norms (the review's F6a); `far_box_join.py numbers` still prints the 1/173 end with ρ_new = 1/25.
3. A_far_box.md 5.1: "with the joins of 5.5" should be 5.6.
4. `data/nk_box5.json` and the other records store Z, C, R, r rounded to nearest at 3 to 4 digits; a radius of uniqueness needs them rounded up.
5. `far_weighted_block_join.py` leaves `ctx.prec` at 128 and `kz2_of` then returns None silently; an importer must set 200.
6. The task text says c90_73 is "about 10⁻¹³" off; it is 4.6×10⁻¹³ (star) and 1.7×10⁻¹² (ℓ¹).
7. The conv.py `rho` is the float 0.05; `far_weighted_cert.Center` divides by `arb(0.05)` (the double, not 1/20). My programs follow it; the box's code must too.
8. `wrap_prose.py --write` has no path argument and rewrote AGENTS.md, REPORT_i89box.md and A_far_box.md on my branch (reverted before every commit).

## Proposed findings row (status word: *certified* for the arithmetic, *proved* for the lemma)

The old proofs at both ends of the new box are unique in balls 32.8 (D 100: 7.61e-14) and 6.9 (box 5: 4.14e-12) times their radii (proved, Lemma 2). A join needs the new ball inside that, so r_new may reach 4.75e-14 (1/98) and 6.95e-14 (1/173) on test centers (certified arithmetic; no join claimed). Cone on a stand-in polynomial: e m^2 <= 0.0246 < 0.0400 in 3 pieces (numerical evidence).

## Proposed issue comment

The ends of the new box [1/173, 1/98] can join. The rule of A_far_box.md 5.6 asks the new ball to lie in the old proof's own ball. With ρ_new = 41/1024 that fails at 1/98: (a) needs
ρ_old ≥ ρ_new, and (b) allows r_new ≤ 1.449×10⁻¹⁵, below the expected 2×10⁻¹⁵. The old proofs are unique in larger balls (Lemma 2's contraction, Z + C′r′ < 1, with C′ followed to the larger ball):
D 100 below 7.6074×10⁻¹⁴, box 5 below 4.1431×10⁻¹² (printed Z and C moved outward). The join needs dist + κ r_new ≤ that radius. The note is `proof/A_far_box_ends.md`, the programs
`far_box_ends.py` and `far_box_cone.py`, the branch `wip/i89-boxjoin`. No join is claimed: the box's center and radius do not exist yet.

| end | old proof | unique below | κ | test center, distance | r_new may reach |
|---|---|---|---|---|---|
| 1/98 | D 100 (star, ρ 1/25) | 7.6074×10⁻¹⁴ | 1.6008 | c90_73r itself: 0; c90_73: 4.64×10⁻¹³ (fails) | 4.75×10⁻¹⁴ |
| 1/173 | box 5 (ℓ¹, ρ 41/1024) | 4.1431×10⁻¹² | 59.154 | float64 center at D 175: 3.2×10⁻¹⁴ | 6.95×10⁻¹⁴ |

The light cone needs only r_new (through r_t = κ_ℓ¹ r_new). On a polynomial through float64 centers at D 100 to 175, e m² ≤ 0.02457 < ρ = 0.04004 in 3 pieces of e, |Y(0,1)| ≥ 2.733,
and the test holds up to r_new = 1.6×10⁻⁴. The box's own run needs its center as a conv_cheb file, with its hash, and r_new.
