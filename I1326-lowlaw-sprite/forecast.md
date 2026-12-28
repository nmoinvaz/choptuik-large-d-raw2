# Forecast, written 2026-12-28 10:41 UTC before any `linger` run (task lowlaw, #1326)

Part A, `rt_near3.py linger` (c - a ln(D - D_c) through windows of 3 to 5 neighbouring graded points):

- Solution 1: D_c - 3 of the windows below D - 3 = 1e-4 lies between 3e-6 and 5.6e-6 (my quick look: 5.66e-6), a between 0.3 and 0.7.
  Windows in the last decade put D_c above the lowest solved point in some cases (D_c - 3 > 5.585e-6). Misses of the next
  points are 1e-4 to 1e-2 against errors of 1e-13 or less: far above the errors. Verdict: excluded.
- Solution 2: a comes out negative (or tiny) in most windows, since its Delta falls toward D = 3 (slope 0.11 at 5e-5). A
  "runaway" needs a > 0, so no window gives one. Verdict: excluded, or no a > 0 at all.
- Solution 3: only 5 graded points (D 3.0017 to 3.004), errors 1e-8 to 6e-8. Windows of 3 exist but predict at most 2
  points. Delta falls toward D = 3, so a < 0. Verdict: undecided at best (too few graded points), a > 0 not found.
- Planted: the law with D_c and a comes back to 5 sigma in 90% or more of the windows; a polynomial in s is refused.
- Time: under 5 minutes in mpmath at 50 digits.
