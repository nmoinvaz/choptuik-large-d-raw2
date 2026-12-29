# My derivation of a1 (written before reading proof/FRONT_SLOPE.md)

Source: the docstrings of solver/inner_conv/conv_v.py and mode_finite.py only.  e = 1/n, e1 = e/(1-e), u the variable with v = u/(u+a), delta = u d_u = v(1-v) d_v,
2(1-v)^2 F_v / a = 2 F_u.  Background (Y, Z, E, c)(u, theta), omega d_theta the time derivative.

    (1 + 2 delta + w d_th) Y = c W,      W = Z + e[(1 + 2 delta) Z + u E Z]
    (2 + 2 delta + w d_th) Z = c B,      B = 2 Y_u + E Y
    (1 + 2 e1 (1 + delta)) E = Q/2 + e1 u E (Q/2 - E),   Q = Y^2 + e u Z^2
    2 c_u = c E,   c(0) = 1

Linearization with e^(lam tau): lam is added to the two bracketed operators; unknowns y, z, eps (of E), gam (of c), gam(0) = 0:

    (1 + 2 delta + w d_th + lam) y = c dW + gam W,    dW = z + e[(1 + 2 delta) z + u E z + u eps Z]
    (2 + 2 delta + w d_th + lam) z = c dB + gam B,    dB = 2 y_u + eps Y + E y
    Lop eps = (1 + e1 u E)(Y y + e u Z z),   Lop = 1 + 2 e1 (1 + delta) - e1 u (Q/2 - 2E)
    2 gam_u = gam E + c eps,  gam(0) = 0

Write P_lam x = 0 for this system after eliminating eps = eps[y, z] and gam = gam[eps]; P_lam = lam + A.

## 1. The shift identity

Differentiate the background equations by u.  [d_u, delta] = d_u, so d_u (1 + 2 delta) F = (3 + 2 delta) F_u.  With s = (Y_u, Z_u), eps0 = E_u, gam0 = c_u:

* y equation: (3 + 2 delta + w d_th) y = c dW[s, eps0] + gam0 W + **c e (2 Z_u + E Z)**.  The extra term is the 2 delta of the e-part of W (+2 z) and the explicit u of u E Z (+E Z).
* z equation: (4 + 2 delta + w d_th) z = c dB[s, eps0] + gam0 B, **exact** (B has no e and no explicit u).
* gam equation: 2 gam0_u = gam0 E + c eps0, **exact**.
* E equation: Lop eps0 = (1 + e1 u E)(Y y + e u Z z) + S_E, with
  **S_E = e (1 + e1 u E) Z^2/2 + e1 E (Q/2 - E) - 2 e1 eps0**
  (explicit u in Q gives e Z^2/2; the explicit u in u E (...) gives e1 E (Q/2 - E); d_u of 2 e1 delta gives the extra 2 e1 eps0).  At e = 0 E = Q/2, so
  S_E = e (Z^2/2 - 2 Y Y_u) + O(e^2).

So s solves the lam = 2 problem except for the weight-2 shift (the 3 + 2 delta is the "2" of lam) and for the break terms: the explicit u in W, in Q and in the E equation
(the two places where u appears not as delta: the product u E Z in W and e u Z^2 in Q).  The "two terms" I count: (a) c e (2 Z_u + E Z) in the y row, (b) S_E in the E row.

## 2. Elimination of E and c

eps0 = eps[s] + eta, Lop eta = S_E, so eta = S_E + O(e^2) (Lop = 1 + O(e)).  gam0 = gam[eps0] + kappa c, because gam0(0) = c_u(0) = c(0) E(0)/2 and the homogeneous
solution of the gam equation is c.  Hence

    P_2 s = ( c e (2 Z_u + E Z) + c e u Z eta + (gam[eta] + kappa c) W ,  c Y eta + (gam[eta] + kappa c) B ),     kappa(theta) = E(0, theta)/2

with gam[eta] the solution of 2 gam_u = gam E + c eta, gam(0) = 0.  Defining R_e := the part without kappa:

    R_y = c e (2 Z_u + E Z) + c e u Z eta + gam[eta] W,    R_z = c Y eta + gam[eta] B     (O(e): at e = 0 use eta = e (Z^2/2 - 2 Y Y_u), c, E, Y, Z of D = infinity)

## 3. The gauge c(0) = 1

kappa (c W, c B) is O(1), not O(e).  It is the gauge: c(0) = 1 fixes the time at the centre, and the u-shift moves c(0) to c(eps_u) != 1.  So (Y_u, Z_u) is NOT a lam = 2
eigenvector of the gauge-fixed operator at e = 0.  (Checked numerically on solution 1: (A_0 + 2) s = kappa (cW, cB) to 1e-11 for rows j <= 20; cosine of s with the true
eigenvector 0.78.)  The true mode is x = s + r with r the time re-parametrization that undoes the gauge change: (2 + A) r = -kappa (c W, c B) (+ O(e) terms that cancel
because a re-parametrization is exact at every e).  Then (2 + A_e) x_e = R_e.  Solvability at e = 0 requires psi^T kappa (cW, cB) = 0 (psi the left null vector of 2 + A_0).

## 4. The formula

(lam + A_e) x = 0, lam = 2 + e a1: first order in e, with psi^T (2 + A_0) = 0:

    a1 = - psi^T R' / psi^T x0,   R' = R_e / e at e = 0,   x0 = s + r.

**What I could not prove**: that psi^T r = 0, so that psi^T x0 = psi^T s.  psi^T annihilates kappa' (cW, cB) for every kappa'(theta) (the re-parametrizations of all
shapes g with (2 + w d_th) g = kappa' are in the range), but that does not make psi^T of the generator itself zero.  Numerically (indep_a1.py, t7) the two
agree to 1e-8, so psi^T r = 0 holds for solution 1; it needs an argument (or the note must define the denominator as psi^T x0).

Elsewhere: psi decays fast in the rows j (norm 0.79 at j = 0, 6.8e-7 at j = 20, 1.4e-14 at j = 40, solution 1) so the closure Y_(J+1) = 0 does not matter.

## 5. What the formula needs

Only the e = 0 solution (Y, Z, E = Y^2/2, c) and psi, the left null vector of 2 + A_0 (the adjoint problem at D = infinity, one dimension of nullity for solution 1).
No first-order correction of the background enters: the break terms are explicit.  (My adjoint check in indep_a1.py does use the background correction X1 = dX/de,
and gets the same number: the shift identity is what removes it.)
