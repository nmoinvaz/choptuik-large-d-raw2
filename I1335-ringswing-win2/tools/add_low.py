p = 'D:/choptuik-ringswing/solver/newmath/ring_resonance.py'
s = open(p, encoding='utf-8').read()


def sub(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)


code = '''# ------------------------------------------------------------------------------------------------ the extra pairs just above D = 3
# (solution, the D of the state from which the end is sought, the first guess of the end, which end)
LOW_ENDS = ((1, 3.028, 3.032, "upper"), (2, 3.02, 3.042, "upper"), (3, 3.0145, 3.0185, "upper"), (3, 3.0065, 3.006, "lower"))


def follow_ring(sol, D):
    """the ring of the averaged background at D, followed to full pulsing: (state at the last s reached, that s).  s < 1: the ring is gone there"""
    mu, G = sol.at(D)
    st = center(Ham(mu, G, "mean"))
    z = np.array([st["x"], st["x"] * st["p"]]); s = 0.0; step = 0.05
    last = ring_rotation(sol, D, z, 0.0); path = [(0.0, z, last["rot"])]
    while s < 1 - 1e-12 and step > 1e-4:
        t = min(1.0, s + step)
        guess = z if len(path) < 2 else z + (z - path[-2][1]) * (t - s) / (s - path[-2][0])
        q = ring_rotation(sol, D, guess, t)
        if q and np.hypot(q["x"] - guess[0], q["y"] - guess[1]) < 0.03 and abs(q["rot"] - path[-1][2]) < 0.15:
            s = t; z = np.array([q["x"], q["y"]]); path.append((s, z, q["rot"])); step = min(0.1, step * 1.5); last = q
        else:
            step /= 2
    return last, s


def cmd_low():
    """the extra pair of each of solutions 1 to 3 just above D = 3 (its whole number is the solution's number).  At every state: n of the averaged ring and
    delta of the drive, and the rotation number of that ring followed to full pulsing.  The ends on the full equations (trace 2), and where the leading
    formula puts them"""
    bg = KW["bg"]; rows = []; ends = []
    sols = {k: Solution(k, bg) for k in (1, 2, 3)}

    def averaged(k, D):
        mu, G = sols[k].at(D); h = Ham(mu, G, "ham"); r = center(h)
        nf = normal_form(r["A"], r["K"], h.harmonics(r["x"], r["p"], 2 * k + 2), k)
        return nf["omega"], shift(nf["kappa"], nf["F"]), nf, center(Ham(mu, G, "inv2"))["omega"]

    for k, sol in sols.items():
        for D in (float(v) for v in sol.D if v < 3.05 + 1e-9):
            n, d, nf, n2 = averaged(k, D)
            q, s = follow_ring(sol, D)
            rows.append([k, D, n, n2, nf["kappa"], nf["F"], d, n - k - d, s, q["rot"], q["tr"] if s == 1 else ""])
            print(f"  solution {k} D {D:.9g}: n {n:.4f} (rho^-2 {n2:.4f}), delta {d:.4f}; full rotation " +
                  (f"{q['rot']:.4f}" if s == 1 else f"-: the ring is gone at s = {s:.3f}, rotation {q['rot']:.3f}"), flush=True)
    for k, D0, guess, which in LOW_ENDS:
        sol = sols[k]
        q, s = follow_ring(sol, D0)
        assert s == 1, (k, D0)
        r = End(sol, "ham").solve((q["x"], q["y"], guess), 1.0)
        check(f"solution {k} the {which} end of the extra pair is found", r is not None, f"from the state at D {D0}")
        if r is None:
            continue
        u, M, rot, _ = r; turns = rotation(M, rot); D = float(u[2])
        want = k + 1 if MUT == "whole" else k                            # the control: the next whole number
        check(f"solution {k} {which} end: the rotation number is {want}", abs(turns - want) < 1e-3, f"D {D:.6f}, rotation {turns:.5f}")
        n, d, _, n2 = averaged(k, D)
        lead = None
        if which == "upper":                                             # n - k = delta, by secant in D
            def g(Dv):
                v = averaged(k, Dv)
                return v[0] - k - v[1]
            a, b = D, D + 0.01; ga, gb = g(a), g(b)
            for _ in range(20):
                a, b, ga = b, b - gb * (b - a) / (gb - ga), gb; gb = g(b)
                if abs(b - a) < 1e-7:
                    break
            lead = b
        ends.append([k, which, D, turns, n, n2, d, n - k, "" if lead is None else lead, "" if lead is None else lead - D])
        print(f"  solution {k} {which} end: D {D:.6f}; n {n:.4f}, delta {d:.4f}; leading formula " + (f"{lead:.4f} ({lead - D:+.4f})" if lead else "-"), flush=True)
    if "out" in KW and MUT is None:
        write_csv(KW["out"], ["solution", "D", "n", "n_rho_minus_2", "kappa", "F", "delta", "n_minus_whole_minus_delta", "s_reached", "rotation_at_s", "trace"], rows)
        write_csv(KW["ends_out"], ["solution", "end", "D_end", "rotation", "n", "n_rho_minus_2", "delta", "n_minus_whole", "D_end_leading", "D_end_leading_minus_exact"], ends)
    finish()


'''
sub('FAMS = ("ham", "mean", "inv1", "ln", "inv2")', code + 'FAMS = ("ham", "mean", "inv1", "ln", "inv2")')
sub('blind=cmd_blind, normal=cmd_normal)', 'blind=cmd_blind, normal=cmd_normal, low=cmd_low)')
a = '    ring_resonance.py blind --k=4 --bg=DIR --out=CSV [--mutate='
sub(a, '''    ring_resonance.py low --bg=DIR --out=CSV --ends_out=CSV [--mutate=whole]   the extra pair just above D = 3 (ring_resonance_low.csv and
                                                                          ring_resonance_low_ends.csv)
''' + a)
sub('    ring_resonance.py normal --bg=BG --ends=solver/newmath/ring_resonance_ends.csv --out=ring_resonance_normal.csv\n',
    '    ring_resonance.py normal --bg=BG --ends=solver/newmath/ring_resonance_ends.csv --out=ring_resonance_normal.csv\n'
    '    ring_resonance.py low --bg=BGLOW --out=ring_resonance_low.csv --ends_out=ring_resonance_low_ends.csv\n')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
