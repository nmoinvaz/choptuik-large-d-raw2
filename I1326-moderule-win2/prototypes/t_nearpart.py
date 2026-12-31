exec(open('D:/choptuik-moderule-out/t_wkb.py').read().split("rows = [r for r in T")[0])
def seg(c, lam, via, end):
    t = np.linspace(0, 1, 400) * via
    r0 = track(np.sqrt(c(t) ** 2 - 8 * lam * t / w ** 2), 1.0)[-1]
    x = (XG + 1) / 2; tau = np.sin(math.pi * x / 2); dt = math.pi / 2 * np.cos(math.pi * x / 2) * WG / 2
    S = via + (end - via) * tau
    cc = c(S); r = track(np.sqrt(cc ** 2 - 8 * lam * S / w ** 2), r0)
    return np.sum(cc * r * w ** 2 / (4 * S ** 2) * (end - via) * dt) / (2j * math.pi)
rows = [r for r in T if int(r['solution']) == k]
ch = R.Chain(C, 1j * C.w)
for r in rows:
    m = k - 1 - int(r['dot']); avg = complex(float(r['growth_averaged']) - 2, float(r['freq_averaged']))
    ch.to(avg); Sn = w * w * ch.t2 / 2
    line = f"dot {r['dot']} miss in N (closed) {-ch.nu(avg)-m-0.5:.4f}"
    for via in (-0.12j, -0.06 - 0.12j):
        try:
            sn = turning(c_stored, avg, Sn)
            line += f" | near part of stored - closed, via {via}: {-(seg(c_stored, avg, via, sn) - seg(closed_c, avg, via, Sn)):.4f} (turning point {sn:.3f})"
        except RuntimeError as e:
            line += f" | {e}"
    print(line, flush=True)
