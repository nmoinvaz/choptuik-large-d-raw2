# Forecasts (written 12:53 UTC, before the runs finish)

| run | forecast time | forecast result |
|---|---|---|
| a2 (ln\|D\|, arg D at xi = 2.1, 2.1-0.05i, w 3..8) | 40 min | PASS: a_re within 0.02 of Re Q_-(2.1) = 0.159 (0.174 at eta 0.01 less 0.0157), a_im within 0.01 of pi R/2 = 3.299, b_re near pi |
| a3 (three complex xi, w 3..8) | 20 min | PASS: fitted w^2 coefficient equals Re P (U_P), Re Q_- (U_Q), at most max(Re P, Re Q_-) + 0.0077 + 0.03 (strip) |
| count (winding on 0..2.1 x 1.5..6) | 60-90 min | winding 2: zeros (0.50382367, 3.97896951) and (0.9026, 5.3466), both index +1 or one -1 and total 2; a third zero is possible |
| a3 (rerun with the revised criterion) | 5 min | all four PASS, mutate=v FAIL (scored: PASS x3, strip PASS; mutate FAIL at 12:58) |

## Scoring (13:24 UTC)
- a2: forecast PASS, 40 min. Actual: PASS after the criterion was rewritten (a free quadratic fit on w in [4.5, 8] is degenerate: a_arg 3.31 against 3.299; with w^2 Re Q_- + pi w fixed the residual is 0.006). Time about 35 min for the scan, 5 min for the complex points.
- a3: forecast PASS. Actual: PASS (after the first criterion, a free fit, failed for U_P and U_Q: the fit had too many free terms).
- count: forecast winding 2. Actual winding 6.0000 on 0 <= xi <= 2.1, 1.5 <= w <= 6. Wrong by a factor 3; the count of zeros was an underestimate of mine, not the note's.
- w = 10 at xi = 2.1: forecast ln|D| 51.86, arg 2.15 from the w in [4.5, 8] model. Actual 51.832 and 2.115.
- count, second forecast (14:43): winding 4 or 5 on ω in [1.5, 6] after the lost-turn fix, zeros at ω 3.979, 4.512, 4.958, 5.347, 5.696 all index +1, run time 40 min. The first count, 6.0000, had lost turns (the [1.5, 3.9] rectangle gave -2, impossible with zeros of index +1 only). The corrected counts: [1.5, 3.9] 0, [3.9, 4.3] 1, [1.5, 6] 5.
