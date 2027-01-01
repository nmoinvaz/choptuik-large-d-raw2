# forecast exb (2027-01-01 ~15:55 UTC, task 4)
- Certified b = 2.12e5 (B-bar(1,1), sup norm on E). Float lower bound from random v was 577.
- My guess for the true operator norm on E (degree <= 100, polynomials, sup over stored times): between 2e3 and 3e4, i.e. the
  bound is 10-100x loose, mostly from the absolute-value majorant (sign structure), not from the profiles (certified/float profile
  ratio expected 1.0-1.5 per function).
- Verdict guess before measuring: true b ~ 1e4. Then 280 groups pass only if b <= 7.4e4 (already true), 140 groups need b <= 4.8e3.

## Score (2027-01-01 17:10 UTC)
- True b guessed ~1e4 (2e3 to 3e4). Measured: 5.8e2 (largest program value over 140 window centers, 579.9): 17 times below
  my guess, and below the whole range. The certified 2.12e5 is 366 times it.
- Right: the looseness is the absolute-value chain, not the profiles (profiles: -27.5% on b). Wrong: how large the true b is.
- Not foreseen: the loss sits in one cancellation (dF), which an identity removes: certified b 1.5356e4 (-92.8%).
