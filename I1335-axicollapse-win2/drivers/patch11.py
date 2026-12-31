p = 'axi_shape.py'
s = open(p, encoding='utf-8').read()
def sub(a, b):
    global s
    assert s.count(a) == 1, (a, s.count(a))
    s = s.replace(a, b)
sub('''with tau = -ln(u* - u).  `rate` fits the recurrence of a mode e^(lambda tau) times a part that changes sign after
half an echo, v(tau + D) = a v(tau) + b v(tau - D) with D = Delta / 2, over all x at once, and prints kappa and
omega of lambda = kappa + i omega.  `selftest` plants kappa = -0.02 and omega = 0.54 under noise and must get them
back; --mutate=sign drops the sign change and --mutate=delta takes a period 10 % off, and both must fail.''',
'''with tau = -ln(u* - u).  `rate` fits the recurrence of a mode e^(lambda tau) times a part that repeats after half
an echo, v(tau + D) = a v(tau) + b v(tau - D) with D = Delta / 2, over all x at once, and prints kappa and omega of
lambda = kappa + i omega.  The part changes sign after D for the psi fields and keeps it for the f fields.
`selftest` plants kappa = -0.02 and omega = 0.54 under noise, once with each sign, and must get them back;
--mutate=sign fits each with the other sign and --mutate=delta takes a period 10 % off, and both must fail.''')
sub('def recurrence(series, lo, hi, half, sign=-1.0):', 'def recurrence(series, lo, hi, half, sign):')
sub('''    kappa, omega, residual, roots = recurrence(series, lo, hi, delta / 2)''',
    '''    kappa, omega, residual, roots = recurrence(series, lo, hi, delta / 2, -1.0 if field.startswith("psi") else 1.0)''')
a = s.index('def selftest(mutate):')
b = s.index('def main():')
s = s[:a] + '''def selftest(mutate):
    rng = np.random.default_rng(1)
    kappa, omega, half = -0.02, 0.54, DELTA / 2
    failed = 0
    for sign in (-1.0, 1.0):
        series = []
        for x in (0.1, 0.2, 0.4):
            tau = np.arange(2.0, 12.0, 0.05)
            # g(tau + half) = sign * g(tau)
            first = 1.0 if sign < 0 else 2.0
            g = np.cos(first * math.pi * tau / half + x) + 0.3 * np.sin((first + 2) * math.pi * tau / half)
            v = x * x * np.exp(kappa * tau) * np.cos(omega * tau + 0.7) * g
            series.append((tau, v * (1 + 1e-4 * rng.standard_normal(len(tau)))))
        use = half * (1.1 if mutate == "delta" else 1.0)
        fit = -sign if mutate == "sign" else sign
        k, w, residual, _ = recurrence(series, 2.0, 12.0, use, fit)
        ok = abs(k - kappa) < 0.01 and abs(w - omega) < 0.02
        failed += not ok
        print(f"{'ok  ' if ok else 'FAIL'} planted kappa {kappa} omega {omega}, sign {sign:+.0f}: got {k:+.4f} "
              f"{w:.4f}, residual {residual:.1e}")
    return 1 if failed else 0


''' + s[b:]
open(p, 'w', encoding='utf-8', newline='\n').write(s)
