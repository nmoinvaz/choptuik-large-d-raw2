# What has to be shown (written 2027-01-01 19:55 UTC from EXISTENCE_CONE.md 4 and PROOF_STEPS 5 to 7, before reading SECOND_EXISTENCE_L.md or its code)

Goal of the quantity. K2 of the closing test needs, per group i with length tau_i, a number L_i such that for every state z in the ball
B(x_i, rho) (rho 1e-7 here) and every direction h, ||D Phi_i(z) h||_(sup, E_eta_m) <= L_i ||h||_(sup, E_eta*). E_eta_m is the ellipse that
the group's ellipse schedule reaches at its end (eta_m >= eta(tau_i)); the T-part of K2 (PROOF_STEPS 7) uses D f(Phi) D Phi h with f = d_s((1-s)y) + N(y)
on E_eta_m, and c_T converts sup on E_eta_m to the l1 norm on E_eta* by e^(-m eta_m).

Steps the claim needs (what I will test):

 S1 sets. (a) The solution from data on E_eta* exists and is analytic at time t on E_eta(t) with eta' <= upsilon(eta) (B2, Hernanz Lemma 8), so the
    largest set that is legal at time t grows with t: a bound on a set bigger than E_eta(t) at time t is not available. (b) E_eta_m must contain E_eta(tau) and
    every set at which a bound is used later (the last group's Df(Phi) at the end time); the inclusion E_eta_m in xi_m E (dilates about 0) is by convexity and
    0 in E. (c) Profiles p(xi) = sup over xi Ebar are nondecreasing; the transport is p_S(t)f(xi) <= e^-t p_f((1-e^-t) g1 + e^-t xi), g1 = gauge of the
    point 1. It stays in the domain only for xi <= xi0 + (xi0 - g1)(e^t - 1). So the domain of the grid must be checked at every time, not at the end only.
 S2 comparison flow (Lemma 3, B5). Every operation nondecreasing in every argument: coefficient profiles, unknown profile, the bar operators; the
    Volterra solve A_p: p_{A_p f}(xi) <= xi^-(p+1) int_0^xi t^p p_f(t) dt with p > -1. On a grid the integrand t^p p_f(t) is taken at the upper end of the cell
    for p_f (p_f nondecreasing) and the prefactor xi^-(p+1) at the lower end of xi (decreasing in xi); a cell bound that takes both at the same end is
    wrong in one of them. Also the power t^p for p = k-2 = 0 at D 4 (k = 2) is the k=2 case, so no division by s.
 S3 carried grid. The grid on xi and on t is fixed; the transport reads p at a point (1-e^-t)g1 + e^-t xi between nodes: the read must be at the upper node
    (nondecreasing). Time step: rec is nondecreasing in time only through the bound, so a step of size dt uses the bound at the end of the step for the
    growing parts, with the time variation of B(t) inside a window bounded (interpolation lemma of PROOF_STEPS 6.1), not sampled.
 S4 ball. The coefficients of B(t) = int_0^1 DN(xbar + theta y) dtheta are the cone functions of xbar + theta y. They are bounded by the profiles of xbar raised by
    2 rec (T1), including chi^-1 (2 rec delta_chi sup|1/chi| < 1/2) and |a| >= exp(-sbar(sup|c_hat| + 2 rec delta_c_hat)) (B4). So the run must
    (i) use the raised profiles in the flow, not the orbit's, (ii) check T2: r2 < 2 rec strictly, at every t and xi, with the rho used (1e-7), (iii) take the ball in the
    norm that the data are in (sup on E_eta* needs xi = 1 profile of size rho at t = 0 for the whole grid p(xi) <= rho for xi <= 1).
 S5 B-bar. The coefficient profiles of xbar on the group are bounds (not the majorant of cone_majorant), enclosed, including the residual (1e-26) added to the
    right side; B-bar = |DN| term by term with + signs (B7, PROOF_STEPS 5). At k = 2 no division by s.
 S6 gluing. A group is several windows; the profile of the end of window j is the start profile of window j+1 (same xi grid, or coarser at the upper end, never
    finer without a bound); the jump of xbar between windows adds to the right side; the polynomial of window j+1 covers its own sets. The profile of the group's end
    carries over from window to window as the product of the window factors only if each window's own L is sup to sup on one common set.
 S7 the bound L_i = max_xi r2(tau, xi)/rho over the xi that cover E_eta_m, and all 280 groups, the largest value 7.970e3.
 S8 rounding. The run is either directed or has a proved margin; what the library guarantees (numpy float64 basic operations are IEEE correctly rounded; np.exp,
    power, cosh and arithmetic in sums are not directed and exp may be off 1 ulp) must be stated with the margin; any quantity entered by hand into the proof
    (rho, eta_m, 0.22) has to match the code.

Planted errors my program must catch: the smaller ellipse (use E_eta* at the end in place of E_eta_m: the value must drop), one sign (a sign of a term of B-bar
flipped, or the monotone-sign: taking -A_p instead of +|A_p|).
