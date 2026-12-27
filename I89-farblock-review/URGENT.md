# URGENT (farblockrev, 2026-12-26 23:21 UTC): findings that change what far_weighted_block.py may claim

Item 1 (Lemma R) holds: proved on paper (each factor's weighted column and row sums are attained at the bound; products and the Neumann series keep both norms) and tested by brute force
(solver/inner_conv/far_weighted_block_review.py lemmaR, check). No violation; the factor-wise sums reach the bound to 2e-16, so the bound is sharp factor by factor, loose (4 to 100x) for the kernel.
Item 5 (complex against real) holds: the norm of the complexified operator EQUALS the real norm (1 - 1e-15, measured on the J 12 block), not only bounds it.

Item 2 fails in two places (neither changes a printed digit at D 100 full size; both must be fixed before *certified* is claimed):
1. The omega column's rows OUTSIDE the box (harmonics > Lm, powers > N1) are bounded by no term. tail_rows uses Lemma C's Op for harmonic inputs h; the omega column is another input.
   Bound that would cover them: opz_col(sigma) e^(-sigma (Lm+1)) for harmonics and x^-(N1+1) opz_col(x) for powers. c70, J0 45: opz_col(x 1.19) = 216, so 3.7e-3 (N1 62), 3.0e-4 (N1 76),
   5e-9 (N1 140) against c = 0.135; harmonics ~1e-9 (Lm 161). It adds to c in quadrature with c_harm and c_pow.
2. errors(): iter = rem sqrt(ncols) wmax 1.5. The factor must be Amax (n_G r/2 + n_c n_W/2) = 2.98 (unweighted l1 norms of the arrays; c70 and c90 alike), not 1.5. iter is 9e-14 to 3e-13 against round 3e-10,
   so no digit moves. The control (observed 6e-6 against 29) is 5e6 loose and cannot see a factor 2.

Also relevant to the claim (item 6): the factor 1.22 on a_dag is not derived anywhere. a_dag in the (|Y|_H + |omega|) norm over its l2 sum is at most sqrt 2 (proved) and is 1.40 on the J 12 block
(sum_norm in the review script), 1.28 in the block_report norm. With sqrt 2 in place of 1.22 the forecast margins 7.9 to 12.5 become 6.8 to 10.8 (to be recomputed with Z: see the review note).
