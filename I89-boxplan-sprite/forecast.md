# Forecast, written before any run (2026-12-27, from the notes only)

Range e = 1/(D-2) in [1/173, 1/98] = [0.005780, 0.010204], width 4.42e-3. Box 5 of A_all.md is 7.3e-4 wide (K 10, 61 nodes), so the range is 6.05 box-5 widths.

| item | forecast |
|---|---|
| boxes (pieces with polynomial X'(e) and center) | 3 (2 to 4) |
| degree K in e per piece | 8 to 12 |
| nodes in all | about 150 (50 per piece, as box 5's 61 at D 175-200; fewer if the ellipse is wide) |
| hours, naive (4.7 h per node, 6 threads) | about 700 h |
| hours after sharing (tails, section error, center constants once per box) | 200 to 350 h on 20 threads, 8 to 15 days |
| cost set by | a_dag (1e8 at D 100, falls with D) and the strip: M2 160 to 167 at D 100, fewer above |
| float64 constants at D 100 vs blk_full3.json `float` | a_dag, b_N, c, d_N agree to 1e-6; `a` is rounding (1e-7) and cannot agree to 1% |
| small box at D near 150 | closes in float64 with K Z2~ and the ellipse factor if the width is about 1e-4 in e (a few nodes); does not close at 7e-4 |
| verdict | do it only from D 130, unless sharing gives 10x or more |

Scoring is in REPORT.md.

# Scored (2026-12-27, after the runs)

| item | forecast | result | score |
|---|---|---|---|
| boxes | 3 (2 to 4) | 1 box is cheapest: 41 nodes; 2 boxes 60, 4 boxes 88 | wrong: fewer is better |
| nodes in all | about 150 | 41 (one box), K 12 terms, N = ceil(pi (K-1) / (2 arccos(1/1.1))) | 3.7 times too many |
| hours, naive | about 700 h | 94 h for 41 nodes at 2.30 h on 20 threads (the issue's 61 nodes x 4.7 h on 6 threads is 287 h) | wrong: the 150 nodes and 4.7 h on 6 threads were both off |
| hours after sharing | 200 to 350 h | 73 h (tails, x 1.2 enclosure, D2 once); 30 h with float b_N and FFT sections | 3 to 5 times too high |
| what sets the cost | a_dag and the strip | the strip (sigma 0.19): a_dag enters through its logarithm, 30 harmonics from D 100 to 175 | half right |
| constants at D 100 vs blk_full3 float | 1e-6 for a_dag, b_N, c, d_N; a not | -1.6e-10, +6e-14, -3.3e-7, -6e-12; a 13 % apart | right |
| small box at D near 150 | closes at about 1e-4 in e with a few nodes | closes at 2.3e-4 in e, N 13, K 5 to 6, room 33 to 66 on R | right in size, nodes 13 not a few |
| verdict | do it only from D 130 | do it, one box over D 100 to 175 | wrong: D 100 to 130 adds 53 h to 41 h, not a different regime |
