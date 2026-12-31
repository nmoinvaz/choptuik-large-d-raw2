p = 'D:/choptuik-ringswing/solver/newmath/ring_resonance.py'
s = open(p, encoding='utf-8').read()


def sub(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)


sub('''    if "out" in KW and MUT is None:
        write_csv(KW["out"], ["solution", "D", "n", "n_rho_minus_2",''', '''    if "search" in KW:                                                   # the unstable ray the grid search found for solution 1's extra pair
        for r in read_csv(KW["search"]):
            D, x = float(r["D"]), float(r["x"])
            if x < 0.15 and float(r["trace"]) > 2 and D > 3.001:
                q = ring_rotation(sols[1], D, (x, float(r["y"])), 1.0)
                want = 2 if MUT == "whole" else 1
                check(f"solution 1 D {D:g}: the unstable ray of the extra pair has rotation number {want}", q is not None and abs(q["rot"] - want) < 1e-3,
                      "not closed" if q is None else f"x {x:.5f}, trace {q['tr']:+.4f}, rotation {q['rot']:.5f}")
    if "out" in KW and MUT is None:
        write_csv(KW["out"], ["solution", "D", "n", "n_rho_minus_2",''')
sub('ring_resonance.py low --bg=BGLOW --out=ring_resonance_low.csv --ends_out=ring_resonance_low_ends.csv\n',
    'ring_resonance.py low --bg=BGLOW --search=solver/newmath/ring_resonance_low_search.csv --out=ring_resonance_low.csv --ends_out=ring_resonance_low_ends.csv\n')
sub('ring_resonance.py low --bg=DIR --out=CSV --ends_out=CSV [--mutate=whole]', 'ring_resonance.py low --bg=DIR --out=CSV --ends_out=CSV [--search=CSV] [--mutate=whole]')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
