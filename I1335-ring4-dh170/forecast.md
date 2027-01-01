# Forecast: end of solution 4's last pair of light rings (written 2026-12-31 22:41 UTC, before any computation for solution 4)

Inputs: the three known ends, E1 = 3.46268, E2 = 3.74047 (3.7412 in the second study), E3 = 3.87042
(notes/RING_MAP.md section 5). Script and output: r0/forecast_rules.py (only these numbers; no solution 4 data read).

| rule | constants | check on the known | E4 | limit as k grows |
|---|---|---|---|---|
| A: steps shrink by a fixed ratio (0.468) | 3 (fits 3 numbers, no check) | none | 3.931 (3.930) | 3.985 (3.982) |
| B: k/(D-2) linear in k | 2 | from k=1,2 predicts E3 = 3.858 (-0.012) | 3.923 from (1,2); 3.943 from (2,3); 3.936 all three | D = 4.15 to 4.20 |
| C: step from k to k+1 is s/k | 1 | predicts E3 = 3.879 (+0.009) | 3.957 to 3.963 | none (log divergence) |
| D: D_inf - c/sqrt(k) | 2 | from k=1,2 predicts E3 = 3.8635 (-0.007) | 3.937 to 3.948 | D_inf = 4.41 to 4.45 |
| D': D_inf - c/k | 2 | predicts E3 = 3.833 (-0.037): fails | 3.88 or 3.935 | 4.02 or 4.13 |
| D'': D_inf - c/k^2 | 2 | predicts E3 = 3.792 (-0.078): fails | 3.81 or 3.916 | 3.83 or 3.97 |

Rules that fail their own check on E3 (D', D'') are not used. Rules A to D pass or have no check.

**Forecast: E4 = 3.94 +- 0.02** (range of A to D: 3.92 to 3.96; "near 3.93" of the task is inside it).
Merger step E4 - E3 = 0.07 (0.05 to 0.09), against 0.278 and 0.130; ratio of steps about 0.5 again.
Limit: rules A to D give 3.98 (A), 4.15 to 4.20 (B), 4.4 (D), none (C). They do not agree: a limit of 4 is
neither supported nor excluded by three ends. Expect to say so.

Hours: stage 1 (solution 3, 9 D, two real + complex rings, 2 cuts): about 0.5 h on one process.
Stage 3 (solution 4, samples at ~5 states and interpolated D, window 0.08..0.6, 200 nodes): 1 to 3 h. Scored later.

## Stage 3 additions (23:10 UTC 31 Dec)

Solution 4 pairs at D 3.9 (net search): rings at x 0.15466 and 0.18416, traces -35.1 and +54.8, as RING_RESONANCES.md section 6.
`follow` on the stored states, merger by the code's own extrapolation: D 3.92719 (the averaged-background estimate there is 3.9275).
Forecast was 3.94 (3.92 to 3.96): the miss is -0.013, inside the range.

Forecast for the two new states (D 3.92 below, D 3.94 above the merger), M 128, rt_s4_low.py predict, 2 threads each:
about 1.5 h each (1 to 4 h). To be scored.
Forecast for the merger from the new states: 3.9272 within 1e-3 of the interpolated value.

## Scoring of the time forecasts (23:15 UTC 31 Dec; commit times from git, local time + 8 h)

| stage | forecast | actual | miss |
|---|---|---|---|
| 1, solution 3 again | 0.5 h | first commit b37dc5eaf at 22:45 UTC, 6 min after the start at 22:39 | forecast about 5x too long |
| 3, solution 4 to the merger | 1 to 3 h | follow commit 5fef050eb at 23:02 UTC, 17 min after stage 1; the net search was 1 min, one `follow` run 3 min | forecast 3 to 10x too long |

The long part of stage 3 is the two new states, forecast above.

## Stage 5 forecast (23:15 UTC 31 Dec), before the `rules` output is read into the report

The `rules` command was run on E = 3.46268, 3.74047, 3.87042, 3.92716 once while it was written (printed above in the log of r3/rules.csv),
so the numbers are known; what is forecast here is the verdict: no rule of two constants predicts E4 from solutions 1 to 3 within the end's own
error (about 4e-4, `ends` spread 4e-5 plus 4e-4 over state sets), and the limit of the sequence is not fixed by four ends (4 is neither
supported nor excluded).

## Scoring of the new-state forecasts (00:10 UTC 1 Jan)

| item | forecast | actual | miss |
|---|---|---|---|
| D 3.92 solve, M 128, 2 threads | 1.5 h (1 to 4 h) | SOLVED, 2398 s = 0.67 h, constraint 5.1e-8 | forecast 2.2x too long, inside the range |
| D 3.94 solve, M 128, 2 threads | 1.5 h (1 to 4 h) | SOLVED, 2975 s = 0.83 h, constraint 4.4e-8 | forecast 1.8x too long, below the range |
| merger from the new states | 3.9272 within 1e-3 | real3 3.92746 (`follow --add=3.92,3.94`), stored states 3.92716 | +3.0e-4, inside the forecast |
| rings at the new states against the interpolated ones | not forecast | D 3.92: x 0.161853 and 0.177460 against 0.161976 and 0.177352; D 3.94: x 0.169920 against 0.169935 | about 1e-4 in x |

The solve times came from solver/rt/shoot with `rt_s4_low.py predict` from a start interpolated in 1/D.
The variation of the merger over state sets (3.92685 to 3.92759 before, 3.92744 to 3.92750 with the new states) is about 4e-4 and not an enclosure.
