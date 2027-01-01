# lcert forecast (written before any run)

Written 2027-01-01 18:59 UTC (date -u). Scheme: carried grid of cone_tail.run, upward rounding by UP, profiles inflated by 1e-6,
start ellipse eta* = 0.215, output ellipse E_eta_m by the schedule of the group, two passes (rec, then coefficients raised by 2 rec).

| quantity | forecast | range |
|---|---|---|
| L, group 274 of 280 (certified profiles, 10 steps per part) | 6.3e3 | 6.0e3 to 7.0e3 |
| enclosure / float carried L (k2rev: 6.243e3) | 1.01 | 1.00 to 1.05 |
| enclosure / cone_ball L (6.569e3) | 0.96 | 0.9 to 1.0 |
| largest L over 280 groups | group 274, 6.3e3 | the same group, 6.0e3 to 7.0e3 |
| L of a quiet group | below 1e3 | 1e2 to 2e3 |
| largest r2 / (2 rec) over all keys, group 274 | 0.55 | 0.5 to 0.9 |
| 4 S^2 K2 eps with S = 5.199e5 | 0.36 to 0.37 | 0.34 to 0.40 |
| time per group, one process (280 groups, 2 parts) | 3 s | 1 s to 20 s |
| all 280 groups, 6 processes | 5 min | 2 to 30 min |
| planted errors | each exits 1 | |

## Addendum 2027-01-01 19:06 UTC, before the sensitivity runs (per 10 result known: all 280 close at rho 1e-7, largest L 9.201e3 at group 261, product 0.577)

Per-10 forecast errors: the worst group is 261, not 274 (forecast 274); L(274) is 7.85e3 (forecast 6.3e3); r2/(2 rec) max 0.521 (forecast 0.55, right);
at the float run's rho 3.162e-6 the certified profiles do not close group 274 (ratio 1.377; forecast: closes).
Forecast for the next runs, each about 15 to 60 s on 6 processes: per 20 and per 40 lower the largest L by 5% and 10% (k2rev float: -4.96% at 20, -12% at 40)
and all close; --ics 2.5 (F1 at 2.5 times the float profile) still closes all 280 with the largest L 30% above the per-10 one; 140 groups at rho 1e-7
close with the largest L 2 to 3 times the 280 one and the product above 1; rho 1e-6 closes all but a few groups near the worst.

## Scored 2027-01-01 19:10 UTC, and the forecast for the last three runs
Scored: per 20 -8.1% (forecast -5), per 40 -11.7% (forecast -10), largest L 8.127e3 at per 40, product 0.510; ics 2.5 closes, L +20.8% (forecast +30), product 0.697;
rho 1e-6 closes all 280 (forecast: a few fail), L 1.092e4, product 0.605.
Next: per 80 (-14% against per 10, largest L near 7.9e3, product 0.50); 140 groups at per 10 and rho 1e-7 (largest L about 2.5e4, does not make the product below 1);
rho 3.162e-6 of the float run at per 40: fails on groups near 274 (ratio above 1 at per 10).

## Scored 2027-01-01 19:35 UTC
The scoring table is section 7 of notes/SECOND_EXISTENCE_L.md (branch wip/i1326-lcert). Also: per 80 gave the largest L 7.970e3 and product 0.4999 (forecast 7.9e3, 0.50: right);
140 groups at rho 1e-7: largest L 7.144e4 (forecast 2.5e4), product 5.031 (forecast above 1: right); rho 3.162e-6 at per 40: 47 groups fail (forecast: groups near 274 fail).
