# Hand derivation of the second derivative of F (written before reading sections 6 and 7 again)

Honest caveat: in the previous task (u2rev) I had read 7.1/7.2 of the note, so I knew that K2 has a change-of-T part
c_T = c_D + b c_conv and that the closing table has columns 2L/rho and 2 c_T L. What follows is derived from section 2
and 4 of proof/EXISTENCE_CONE.md (the map) and section 8 of the note, with no look at the formula of 7.

Map. z = (x_0..x_{G-1}, T), f(x) = d_s((1-s)x) + N(x), Phi_tau the flow, tau = tau_{G-1} + T - Tbar for the last group.
 F_{i+1} = Phi_i(x_i) - x_{i+1}, F_0 = J Phi_tau(x_{G-1}) - x_0, F_psi = psi(x_0) - psi(xbar_0).
 d_tau Phi = f(Phi); d_tau D Phi = Df(Phi) D Phi (variational equation).

First derivative, direction (y, th):
 row i+1: D Phi_i(x_i) y_i - y_{i+1}
 row 0 : J [ D Phi_tau(x_{G-1}) y_{G-1} + f(Phi_tau(x_{G-1})) th ] - y_0
 row psi: psi(y_0).

Second derivative, directions (y, th), (y', th'):
 row i+1 (i < G-1): D^2 Phi_i(x_i)[y_i, y'_i]                                          (a)
 row 0 : J [ D^2 Phi_tau(x)[y_{G-1}, y'_{G-1}]                                         (b)
           + Df(Phi) D Phi y_{G-1} th' + Df(Phi) D Phi y'_{G-1} th                      (c, two mixed terms)
           + Df(Phi) f(Phi) th th' ]                                                   (d)
 row psi: 0 (psi and J linear, the -x_{i+1} terms linear).
Df(Phi) w = d_s((1-s) w) + DN(Phi) w, so (c) and (d) contain d_s (unbounded on X; Cauchy on a bigger ellipse) and DN
(the bound b). (d) is d_t f(Phi_t) = d_t^2 of the orbit when Phi is on the orbit: xbar_tt.

Norm: calX = X^G x R with the max norm, so the bilinear norm of D^2F is the max over rows, not the sum:
 K2 = max( max_{i<G-1} K_i , K_{G-1} + 2 C_c + C_d ), K_i the Lipschitz constant of D Phi_i (Schwarz: 2L/rho),
 C_c = sup || Df(Phi) D Phi ||_{X -> X}, C_d = sup || Df(Phi) f(Phi) ||_X, on the whole ball, time tau + (T - Tbar) included.
A sum over all rows (K_i for every i plus the T terms) is an upper bound, looser by at most the factor of the max.
Lipschitz form (instead of D^2): DF(z) - DF(zbar) in row 0 has four pieces: [D Phi_tau(x) - D Phi_tau(xbar)] y: 2L/rho |dx| |y|;
 [D Phi_tau(xbar) - D Phi_taubar(xbar)] y = int Df D Phi y ds dT: C_c |dT| |y|; [f(Phi_tau(x)) - f(Phi_taubar(xbar))] th:
 C_c |dx| |th| + C_d |dT| |th|. Sum: (2L/rho + 2 C_c + C_d) ||z - zbar|| ||(y, th)||.

Norm conversions that enter C_c and C_d:
 1. Output of Phi at the end of a group is bounded in sup on E_eta(t) (eta(t) grows along the group to eta_m > eta*), and the
    next node wants l1_{eta*}: Sum|f_m| cosh(m eta*) <= c_conv sup_{E_eta_m}|f|, c_conv = 1 + 2 sum_m e^{-m eta_m} cosh(m eta*)
    (from |f_m| <= 2 e^{-m eta_m} sup, Trefethen Thm 8.1) = 1 + 1/(e^{eta_m - eta*} - 1) + 1/(e^{eta_m + eta*} - 1).
    With eta_m - eta* about 1e-3 this is about 1e3, the largest conversion.
 2. d_s of an analytic function on E_eta_m, evaluated on E_eta*: Cauchy with the distance d_1 between the ellipses
    (h sinh eta* (eta_m - eta*) for the foci distance), so ||d_s((1-s)w)|| <= (1 + (1+sbar)/d_1) sup_{E_eta_m} |w| on E_eta*.
 3. The DN(Phi) w term: sup over E_eta_m of |DN v| for |v| <= 1 there, that is b, times L.
So C_c ~ (c_D + b c_conv) L, with c_D the derivative part.

The tube. The Lipschitz statement is needed on the ball |z - zbar| <= r, r about 2 S eps. The cone functions of the trajectory
from z differ from those of xbar by at most (gain of the chain) x (profile of y(t)). At |y| <= r ~ 1e-18 this is a
relative change of 1e-13 or less against the 1e-6 inflation of the profiles, provided the profiles are not tiny: this is the
"how far from mattering" test to run (smallest profile against gain x 2 L r).
