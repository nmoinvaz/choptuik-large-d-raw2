# Forecast (step 1), written 2026-12-27 before reading nk_box_tau.py

Read: proof/A_all.md section 7, nk_box.py, nk_point.py's State/Point constructor (N = Jc + dN is the window of every Fld: powers 0..N, the rest is a remainder e).

## Where N0 enters (from nk_box.py and section 7 only)
1. Definition: H~_j = H_min(j, N0). Equal to H for j <= N0 at every e; at real e in [0, 1/10000] both lie in [0, 1], so |H - H~| <= 1 and only for j > N0.
2. tau (nk_box.py lines 133-142): the terms above N0 are at most x^-(N0+1) times their x-weighted norm. In nk_box.py the code writes q**-(N+1), q**-(N-J) with N the window: N0 = N there.
3. The bound |H~| <= (1+|e|)/(1 - (2 N0 + 1) max(0, -Re e)) (ellipse(): `last = 1 + min(low,0)*(2*ex.N+1)`, gH). Its pole -1/(2 N0 + 1) moves toward 0 with N0. ellipse() refuses `last <= 0.05`.
4. change(): |H'/H - 1| = m|e'-e|/((1-e)|1 + e'(m-1)|), m = 2j+2. The max over the rows j of the window only (eta.max() over len(row)). The remainder d of E beyond the window holds powers N+1.. where H~ still equals H up to N0, so eta must be taken at m = 2 N0 + 2, not at the window's end.
5. Analyticity of f in e (H~ has no pole for Re e > -1/(2 N0 + 1)); the ellipse must lie in that half plane; also |e'| < 1.
6. The window N itself stays 210: the stored fields hold powers 0..210 and a remainder; no N0 > N power is stored.
7. Nodes: the sample's own bounds at its node (own, R, high, wide, z, zw) are for the true H at real e; they do not depend on N0. tau is added "at the nodes and on the box".

## What must hold for another N0
(a) N0 >= N is allowed only if every bound that used the window as N0 now uses N0: items 2, 3, 4.
(b) The weights x used in tau must contract E at weight x (Norms(mt, x).q < 1) and the weighted norms must include the remainder (powers above the window) at weight x.
(c) The ellipses (B) must be recomputed with N0 (gH and eta). The pole is a hard limit: ellipses reaching -1/(2 N0 + 1) give B = inf.
(d) tau must drop with N0 at the rate x^-(N0 - 210), x the largest weight that still contracts (about 1.3).
(e) join must use samples and B of one N0 (tag must show it).

## Most likely error
Item 4: the factor (1 + eta.max()) of the remainder in change() with eta from the window rows only, i.e. m = 2*210+2 instead of 2*300+2, when the frozen H~ now equals the true H on powers 211..300 and the remainder of those powers is bounded with a ratio that is too small. Second: `last` in ellipse() with ex.N = 210 in place of N0 = 300 (pole at -1/421 instead of -1/601): too optimistic gH, so B too small. Both only matter on the ellipse, not at the nodes.

## Forecast of the runs (written 2026-12-27 00:11 UTC)
- Author's program (copy with the tag assertion removed, stand-in X.npy holding only nX0 = 9.99e10 so that Xround matches) on sample 26 at --freeze=300: 950 s +- 150, 2.6 GB. Expect "the same" at 210 (tau 1.150593e-02, 8.766078e-15) and 1.12e-02, 1.63e-26 at 300.
- My norms stage, sample 13: 1000 s +- 300 (nine weights instead of three, so maybe 1500 s). Expect my enlarged unit norms to equal the stored n (to 1e-12) and some weights above 1.30 to contract.
- My tau: tV(300) = X' rounding floor (0.0112) + under 1e-9; tF(300) between 1e-27 and 1e-21 (the ratio to 210 is 1.3^-90 = 5.6e-11 if 1.30 is the best weight).
