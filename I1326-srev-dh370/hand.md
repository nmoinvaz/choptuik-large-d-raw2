# hand.md: what S must bound (written 2027-01-01 21:10 UTC, before reading cone_linear.py or cone_matrix.py)

Read before writing this: SECOND_EXISTENCE_PROOF_STEPS.md sections 6 and 8, proof/EXISTENCE_CONE.md section 4 and the table B11-B15,
the text of SECOND_EXISTENCE_D4_matrix.md (its sentence "S is the table of cone_linear.py's definition: the sum over b of the
column sums of K(c,b) = P(c,0) A J P(G,b) - [1 <= b <= c] P(c,b), weighted, maximum over c" was in front of me when I derived
this; I did not look at any code), and the data of I1326-exmat-dh610/sw (S by c). Not read: any .py file.

## 1. What S is

Closing test (Newton-Kantorovich, Hernanz Prop. 17): 4 S^2 K2 eps <= 1, with S >= ||DF(zbar)^-1|| on the space
Z = X^G x R, X = l1_eta* (Chebyshev coefficients, weights e^(m eta*)), maximum norm over the G nodes and the T entry.
eta* = 0.215.

Unknowns (dx_0, ..., dx_(G-1), dT); equations with U_i the linearized flow of group i on the true orbit, U(c,b) = U_(c-1) ... U_b:

    U_i dx_i - dx_(i+1) = r_(i+1)        0 <= i <= G-2
    J U_(G-1) dx_(G-1) + v dT - dx_0 = r_0
    psi dx_0 = r_psi

Eliminate: dx_c = U(c,0) dx_0 - sum_(b=1..c) U(c,b) r_b, and the closing row gives the bordered system

    [ J U(G,0) - I   v ] [dx_0]   [ r_0 + J sum_(b=1..G-1) U(G,b) r_b ]
    [ psi            0 ] [dT  ] = [ r_psi                              ]

so with M^-1 = [[A_xx, a_T], [a_psi, a_TT]] (A the approximate inverse, A_xx its x block):

    dx_c = sum_(b=0..G-1) K(c,b) r_b + (psi column) r_psi,
    K(c,0) = U(c,0) A_xx,
    K(c,b) = U(c,0) A_xx J U(G,b) - [1 <= b <= c] U(c,b)      (b >= 1),
    dT     = a_T-row: A_T,x (r_0 + J sum_b U(G,b) r_b) + a_TT r_psi.

## 2. Norm and ellipses

- The norm of each r_b and dx_c is the l1 weighted norm on E_eta* (all nodes at the same eta*). The operator norm of a matrix K on
  l1 with weights w_m = e^(m eta*) is max_j (1/w_j) sum_i w_i |K_ij| (weighted column sums).
- max-norm over nodes means: S_c = sum_b ||K(c,b)|| (each r_b may be chosen to be worst for its own b; the sum is attained up to
  cancellation between b), plus the psi column; S = max(max_c S_c, T row).
- Where the matrices act: U_i maps l1_eta* to l1_eta* at the node ellipse. Inside a group the ellipse grows with the transport
  (eta(t) of the comparison flow), so the *stored* degree-<= n_c block is exact only up to (a) the part of the image above n_c,
  bounded by the comparison flow on shells with eta_a > eta*, where the decay constant is C*_a <= 2/(1 - e^(-(eta_a - eta*)));
  (b) entry rounding and Taylor tails, Delta(n,b) of section 6 of the proof steps.
- S must therefore bound: max_c sum_b || K_true(c,b) ||, with K_true built from the TRUE U, not the stored P. The difference is
  bounded by Delta (entrywise, with |.| taken of every factor) and by the outside part; neither is in a sum of the stored P.
  The sum over the stored P with its own sum rounding is one of three parts of a bound, not the bound.
- eps enters only through the residual of the orbit; K2 through L on E_eta_m. Neither is in S.

## 3. Things I expect to differ or be missing in the code

1. The T row and the psi column: S should include max with them (I expect the code to omit one of them, 0.3).
2. Delta(c,b) and the outside part are not in S (the matrix note says so).
3. Rounding of the sweep: only one of the three parts; it is first order in u.
4. The weights of the norm (I assume e^(m eta*) on column m; Chebyshev T_m with the factor 2 for m >= 1 may be in the code).

## 4. What a second program can confirm

Only a number that does not need the whole 280-group stack can be recomputed independently at reasonable cost. What can be done
depends on the size of the group maps; a choice is made after reading the code, and its premises are written in forecast.md.

## 5. Comparison with the code (written 2027-01-01 after reading `cone_matrix.py` `sweep_b`, `margin`, `cmd_ssum`, `cmd_close` and `cone_linear.py`'s S block)

The derivation of K(c, b) agrees: the code forms K(c, b) = P(c,0) A J P(G,b) - [1 <= b <= c] P(c,b) on the degrees <= k1, with A the bordered inverse. The differences:

1. **Norm.** The code's S_c is sum_b sum_j km_j (sum_i |K(c,b)_ij|) with km = [1, 1 + e^(-2 eta* m)] for a coefficient m (two
   components): a sum over the input columns, weighted, of the l1 column sums. It is the norm from sup on E_eta_a (right sides) to
   l1_eta* (outputs), not my l1 -> l1 (maximum over columns). The two differ by a factor up to the number of columns. My hand
   norm was the wrong one for the proof's statement; the code's matches Hernanz (45) to (47) (right sides bounded only on E_eta*).
   The proof steps section 8 says "F: X^G x R -> X^G x R", which does not say this.
2. **Only the x block.** `A[:-1, :-1]` is used. The T column of A (`A[:, -1]`), the psi row and the T component of the
   unknown are in no S_c. `cmd_close` takes S = max_c S_c, so the T row of the inverse is not in the max of the closing test.
   (Z1 uses `AA[:, -1]` in its tail only.)
3. **Lambda^hi and 1/(1 - eps^hi).** `cmd_close` uses S_float and S_float + margin directly. The proof's bound is
   ||S|| <= max_c (Lambda^lo_c + Lambda^hi_c)/(1 - eps^hi) (EXISTENCE_CONE.md section 4, Hernanz (45)-(47)). `lam` is Lambda^lo
   only. The note's "What is not covered" list names neither Lambda^hi, eps^hi nor the T row.
4. **Delta.** S is formed from the stored maps P, not from the exact V (named in the note's list).
5. **Margin.** First order in u, gamma(n) with n = 551 and 2500 u terms; no second-order terms, no directed rounding; the
   propagators' own error is not in it.
