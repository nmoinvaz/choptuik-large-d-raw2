exec(open('D:/choptuik-moderule-out/t_next3.py').read())
C, nu0, out = R.predict_solution(6)
for m in (4, 0):
    lam, t1, t2 = out[m]
    S1 = C.w ** 2 * t1 / 2
    print(f'm {m} lam {lam:.3f} S_far {S1:.3f} th0 {C.th0:.4f} g0 {1/C.cinf.real**2:.4f} S_near {C.w**2*t2/2:.4f}', flush=True)
    for N in (24, 32, 48):
        t = time.time()
        at = ray(C.th0, S1, N)
        tau = np.array([0.25, 0.5, 0.75, 1.0]); c0, c2 = at(tau)
        err = np.abs(c0 - C.c(2 * S1 * tau / C.w ** 2))
        print(f'  N {N} c0 err', ' '.join(f'{v:.1e}' for v in err), ' c2', ' '.join(f'{v:.4f}' for v in c2), f'{time.time()-t:.0f} s', flush=True)
