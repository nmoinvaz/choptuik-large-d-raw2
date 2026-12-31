exec(open('D:/choptuik-moderule-out/t_next3.py').read())
for k in [int(v) for v in ARGS[0].split(',')]:
    C, nu0, out = R.predict_solution(k)
    ch = R.Chain(C, 1j * C.w)
    rows = [r for r in T if int(r['solution']) == k]
    mo, mn, mw, pe = [], [], [], 0
    t0 = time.time()
    for r in rows:
        m = k - 1 - int(r['dot'])
        lam, t1, t2 = out[m]
        avg = complex(float(r['growth_averaged']) - 2, float(r['freq_averaged']))
        sol = complex(float(r['growth_solved']) - 2, float(r['freq_solved']))
        def f(z):
            v = ch.nu(z)
            d, err, near = dnu(C, C.th0, z, ch.t1, ch.t2, NH)
            return v + d + m + 0.5, d, err, near
        z0 = lam
        f0, d0, err, near = f(z0)
        dv = (ch.nu(z0 + 1e-4) - ch.nu(z0)) / 1e-4
        print(f'  m {m} rule {z0:.4f} f0 {f0:.4f} dv {dv:.4f} dnu {d0:.4f} near {abs(near):.4f} c0err {err:.1e}', flush=True)
        z1 = z0 - (f0) / dv
        for _ in range(8):
            f1, d1, err, near = f(z1)
            z2 = z1 - f1 * (z1 - z0) / (f1 - f0)
            z0, f0, z1 = z1, f1, z2
            if abs(z1 - z0) < 1e-4: break
        pe = max(pe, err)
        mo.append(abs(lam - avg)); mn.append(abs(z1 - avg)); mw.append(abs(z1 - sol))
        print(f'{k} dot {r["dot"]} rule {lam.real+2:.4f} {lam.imag:.4f}  next {z1.real+2:.4f} {z1.imag:.4f}  averaged {avg.real+2:.4f} {avg.imag:.4f}  miss {abs(lam-avg):.4f} -> {abs(z1-avg):.4f}  dnu {d1:.4f} near {abs(near):.4f} c0err {err:.1e}', flush=True)
    print(f'solution {k}: mean miss against averaged {np.mean(mo):.4f} -> {np.mean(mn):.4f}; against solved {np.mean(mw):.4f}; averaged against solved {np.mean([abs(complex(float(r["growth_averaged"]), float(r["freq_averaged"])) - complex(float(r["growth_solved"]), float(r["freq_solved"]))) for r in rows]):.4f}; {time.time()-t0:.0f} s', flush=True)
