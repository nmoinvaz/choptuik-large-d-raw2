# Forecast (written 2026-12-26 before computing; start 18:01 UTC)

Two lines most likely wrong:

1. Lemmas file section 2, D2: "the weighted Schur test gives ||.||_w <= sqrt(C R) with C, R the column and row sums of
   Phi^abs(p'; p, s)(1 + (|p-p'| + |s|)/(J0+nu1))^s". The Schur test with weights is for l^2 with a kernel dominated by a
   function of the *index difference*; here the weight is applied on both the p and nu index and a convolution
   in nu only. A weight ratio w(n)/w(n') <= (1+a)^s needs a = |m|_1/(J0 + |n'|_1) with |n'|_1 >= nu1 -- plausible, but
   the same sum for p' ranging only over <= J+1 is "computed section", and the tail p' > J+1 (Lemma C) is then a
   separate region whose coupling to D2 is only sqrt(sum tau^2), not shown for the infinite operator.
   Reason: the claim "proved" is for a finite computed table of Phi^abs, but the number 0.216 is a section.
2. Section 3/P7: "|v_omega| <= S/K" and K Z2~ at S->0. The norm ||Y||_w + |omega| gives ||v||_* = K||Y||_w + K|omega|,
   so if ||v||_* <= S then |omega| <= S/K: right. But the K used (sup over n <= 3 J0 + 40 = 88.6) is a computed sup, not
   the proved 209 (2^s ||w^-1||_2), so every K-bearing number is numerical evidence while the header says "proved".
   Second candidate: Lemma E's d = 0.552 is an operator norm of a *finite section* only.

Time forecast: reading + own K / Schur / two CSV rows: ~2 h; no run over 10 min expected (numpy only).
Result forecast: P1 true (K sup over all n a bit above 89.9, no violation); P2 true; Schur bound >= singular value of
same section; section-2 'proved' wording is a gap, not a wrong step.
