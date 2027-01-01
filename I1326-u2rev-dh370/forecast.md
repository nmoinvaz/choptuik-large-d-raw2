# Forecast

2027-01-01 start 17:37 UTC (cap 01:37 UTC).

Run r1: `u2_review.py balls --parts all --procs 3` (560 parts, 15 links each).
- Predicted time: 5 min (six parts took 5 s with 3 processes, about 1.7 s per part, 560 parts / 3).
- Predicted result: every recorded link is above its exact value by 1e-9 (range 0.9995e-9 to 1.0005e-9); largest b 1.5356e4 at part 506.


Score of r1: finished in under 2 minutes (predicted 5). Gaps 9.9999e-10 to 1.0000e-09 (inside the predicted range). Largest b 1.5356e4 at part 506, as predicted.

r2 (sens at factors 40 and 50, about 8 min each, 2 procs, about 1 GB): forecast from the linear fit of the two r1 points (3.04e-11 at 1, 2.19e-8 at 1000): 40 passes (about 9e-10 against the limit 0.99e-9 - 2u), 50 fails (about 1.1e-9).
