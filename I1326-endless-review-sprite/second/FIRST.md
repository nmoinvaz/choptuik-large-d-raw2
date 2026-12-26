# First verdict (part A items 1, 2, 3, 8), 2026-12-26 12:15 UTC

**Verdict: Theorem 1 says what it claims only in a weak form.** The existence part (infinitely many zeros of D with real
xi in (0, 2.1) and omega above every bound) follows from Step 5 if A0-A4 hold. The count "at least 0.051 Omega^2" is a
count of zeros weighted by their signed index, not a count of distinct solutions. "Smooth" means analytic at S = 0 only.
Nothing found so far is wrong. I have not yet checked steps 1-4, sections 3-4 and A2 (parts A 4-7, 9-11).

| item | verdict | reason |
|---|---|---|
| 1 equations | holds | sympy (own code): PDE residuals of Phi_s=Phi_ll, Phibar_s=Phibar_ll, c_s=Phi_l Phibar_l c are 0 with (1.1); (1.2) and (4.1) follow, residuals 0 |
| 2 A0, D=0 | holds, with numbers | D=0 is the convergence of the series with both amplitudes (Lemma 6); at real xi D* = -conj(D) to 2e-18 absolute; my own solver has D=0 at (xi, omega) = (0.50382367117, 3.97896950737), the kappa=0 zero of matter/CSS.md (omega 3.9789695074, xi = 2 f(0)^2), shift 3e-11 |
| 2 range of S | gap (wording) | the note proves analyticity at S = 0 only. S = 0 is the light cone and the inside at D = infinity; S > 0 is x ~ sqrt(n). Nothing says the continuation exists for all S > 0 or what it does as S -> infinity. At the first zero it is regular on [0.05, 60] (u 0.96 -> 0.16, C -> 1.70) |
| 2 D(0, omega) | holds | my solver gives the closed form of A1 in modulus and phase (ratio 1.13 at rho 0.06, falling to 1 with rho) |
| 3 symmetries | holds | omega is free, not set by a normalization; xi = \|lambda\|^2 and omega are invariant under the t-scaling and the phase; conjugation sends omega to -omega, excluded by omega > 0; for real xi the analytic solution has f* = xi conj(f) by uniqueness |
| 8 count | gap (statement) | see below |

**Item 8.** (a) A winding number of D on the rectangle gives the sum of the local degrees. Local degrees of an isolated zero of
a map R^2 -> C can be +1 or -1 (D is not holomorphic in (xi, omega)). So I(Omega) >= 2 pi c Omega^2 does not bound the
number of zeros from below by Omega^2, and a single zero of index 1000 is not excluded. (b) What follows is: I(Omega) > 0
for large Omega, so a zero exists with omega in [omega_1, Omega], for every omega_1. That gives infinitely many distinct
(xi, omega), hence infinitely many solutions (distinct by item 3). Curves of zeros are handled correctly: they give
infinitely many zeros in the rectangle, which is also enough. (c) The theorem's "lim inf N(Omega)/Omega^2 >= 0.051" with N
counted by index is true as stated, but "the number with omega <= Omega" in the task text and the verdict line must not be
read as a number of solutions. Proposed wording: "N(Omega) is the sum of the topological indices of the zeros of D in
0 < xi < 2.1, omega <= Omega; it is at least ..., so there is a zero above every omega_1". (d) The rectangle starts at omega_1,
so N(Omega) differs by a constant from the sum over omega <= Omega; the o(Omega^2) absorbs it.
Minor: the damped-path condition (Re psi falls at rate >= kappa \|d psi\|, kappa > 0) fails at the two ends of a half
circle |S| = rho, where the tangent is imaginary. The real axis pieces are damped, so a path that leaves the axis at an
angle fixes it. Not a gap in the claim.
Hormander Thm 3.2.12 is not verified by me (a search did not return the text); compactness in L^1_loc is standard (arXiv:0907.0011, Thm 2.5 states it).

## Addendum, 15:00 UTC (after the full review; the first verdict stands)

- Item 2: off the zero the analytic series continuation blows up at finite S (omega moved by 0.05 from the first zero: step collapse at S = 2.7), so "smooth" for all S > 0 is a real condition, not automatic. At the first zero the continuation is regular to S = 60 (`ladder_endless_review.py cont`).
- Item 8: the zeros found with omega <= 6 (five of them, omega 3.979 to 5.696) all have index +1 and their sum is the winding, 5, so no cancellation is seen in this range. The gap in Theorem 1 stays a gap of statement.
- Nothing wrong found in sections 2 to 5; see proof/LADDER_ENDLESS_REVIEW.md.
