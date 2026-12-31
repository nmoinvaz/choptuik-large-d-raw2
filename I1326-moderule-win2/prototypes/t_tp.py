exec(open('D:/choptuik-moderule-out/t_wkb.py').read().split("rows = [r for r in T")[0])
rows = [r for r in T if int(r['solution']) == k]
ch = R.Chain(C, 1j * C.w)
for r in (rows[-1], rows[0]):
    avg = complex(float(r['growth_averaged']) - 2, float(r['freq_averaged']))
    ch.to(avg)
    Sf, Sn = w * w * ch.t1 / 2, w * w * ch.t2 / 2
    for name, S in (('near', Sn), ('far', Sf)):
        z = S
        hist = []
        for i in range(40):
            f = c_stored(z) ** 2 - 8 * avg * z / w ** 2
            d = (c_stored(z + 1e-6) ** 2 - c_stored(z - 1e-6) ** 2) / 2e-6 - 8 * avg / w ** 2
            step = -f / d
            if abs(step) > 0.04: step *= 0.04 / abs(step)
            z = z + step
            hist.append((complex(np.round(z, 3)), round(float(abs(f)), 4)))
        print(f"dot {r['dot']} {name} closed {S:.3f}: f at closed point stored {complex(c_stored(S)**2 - 8*avg*S/w**2):.3f}; iterates", hist[:3], '...', hist[-4:])
