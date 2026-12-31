def edit(p, pairs):
    s = open(p, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (p, a)
        s = s.replace(a, b)
    open(p, 'w', encoding='utf-8', newline='\n').write(s)


edit('solver/newmath/ring_resonance.py', [
    ('''    At each D: n of the averaged ring''', '''    At the fold of solution k's last pair also the s^2 term of its end, at s = 0.05, by each order of --orders=2,3,5,6.
    At each D: n of the averaged ring'''),
    ('''    rows.append([k, D0, 0, "", "", "", "", "", "static"]); rows.append([k, D2, 0, "", "", "", "", "", "second order"])
    if "out" in KW:
        write_csv(KW["out"], ["solution", "D", "whole", "n", "kappa", "F", "delta", "n_minus_m", "pair"], rows)''',
     '''    rows.append([k, D0, 0, "", "", "", "", "", "static"]); rows.append([k, D2, 0, "", "", "", "", "", "second order"])
    for order in [int(v) for v in KW.get("orders", "2,3,5,6").split(",")]:
        got = walk_fold(sol, st, 0, about, order, (0.0, 0.0, D0), [0.05], False)
        c = (float(got[0.05][2]) - D0) / 0.05 ** 2 if 0.05 in got else float("nan")
        print(f"  last pair, order {order}: (D_end(0.05) - D_end(0)) / 0.05^2 = {c:+.4f}", flush=True)
        rows.append([k, D0, 0, "", "", "", "", "", "s^2 term", order, c])
    if "out" in KW:
        write_csv(KW["out"], ["solution", "D", "whole", "n", "kappa", "F", "delta", "n_minus_m", "pair", "order", "s2_coefficient"],
                  [r + [""] * (11 - len(r)) for r in rows])'''),
    ('''The background between stored states is the polynomial in ln(D - 3) through the six nearest ones (mu and every Chebyshev-Fourier coefficient of a).
''', '''The background between stored states is the polynomial in ln(D - 3) through the six nearest ones (mu and every Chebyshev-Fourier coefficient of a).

The tables beside this file, from the repository root (BG: samples of solutions 1 to 3, BG4: of solution 4, both made by sample):
    ring_resonance.py loo --bg=BG --out=ring_resonance_loo.csv
    ring_resonance.py count --bg=BG --out=ring_resonance_count.csv
    ring_resonance.py ends --bg=BG --out=ring_resonance_ends.csv
    ring_resonance.py drive --bg=BG --out=ring_resonance_drive.csv
    ring_resonance.py resonant --bg=BG --ends=solver/newmath/ring_resonance_ends.csv --out=ring_resonance_turning.csv
    ring_resonance.py means --bg=BG --out=ring_resonance_means.csv
    ring_resonance.py average --bg=BG --order=3 --out=ring_resonance_average.csv
    ring_resonance.py second --bg=BG --out=ring_resonance_second.csv
    ring_resonance.py periods --bg=BG --out=ring_resonance_periods.csv
    ring_resonance.py curve --bg=BG --out=ring_resonance_curve.csv
    ring_resonance.py predict --k=4 --D=3.9,3.8,4.1,4.3,4.5 --bg=BG4 --out=ring_resonance_predict.csv
    ring_resonance.py blind --k=4 --bg=BG4 --out=ring_resonance_blind.csv
'''),
    ('''    ring_resonance.py periods --bg=DIR --out=CSV                        step 7: half echo, frequency of the ring, their product
''', '''    ring_resonance.py periods --bg=DIR --out=CSV                        step 7: half echo, frequency of the ring, their product
    ring_resonance.py curve --bg=DIR --out=CSV                          n of the averaged ring against D
    ring_resonance.py derive [--mutate=generator|bracket|fold]          sympy: the second-order averaging term and the fold of the driven oscillator
    ring_resonance.py resonant --bg=DIR --ends=CSV --out=CSV            each pair's end against the pulsing's strength, averaged in the turning frame
    ring_resonance.py predict --k=4 --D=3.9,... --bg=DIR --out=CSV      step 6: pairs and last end from the averaged ring alone
    ring_resonance.py blind --k=4 --bg=DIR --out=CSV [--mutate=period]  step 6: the last pair found on the full equations
'''),
])
edit('notes/RING_RESONANCES.md', [
    ('0.037 to 0.048 in D', '0.036 to 0.048 in D'),
    ('A solution has six such pairs in all, two of them of the third kind (whole number 1).',
     'The three solutions have six pairs in all: three with the whole number 0, two with 1 and one with 2.'),
    ('The shortfall is one of order: it falls like\ns^(1/3) as the pulsing is weakened.',
     'The excess is a matter of order: it falls\nroughly like s^(1/3) as the pulsing is weakened.'),
    ('and is 35 % to 100 % too large at s = 1.', 'and is 20 % to 100 % too large at s = 1.'),
])
