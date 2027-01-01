# many starts at one held point
SIZES = (0.1, 0.3, 1.0, 3.0, 10.0, 30.0)
STATES_USED = range(1, 10)


def held_point(q, exe, x, r):
    """the map's root at number x and ln size r: (r, w, A, a, Y, Z, g)"""
    got = list(walk(q, exe, x, ladder_to(r)))
    assert len(got) == len(ladder_to(r)), f"the walk to ({x}, {r}) stops after {len(got)} steps"
    return got[-1]


def starts(point, states, seed, trials):
    """(family, size, Y, Z) at the point's omega and a, all with the point's first harmonic at the center"""
    _, _, A, b, Y, Z, _ = point
    K = Y.shape[1]
    rng = np.random.default_rng(seed)

    def noise(shape):
        return (rng.standard_normal(shape) + 1j * rng.standard_normal(shape)) / np.sqrt(2)

    def higher(f, Y2=Y, Z2=Z):
        Y2, Z2 = Y2.copy(), Z2.copy()
        Y2[:, 1:] *= f
        Z2[:, 1:] *= f
        Y2[0, 0] = Y[0, 0]
        return Y2, Z2

    for R in SIZES:
        for _ in range(trials):
            yield ("random by harmonic", R, *higher(1 + R * noise(K - 1)))
            yield ("random by entry", R, *higher(1 + R * noise((len(Y), K - 1))))
    i = np.arange(1, K)
    for name, f in (("sign -1", -1.0 + 0 * i), ("sign (-1)^i", (-1.0) ** i), ("phase i^i", 1j**i), ("phase -i^i", (-1j) ** i)):
        yield (name, 0.0, *higher(f))
    yield ("conjugate", 0.0, *higher(1.0, np.concatenate([Y[:, :1], Y[:, 1:].conj()], 1), np.concatenate([Z[:, :1], Z[:, 1:].conj()], 1)))
    if states is None:
        return
    for n in STATES_USED:
        s = c.read(f"{states}/n{n}.txt")
        Yn, Zn = (c.fit(c.revar(c.extend(F, m.J), s[2], b, m.J), m.M, m.J) for F in s[4:6])
        turn = np.exp(-1j * np.angle(Yn[0, 0]) * np.arange(1, 2 * K, 2))  # a time shift: the first harmonic real
        Yn, Zn = Yn * turn, Zn * turn
        f = A / abs(Yn[0, 0])
        power = f ** np.arange(1, 2 * K, 2)
        for name, Y2, Z2 in (
            (f"solution {n} whole", Yn * f, Zn * f),
            (f"solution {n} by power", Yn * power, Zn * power),
            (f"solution {n} higher", np.concatenate([Y[:, :1], (Yn * power)[:, 1:]], 1), np.concatenate([Z[:, :1], (Zn * power)[:, 1:]], 1)),
        ):
            Y2[0, 0] = Y[0, 0]
            yield (name, 0.0, Y2, Z2)


def one_start(job):
    exe, plant, w, b, Y, Z = job
    out = solve(exe, m.M, m.J, b, w, Y, Z, num=("dd",), wait=60, plant=plant)
    return None if out is None else (out[0], out[1], out[2])


def same(h, k, tol=1e-6):
    """center harmonics 3 .. M equal"""
    return np.linalg.norm(h - k) <= tol * np.linalg.norm(k)


def search(exe, point, tried, plant=None):
    w, b = point[1], point[3]
    jobs = [(exe, plant, w, b, Y, Z) for _, _, Y, Z in tried]
    with multiprocessing.get_context("fork").Pool(int(OPT.get("procs", 3))) as pool:
        return pool.map(one_start, jobs, chunksize=1)


# the planted test
PLANT_AT = ((3.0, 0.0), (1.5, 1.2), (4.5, -1.2))


def plants(K):
    """the factors on the stored harmonics 3 .. M that make the second root"""
    rng = np.random.default_rng(7)
    for f in (1.1, 1.3, 2.0, 4.0, -1.0):
        yield f"times {f:g}", f * np.ones(K - 1)
    yield "each turned", 1 + (rng.standard_normal(K - 1) + 1j * rng.standard_normal(K - 1)) / np.sqrt(2)


def plant(states, exe, planted_exe, out):
    """a second root built into the equations, and the same starts as scan's, without the other solutions' fields"""
    q = m.known(states)
    trials = int(OPT.get("trials", 12))
    rows, bad = [], 0
    for x, r in PLANT_AT:
        point = held_point(q, exe, x, r)
        _, w, A, b, Y, Z, g = point
        h1 = Y[0, 1:]
        plain = [solve(e, m.M, m.J, b, w, Y * 1.001, Z) for e in (exe, planted_exe)]
        equal = all(np.array_equal(u, v) for u, v in zip(plain[0][:2], plain[1][:2]))
        print(f"({x}, {r}): the planted program without a plant file gives the same digits: {equal}")
        bad += not equal
        tried = list(starts(point, None, int(1000 * x + 10 * r + 100), trials))
        found_some = 0
        for name, f in plants(Y.shape[1]):
            Y2, Z2 = Y.copy(), Z.copy()
            Y2[:, 1:] *= f
            Z2[:, 1:] *= f
            h2 = Y2[0, 1:]
            delta = float(np.linalg.norm(h2 - h1) / np.linalg.norm(h1))
            with tempfile.TemporaryDirectory() as d:
                c.write(f"{d}/plant.txt", m.M, m.J, b, w, Y2, Z2)
                with open(f"{d}/plant.txt", "a") as file:
                    file.write("\n".join(map(repr, np.stack([h1.real, h1.imag], -1).ravel().tolist())) + "\n")
                path = None if MUTATE == "noplant" else f"{d}/plant.txt"
                exact = solve(planted_exe, m.M, m.J, b, w, Y2, Z2, num=("dd",), plant=path)
                holds = exact is not None and same(exact[0][0, 1:], h2)
                results = search(planted_exe, point, tried, path)
            tally = {}
            for (family, size, _, _), res in zip(tried, results):
                key = (family if not size else family, size)
                t = tally.setdefault(key, [0, 0, 0, 0, 0])
                t[0] += 1
                which = 4 if res is None else 1 if same(res[0][0, 1:], h1) else 2 if same(res[0][0, 1:], h2) else 3
                t[which] += 1
            total = np.sum(list(tally.values()), 0)
            found_some += total[2] > 0
            bad += not holds
            print(
                f"  {name:12s} distance {delta:.3g}: starts {total[0]}, stored {total[1]}, planted {total[2]}, other {total[3]},"
                f" failed {total[4]}; from the planted root itself it stays: {holds}"
            )
            rows += [[x, r, name, f"{delta:.4g}", int(holds), family, size, *t] for (family, size), t in tally.items()]
        bad += not found_some
    write(out, ["number", "ln_size", "plant", "distance", "root_holds", "start", "start_size", "starts", "stored", "planted", "other", "failed"], rows)
    print("ok" if not bad else f"FAIL: {bad}")
    return int(bool(bad))


