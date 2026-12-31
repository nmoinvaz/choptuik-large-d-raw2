exec(open('D:/choptuik-moderule-out/t_real.py').read().split("rows = [r for r in T")[0].split("sol = solve_ivp")[0])
for m in (k - 2, 0):
    lam, t1, t2 = out[m]
    S1 = w * w * t1 / 2
    print(f'm {m}: far turning point S = {S1:.3f}, v = {S1/(S1+ap):.3f} |v| {abs(S1/(S1+ap)):.3f}')
    for f in (0.1, 0.25, 0.5, 0.75, 0.9, 1.0):
        S = f * S1; v = S / (S + ap)
        vals = [np.polynomial.polynomial.polyval(v, c0[:n + 1]) for n in (J - 20, J)]
        cl = closed_c(S)
        print(f'   f {f:4.2f} |v| {abs(v):.3f} closed c {cl:.4f}  (stored - closed) omega^2 {complex((vals[1]-cl)*w*w):.4f}  series change J-20 to J {abs(vals[1]-vals[0]):.1e}')
