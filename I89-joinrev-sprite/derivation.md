# Derivation of the closing test, before reading the author's join/defect code (reviewer)

Read first: A_all.md Lemma 2; A_far_weighted(.lemmas).md Lemmas E, G; A_far_weighted_block.md 1-4;
far_weighted_block.py and far_weighted_whole.py (they compute a, a_dag, b, c, d). Not yet opened:
far_weighted_block_join.py, far_weighted_defect.py, A_far_d100.md section 1.

## Space and norms (as the programs compute them)
Space X = H x R-or-C: Y = sum Y[p,mu] u^p e^{i mu theta} (odd mu, BOTH signs, complex coefficients), omega.
||Y||_w^2 = sum |Y[p,mu]|^2 w(p,mu)^2, w = (1+(p+|mu|)/J0)^2, coefficients scaled by r^p.
Block B = {p<=J, |mu|<=M} + omega. Rest F = everything else (computed columns outside B, far harmonics > M2,
powers > J+1, rows outside the box).

Two norms:
* Q-norm (quadratic term, Lemma G): N_Q(Y,om) = ||Y||_w + |om|.
* lambda-norm (linear part, Lemma E): |x|_L = max( |x_B|_2 , lam ||x_F||_w ),  |x_B|_2^2 = ||Y_B||_w^2 + |om|^2
  (complex l2 over both signs, omega weight 1: this is what Whole.block/dense_sym/op_upper compute; the complex
  operator norm bounds the norm on the real-symmetric subspace, factor 1).

## Operators
F = (Y - Phi(Y,om), Y[0,1]+Y[0,-1]).  F' = 1 - dPhi (pin row linear, F''(h,k) = (-Phi''(h,k), 0)).
X' = X_B (inverse of the block matrix Mx incl. omega and pin row) on B, identity on F.
T = 1 - X'F' = [[a, b],[c, d]]:
 a = |1 - X_B Mx|_{B->B},  b = |X_B P_B dPhi|_{F->B},  c = |(1-P) dPhi|_{B->F} (omega column included),
 d = |(1-P) dPhi|_{F->F}; all in (B: |.|_2, F: ||.||_w).  a_dag = |X_B|_{B->B}.
|T x|_L <= max(a|x_B| + b|x_F|, lam c|x_B| + lam d|x_F|) <= |x|_L max(a + b/lam, lam c + d)
=> Z(lam) = max(a + b/lam, lam c + d).  (Exact sup for a nonnegative T: attained at |x_B|=1, |x_F|=1/lam.)

## R
R >= |X'F(x0)|_L = max( |X_B (P_B F)|_2 , lam ||(1-P)F||_w ),
P_B F = the block rows of F incl. the pin row (and omega slot), (1-P)F = all rows outside B, including powers > J and
harmonics > M, the whole infinite tail, in ||.||_w.  Both parts are needed; |X'PF| alone is not R.

## C (Lipschitz constant of X'F')
|X'F''(x)(h,k)|_L: q = Phi''(h,k) in H.  X'(-q,0): block part X_B (P_B q), |.|_2 <= a_dag ||P_B q||_w (q has no omega slot);
rest part lam ||(1-P) q||_w <= lam ||q||_w.  So |X'F''(h,k)|_L <= max(a_dag, lam) ||q||_w, and max(a_dag, lam) = a_dag when a_dag >= lam.
Lemma G: ||q||_w <= Z2 N_Q(h) N_Q(k) with Z2 = K Z2~ (the majorant's second-order Cauchy constant on the Q-ball
that contains the ball).  N_Q(h) <= G |h|_L with
 G = sup{ ||Y_B|| + ||Y_F|| + |om| : ||Y_B||^2 + om^2 <= 1, ||Y_F|| <= 1/lam } = sqrt(2) + 1/lam   (all lam),
so C = a_dag Z2 G^2.  (Two factors h,k: G^2.)  Z2 must be a bound on the second derivative at EVERY x with
|x-x0|_L <= r, i.e. on the Q-ball of radius G r: Cauchy majorant g with S > G r K ..., not the quadratic coefficient at x0.

## Test
Exists r>0: R + (Z-1) r + C r^2/2 <= 0 and Z + C r < 1, Z=Z(lam)<1.  Smallest root
r = (1-Z)/C * (1 - sqrt(1 - 2RC/(1-Z)^2)); needs 2 R C < (1-Z)^2, i.e.
  2 R a_dag Z2 G^2 < (1-Z)^2,   R = max(|X'PF|, lam ||(1-P)F||_w).
lam is chosen BEFORE R is known (R depends on lam via the outside part, G and Z too): minimize over lam the
whole inequality, not Z alone.  Z2 depends on r (radius G r): iterate / scan.

## Predictions to compare with the author
1. G(lam) = sqrt2 + 1/lam, not (1 + 1/lam).  If the author's G uses 1 + 1/lam, the omega share (1.22 / sqrt2) is missing.
2. C has a_dag, one G per factor (G^2).
3. R is a max of the block part and lam*(outside part).
4. Z2 must be the Cauchy value on the ball, with the ball radius in Q-norm G r.
