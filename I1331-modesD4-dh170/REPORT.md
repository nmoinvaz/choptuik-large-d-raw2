# #1331 report: growing modes at D 4 for solutions 2 and 3 (dh170, 2026-12-26 20:24 UTC to 2026-12-27 06:45 UTC)

Status words: solution 2 *numerical evidence, counted* (box closes at M 32). Solution 3 *numerical evidence, found* (no box).

## Verdict

| solution | D | growing modes | rates λ | basis | M |
|---|---|---|---|---|---|
| 2 | 4.13125 | 3 | 1.1091290851, 1.7532817046, 2.8512381166 | counted | 32; 48 found |
| 3 | 4 | 5 real, no complex zero searched | 0.7126207, 1.1275299, 1.6793395, 2.1906314, 3.0925268 | found | 64; 96 for two |

Both match t5's guess (3 and 5, 2n-1). Solution 3's five are the real ones on 0.19-4.55; a complex zero would add to it.

## Solution 2 (M 32 box, M 48 by lifting)
Box 0.04-2.5, -0.05-0.55i: winding 4 = 6 zeros less 2 poles, sum 3.343177 -0.336941i, ratio 0.0, 172 values, 4855 s.
Zeros: gauge u-shift 0.2018; physical 0.6553, 1.0359, 1.6845 (constraint 1.9e-3, 1.1e-3, 1.4e-3 at M 32; 9.8e-6, 7.7e-6, 5.5e-6 at M 48;
rates agree to 5e-11, 1.5e-10, 1.2e-9); violating 0.115+0.164i (does not persist at M 48) and 0.304+0.5i (persists, constraint 0.5).
The gauge zero was missed by the first ellipse (60 points) and found by a small one around mu.

## Solution 3 (M 64, M 96 for two)
Found on thin ellipses of the real axis, refined (|Mv|/|M||v| 3e-17 to 4e-17), classified by `kinds`.

| rate | lambda | constraint M 64 | constraint M 96 | rate diff M 96 - M 64 |
|---|---|---|---|---|
| 0.6422228 | 0.7126207 | 1.5e-4 | not run | - |
| 1.0161443 | 1.1275299 | 1.1e-4 | 1.5e-7 | 2.4e-12 |
| 1.5134421 | 1.6793395 | 5.6e-5 | 4.0e-8 | 1.2e-12 |
| 1.9742247 | 2.1906314 | 2.1e-5 | not run | - |
| 2.7870244 | 3.0925268 | 7.7e-5 | not run | - |

Gauge u-shift at 0.20937 (constraint 2.0e-4, angle 2.8e-5). A zero near 0.2936+0.1826i (from a fat ellipse) violates (constraint 1.0).
Covered on the real axis at M 64:

| piece | ellipse | result |
|---|---|---|
| 0.19-0.69 | 0.44, 0.25 x 0.1, 20 pts, 8 cols | WEAK gap (7 kept of 8, 7x); same two zeros 0.2094, 0.6422 (shift 1.2e-1 for 0.6422) |
| 0.15-1.05 | 0.6, 0.45 x 0.15, 24 pts, 12 cols | WEAK gap (3x, 11 of 12 kept); 0.2094, 0.6422, 1.0161 |
| 1.0-1.4 | 1.2, 0.2 x 0.1, 16 pts, 8 cols | WEAK gap (8x, 3 of 8 kept); only 1.0161 |
| 1.35-3.65 | 2.5, 1.15 x 0.15, 36 pts, 14 cols | clean, gap 2e9 after 3: 1.5134, 1.9742, 2.7870 |
| 2.75-4.55 | 3.65, 0.9 x 0.12, 28 pts, 8 cols | clean, gap 2e12 after 1: 2.7870 |

Sign scans of det M at 0.05 steps (`logs/scan_s3_M64_*.log`): the sign changes only between 0.6 and 0.7 and between 0.95 and 1.05
in 0.25-1.4, as the zeros 0.6422 and 1.0161 require. A sign scan cannot see a pair of zeros between two points or a complex zero.
INCOMPLETE and stopped: two fat ellipses (0.5 and 1.5, half-axes 0.55 x 0.42, 24 points, 2 h each; poles at Im 0.5 inside); the 60-point ellipse
of the first try was killed after 2 h; two more fat ones (2.5 and 3.4/3.5) were not run. Not searched: every zero with |Im| above 0.15, and
the strip's gauge zeros at -mu, 0.

## Commands and exit codes (worktree choptuik-modesD4, venv-1326s5)
`rt_shoot_modes.py check` exit 0. `--mutate=drop|basis|sign|ratio|ring`: 1, 1, 1, 1, 1. Own control (1.0359 left out of the closed M 32 box): exit 1
(5 zeros against winding 4 and 2 poles). Lints: wrap_prose --since origin/main 0, proof_status_lint 0, check_links 0, make_doc_index write/check 0/0,
check_csv_makers 0, check_la_sites 0. (`wrap_prose.py --write` also re-wraps AGENTS.md; I reverted that each time.)
Control: solution 1 D 4 M 16, boxes 1.1-2.5 winding 0 (201 s) and 0.05-1.1 winding 2 (293 s): same as `rt_boxes.csv`.

## Forecast scores (forecast.md)
F1 hit (sol 2 has 3). F2 hit (sol 3 has 5, 35%). F3 MISSED: the largest rate of sol 2 is 1.68 against my 0.9, of sol 3 2.79 against my under 1.2.
F4 hit. F5 timing: every box and ellipse took 2-3x my guess (load 10). F6 hit.

## Discrepancies and tooling
- `rtshoot_ref` supports M 16, 24, 32 only: M 48 and 96 need a build with `--features all-sizes,large-sizes` (27 min).
- `--scan=a,b,1` gives a NaN. Use n >= 2.
- A 24-point fat ellipse gives INCOMPLETE; thin ellipses along the real axis (Im 0.1-0.15) work; refinement at M 64 takes 8-15 min per vector, at M 96 60-94 min.
- The first message to t5 at 00:10 UTC gave a guessed clock time (00:05 by `date -u`).
- 0.6422 first came out of a fat ellipse with |Mv| 4e-7 (not converged); the converged value is from the thin one.

## Not done
- No box for solution 3, no M 48 box for solution 2, no M 96 for 0.6422, 1.9742 and 2.7870 (t5: no further M 96), no complex-zero search.

## Proposed findings row
`F686: solution 2 has 3 growing modes at D 4.13125 (box M 32 closes, 6 zeros less 2 poles; M 48 agrees to 1e-9) and solution 3 has 5 real at D 4 (found at M 64, two kept at M 96); thin real-axis ellipses work where fat ones stay INCOMPLETE. #1331, raw I1331-modesD4-dh170.`
