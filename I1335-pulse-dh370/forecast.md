# Forecasts for the pulse piece (#1335), written before the runs

## F13. 2026-12-29 19:28 UTC: the flux through x = 1 against the spells of the trap, before the 18 energy runs
Quantities: `ring_waves_pulse.py` on the series of `ring_waves_cause.py energy --ps=0,2,one,xn --S=96` at D 3.4, 3.45, 3.5, 3.55, 3.6, 3.8, l 2, 4, 8.
Spell: the moments where the frozen V = a^2 (c^2 / x^2 - 1) has a local minimum in 0.01 < x < 1 (a well) and its complement (no well); the earlier exploratory run gives the well from 0.696 to 0.376 (cyclic) of the half echo at D 3.5.
Travel time: the outgoing ray dx/dtau = x + c from x = 0.1 to 1, launched at the edge of the spell; the earlier exploratory run gives 0.45 to 0.55 of a half echo at all six D.
Forecasts:
1. The measured delay of the loss (-(flux + transport)) behind the indicator of the no-well spell, from the lag of the cyclic cross correlation, is within 0.10 of a half echo of the computed travel time, for the weight c x^0, at 14 of 18 (D, l) (65%). Refuted if fewer than 10 of 18.
2. The loss share inside the window [spell edge + delay, other edge + delay] of the no-well spell is larger than its share of the time at 14 of 18 (60%).
3. The weights c x^0, 1 and x^-n agree in the sign of d ln E / d tau at more than 70% of the moments (55%).
Time: 18 energy runs at S = 96 take 10 to 25 min each at 5 in parallel, all done 21:00 UTC (+-40 min).
Added 19:35 UTC, before any analysis (the energy runs had started, none finished):
- The computed travel time is the mean over launch moments inside the spell; the one from the spell's first moment is a second column. The measured delay is the lag of the peak of the cyclic cross correlation of the spell's 0/1 indicator with the loss (parabolic peak), in fractions of the half echo T.
- Two windows for the share: the spell extended by the delay [a, b + d] (the words of the task) and the spell shifted by it [a + d, b + d].
- The pointwise identity bar is 0.01 of max |rate| (set now); the bar for the table check is 1e-3.
- Which spell is "closed" is not decided: both spells are computed (well = V has a minimum; no well = the complement) and both are reported.
Added 19:51 UTC: r2 series lack the inner-edge term of weights 1 and x^-n (l 2 weight x^-n missed 2 Re lambda by 1.4e-3 and 2.1e-3, bar 1e-3); added key inner, r3 reruns all 18 in r3/.
Added 20:04 UTC: r3 run: 17 of 18 pass; D 3.45 l 2 weight 0 pointwise miss 1.3e-2 (bar 1e-2) because weight x^0 has an inner-edge term -F(x_min) too; added for all weights, r4 reruns all 18 (r2, r3 void).

## F13 pulse score (2026-12-29 20:18 UTC, from r4 and ring_waves_pulse.csv)
1. Lag within 0.10 T of the travel time at 14 of 18: 2 (p 0), 8 (weight 1), 2 (weight x^-n). Refuted (bar: fewer than 10).
2. Loss share of the window above its time share at 14 of 18: shifted spell 12, 18, 18; extended spell 1, 10, 18 (p 0, 1, x^-n). Mixed: met for weights 1 and x^-n in the shifted spell only.
3. Weights agree in sign at more than 70 % of the moments: 5 of 18 runs (0.48 to 1.00). Refuted.
Time: runs ended 20:12 UTC after 4 rounds (r1 to r4); first forecast was 23:14 cap.
