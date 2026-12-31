exec(open('D:/choptuik-moderule-out/t_tones.py').read().split("def run(")[0])
S = lambda c0: T.tones(c0, a, J, 3e-3)
prev = None
for t in (0, 0.02, 0.05, 0.1, 0.2, 0.35, 0.5, 0.75, 1):
    z = S([C[j] + (avg[j] - C[j]) * arb(str(t)) for j in range(J + 1)])
    top = [y for y in z if y.imag > w.mid() * 0 + 1 and y.real > -0.6]
    print(f't {t:5}', ' '.join(f'{y.real:+.3f}{y.imag:+.3f}i' for y in sorted(z, key=lambda y: y.imag) if y.imag > 4), flush=True)
