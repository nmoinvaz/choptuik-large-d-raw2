# Forecasts (written 2026-12-29 00:36 UTC, before the runs they score)

1. Survey (rays from 7200 starts, 24 half periods): D = 4 first run (12 half periods, XLO 0.01) left none alive after 4 half periods, so the forecast
   for the other states: none alive after 24 half periods at every D; no fixed point of P or P^2. Time 5 to 10 min per state at two processes.
   Bar: "ray exists" needs a converged fixed point (residual < 1e-9) that survives a DOP853 polish and 24 periods.
2. Waves (item 3, no ray case). Prediction, stated before computing: the rightmost reproduced rate of every l follows lambda = -l + delta with
   |delta| <= 0.5 at D = 4 and 10 for l = 2 ... 24, and |Im lambda| does not grow like l (a ring would give Im ~ l Omega). Bar for "swing":
   |Im lambda| at l = 24 more than 5 omega.  If delta(l) is not bounded by 0.5 the law is something else and I say so.
