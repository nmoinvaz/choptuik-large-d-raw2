# the search over the map
NUMBERS = (0.5, 1.5, 2.5, 3.5, 4.5, 5.5)
SIZES_LN = (-2.4, -1.2, 0.0, 1.2, 2.4)


def resolve(exe, w, b, Y, Z, M, J):
    """the root (Y, Z, a = b) solved again with J powers and M harmonics: (Y, Z, b) or None"""
    old = m.J
    m.J = J
    b2 = m.scale(w)
    m.J = old
    Y2, Z2 = (c.fit(c.revar(c.extend(F, J), b, b2, J), M, J) for F in (Y, Z))
    out = solve(exe, M, J, b2, w, Y2, Z2, num=("dd", "fixed"), wait=120)
    return None if out is None else (out[0], out[1], b2)


def again(job):
    """how far the center's harmonics 3 .. 13 of a root move: J 44 to 52, 52 to 60, and M 13 to 17"""
    exe, w, b, Y, Z = job
    h = Y[0, 1:7]
    moves, at_ = [], (Y, Z, b)
    for J in (52, 60):
        at_ = None if at_ is None else resolve(exe, w, at_[2], at_[0], at_[1], 13, J)
        if at_ is None:
            moves.append(float("inf"))
            continue
        moves.append(float(np.linalg.norm(at_[0][0, 1:7] - h) / np.linalg.norm(h)))
    more = resolve(exe, w, b, Y, Z, 17, 44)
    moves.append(float("inf") if more is None else float(np.linalg.norm(more[0][0, 1:7] - h) / np.linalg.norm(h)))
    return moves


def survives(moves):
    """the same root with more terms and more harmonics"""
    return all(v < 1e-2 for v in moves) and abs(moves[1] - moves[0]) < 1e-3


def scan(states, exe, out, out_roots):
    q = m.known(states)
    trials = int(OPT.get("trials", 20))
    rows, roots, bad = [], [], 0
    for x in NUMBERS:
        for r in SIZES_LN:
            point = held_point(q, exe, x, r)
            _, w, A, b, Y, Z, g = point
            h1 = Y[0, 1:] * (1.01 if MUTATE == "shift" else 1.0)
            tried = list(starts(point, states, int(1000 * x + 10 * r + 100), trials))
            results = search(exe, point, tried)
            back = {R: [0, 0] for R in SIZES}
            kinds = {"solution": [0, 0], "sign": [0, 0]}
            others, stored, failed = [], 0, 0
            for (family, size, _, _), res in zip(tried, results):
                home = res is not None and same(res[0][0, 1:], h1)
                t = back[size] if size else kinds["solution" if family.startswith("solution") else "sign"]
                t[0] += home
                t[1] += 1
                stored += home
                failed += res is None
                if res is None or home:
                    continue
                for o in others:
                    if same(res[0][0, 1:], o["Y"][0, 1:]):
                        o["count"] += 1
                        break
                else:
                    others.append({"Y": res[0], "Z": res[1], "g": res[2], "count": 1, "family": family, "size": size})
            with multiprocessing.get_context("fork").Pool(int(OPT.get("procs", 3))) as pool:
                moved_by = pool.map(again, [(exe, w, b, o["Y"], o["Z"]) for o in others], chunksize=1)
            base = again((exe, w, b, Y, Z))
            kept = [o for o, v in zip(others, moved_by) if survives(v)]
            bad += not survives(base) or back[SIZES[0]][0] == 0
            for i, (o, v) in enumerate(zip(others, moved_by)):
                roots.append(
                    [x, r, i, o["count"], o["family"], o["size"], f"{abs(o['Y'][0, 1]):.6e}", f"{abs(o['Y'][0, 2]):.6e}", f"{o['g'].real:.6e}", f"{o['g'].imag:.6e}"]
                    + [f"{u:.2e}" for u in v]
                    + [int(survives(v))]
                )
            rows.append(
                [x, r, f"{w:.8f}", f"{A:.8f}", len(tried), stored, len(tried) - stored - failed, failed, len(others), len(kept), 1 + len(kept)]
                + [f"{back[R][0]}/{back[R][1]}" for R in SIZES]
                + [f"{t[0]}/{t[1]}" for t in kinds.values()]
                + [f"{v:.2e}" for v in base]
            )
            print(
                f"({x}, {r}): starts {len(tried)}, stored {stored}, failed {failed}; other roots {len(others)}, that stay {len(kept)}; "
                f"random starts back by size {' '.join(f'{back[R][0]}/{back[R][1]}' for R in SIZES)}",
                flush=True,
            )
            write(
                out,
                ["number", "ln_size", "omega", "A", "starts", "stored", "to_other", "failed", "other_roots", "other_roots_that_stay", "distinct_solutions"]
                + [f"back_size_{R:g}" for R in SIZES]
                + ["back_solution_starts", "back_sign_starts", "stored_move_J52", "stored_move_J60", "stored_move_M17"],
                rows,
            )
            write(
                out_roots,
                ["number", "ln_size", "root", "starts_reaching", "first_start", "first_size", "abs_h3", "abs_h5", "g_re", "g_im", "move_J52", "move_J60", "move_M17", "stays"],
                roots,
            )
    print(f"{len(rows)} points, {len(roots)} other roots of the system at J 44, M 13, {sum(r[-1] for r in roots)} that stay")
    print("ok" if not bad else f"FAIL: at {bad} points the stored root does not come back or does not stay")
    return int(bool(bad))


# how far a contraction reaches
def bound_at(job):
    """single shooting in the center's harmonics 3 .. M, in units of the stored harmonic's size: 1 / L, with L from the second
    derivative at the root, and the norm of I - J^-1 DF at half of that distance"""
    import mpmath

    x, r, w, b, y0 = job
    M, J, bits = m.M, m.J, 212
    mpmath.mp.prec = bits
    y, _, last = polish(y0, b, w, M, J)
    with gmpy2.context(gmpy2.get_context(), precision=bits):
        y = [gmpy2.mpc(v) for v in y]
        for _ in range(3):
            f = conditions(y, b, w, M, J, bits)[0]
            step = mpmath.lu_solve(jacobian(y, b, w, M, J, bits, f), mpmath.matrix([mpmath.mpf(str(v)) for v in f]))
            for j in range(M - 1):
                y = moved(y, j, -gmpy2.mpfr(mpmath.nstr(step[j], 60)))
        unit = [abs(complex(y[1 + j // 2])) for j in range(M - 1)]

        def slopes(at_):
            f = conditions(at_, b, w, M, J, bits)[0]
            j_ = jacobian(at_, b, w, M, J, bits, f)
            return mpmath.matrix([[j_[i, k] * unit[k] for k in range(M - 1)] for i in range(M - 1)])

        def away(v):
            at_ = y
            for j in range(M - 1):
                at_ = moved(at_, j, gmpy2.mpfr(float(v[j] * unit[j])))
            return at_

        def norm(a):
            return float(np.linalg.norm(np.array([[float(a[i, k]) for k in range(M - 1)] for i in range(M - 1)]), 2))

        D = slopes(y)
        inverse = D**-1
        eps = 1e-10
        second = [norm(inverse * (slopes(away(eps * e)) - D)) / eps for e in np.eye(M - 1)]
        L = float(np.sqrt(np.sum(np.square(second))))
        rho = 1.0 / L
        rng = np.random.default_rng(int(1000 * x + 10 * r + 100))
        directions = [np.eye(M - 1)[int(np.argmax(second))]]
        directions += [v / np.linalg.norm(v) for v in rng.standard_normal((3, M - 1))]
        reach = (30.0 if MUTATE == "far" else 0.5) * rho
        there = max(norm(inverse * slopes(away(s * reach * v)) - mpmath.eye(M - 1)) for v in directions for s in (1, -1))
    return [x, r, f"{w:.8f}", f"{L:.4e}", f"{rho:.4e}", f"{there:.4f}", f"{last:.1e}"]


def bound(states, exe, out):
    q = m.known(states)
    jobs = []
    for x in NUMBERS:
        for r in SIZES_LN:
            _, w, _, b, Y, _, _ = held_point(q, exe, x, r)
            jobs.append((x, r, w, b, list(Y[0])))
    with multiprocessing.get_context("fork").Pool(int(OPT.get("procs", 3))) as pool:
        rows = pool.map(bound_at, jobs, chunksize=1)
    write(out, ["number", "ln_size", "omega", "L", "radius_1_over_L", "norm_at_half_radius", "polish_last_step"], rows)
    bad = [(r[0], r[1]) for r in rows if not float(r[5]) < 1]
    print(f"radius 1/L in units of each harmonic: {min(float(r[4]) for r in rows):.2e} to {max(float(r[4]) for r in rows):.2e}")
    print(f"norm of I - J^-1 DF at half of it: at most {max(float(r[5]) for r in rows):.3f}")
    print("ok" if not bad else f"FAIL: not below 1 at {len(bad)} points {bad[:5]}")
    return int(bool(bad))


