p = 'solver/newmath/ring_resonance.py'
s = open(p, encoding='utf-8').read()
new = '''def cmd_derive():
    """sympy: the second-order term of the averaging for a general Hamiltonian h + sum_k (a_k cos k theta + b_k sin k theta) with one degree of freedom, from the
    Lie series itself, against the planted pair's exact rotation number; and the fold of the driven oscillator behind the leading formula of the resonance"""
    import sympy as sp
    q, p, th, eps = sp.symbols("q p theta epsilon", real=True)
    br = lambda f, g: sp.diff(f, q) * sp.diff(g, p) - sp.diff(f, p) * sp.diff(g, q)
    sign = -1 if MUT == "bracket" else 1
    h = sp.Function("h")(q, p)
    ks = (1, 2, 3)
    a = {k: sp.Function(f"a{k}")(q, p) for k in ks}; b = {k: sp.Function(f"b{k}")(q, p) for k in ks}
    pulse = sum(a[k] * sp.cos(k * th) + b[k] * sp.sin(k * th) for k in ks)
    mean = lambda e: sp.integrate(sp.expand(e), (th, 0, 2 * sp.pi)) / (2 * sp.pi)
    # order 1: K1 = H - dG1/dtheta must not depend on theta
    G1 = sum((a[k] * sp.sin(k * th) - b[k] * sp.cos(k * th)) / k for k in ks)
    K1 = sp.simplify(h + pulse - sp.diff(G1, th))
    check("order 1 of the averaged Hamiltonian is the mean h", sp.simplify(K1 - h) == 0, "h + pulse - dG1/dtheta = h")
    # order 2: exp(L) H - sum L^n (dG/dtheta) / (n + 1)!, L F = {F, G}; the G2 term averages to nothing
    K2 = mean(sign * br(h + pulse, G1) - sign * br(sp.diff(G1, th), G1) / 2)
    want = -sum(br(a[k], b[k]) / (2 * k) for k in ks)
    check("order 2 is -sum {a_k, b_k} / (2 k)", sp.simplify(sp.expand((K2 - want).doit())) == 0, "harmonics 1 to 3, general a_k, b_k, h")
    # the planted pair: om (q^2 + p^2) / 2 + eps ((q^2 - p^2) cos theta - 2 q p sin theta) / 2, exact rotation number 1/2 + sign(om - 1/2) sqrt(...)
    om, e = sp.symbols("omega e", positive=True)
    A, B = eps * (q ** 2 - p ** 2) / 2, -eps * q * p
    K = om * (q ** 2 + p ** 2) / 2 - sign * br(A, B) / 2
    freq = sp.simplify(sp.diff(K, q, 2))
    exact = sp.Rational(1, 2) - sp.sqrt((sp.Rational(1, 2) - om) ** 2 - e)                 # om < 1/2, e = eps^2
    first = sp.limit(sp.diff(exact, e).subs(e, 0).rewrite(sp.sqrt), om, 0) if False else sp.limit(1 / (1 - 2 * om), om, 0)
    slope = sp.simplify(sp.diff(exact, e).subs(e, 0))
    slope0 = sp.limit(sp.powdenest(slope.subs(om, sp.symbols("w", positive=True) / 4), force=True), sp.symbols("w", positive=True), 0)
    got = sp.simplify((freq - om) / eps ** 2)
    check("order 2 on the planted pair gives the exact eps^2 term at low frequency", sp.simplify(got - slope0) == 0, f"series {got}, exact {slope0}")
    # the fold: K(u) = d u^2 - kappa u^4 / 2 + 2 s F u on the axis of the drive; dK/du = 0 and d2K/du2 = 0
    d, kappa, F, sv = sp.symbols("delta kappa F s", positive=True)
    u = sp.symbols("u", real=True)
    Ku = d * u ** 2 - kappa * u ** 4 / 2 + 2 * sv * F * u
    u0 = -sp.cbrt(sv * F / (2 * kappa))
    d0 = 3 * sp.cbrt(kappa * sv ** 2 * F ** 2 / 4)
    sub = lambda f: sp.powsimp(sp.expand_power_base(f.subs({d: d0, u: u0}), force=True), force=True)
    check("the two periodic orbits meet at delta = 3 (kappa s^2 F^2 / 4)^(1/3), |w| = (s F / 2 kappa)^(1/3)",
          sp.simplify(sub(sp.diff(Ku, u))) == 0 and sp.simplify(sub(sp.diff(Ku, u, 2))) == 0, "both derivatives vanish there")
    finish()


'''
mark = "# ------------------------------------------------------------------------------------------------ steps 5 and 7"
assert s.count(mark) == 1
s = s.replace(mark, new + mark)
s = s.replace("periods=cmd_periods, curve=cmd_curve, resonant=cmd_resonant)", "periods=cmd_periods, curve=cmd_curve, resonant=cmd_resonant, derive=cmd_derive)")
s = s.replace('''    first = sp.limit(sp.diff(exact, e).subs(e, 0).rewrite(sp.sqrt), om, 0) if False else sp.limit(1 / (1 - 2 * om), om, 0)
    slope = sp.simplify(sp.diff(exact, e).subs(e, 0))
    slope0 = sp.limit(sp.powdenest(slope.subs(om, sp.symbols("w", positive=True) / 4), force=True), sp.symbols("w", positive=True), 0)
    got''', '''    slope = sp.diff(exact, e).subs(e, 0)                                  # = 1 / (2 sqrt((1/2 - om)^2))
    slope0 = sp.nsimplify(slope.subs(om, 0))
    got''')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
