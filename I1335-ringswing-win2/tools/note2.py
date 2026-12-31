p = 'notes/RING_RESONANCES.md'
s = open(p, encoding='utf-8').read()


def sub(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)


new = '''### The next orders of the driven oscillator

`ring_resonance.py normal` carries the resonant normal form further, counting |w| as ε, s as ε³ and n − m as ε². Order
4 is the formula above. Order 5 adds the push of harmonic 2m on w². Order 6 adds the change of κ and of the push with
the amplitude, and the push of harmonic 3m on w³. The end on the normal form minus the end on the full equations, in D:

| pair | s | order 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|
| solution 2, second | 0.01 | −1.9×10⁻⁴ | −7.0×10⁻⁶ | −1.9×10⁻⁶ | −2.5×10⁻⁶ | +1.9×10⁻⁷ |
| solution 3, third | 0.01 | −1.7×10⁻⁴ | −2.6×10⁻⁵ | −2.1×10⁻⁵ | +2.8×10⁻⁶ | +6.9×10⁻⁷ |
| solution 3, second | 0.01 | −1.7×10⁻⁴ | +5.8×10⁻⁵ | −1.0×10⁻⁶ | −7.7×10⁻⁶ | +6.7×10⁻⁷ |
| solution 2, second | 0.3 | −0.0083 | −0.0036 | −0.0018 | −0.0020 | −0.0003 |
| solution 3, third | 0.3 | −0.0090 | −0.0046 | −0.0046 | +0.0030 | +0.0018 |
| solution 3, second | 0.3 | −0.0059 | −0.0040 | −0.0027 | −0.0082 | −0.0034 |
| solution 2, second | 1 | −0.048 | −0.041 | −0.015 | −0.006 | lost |
| solution 3, third | 1 | −0.036 | −0.022 | −0.024 | +0.025 | +0.039 |
| solution 3, second | 1 | −0.044 | lost | lost | +0.080 | lost |

At small s the series lands on the full equations (order 8 within 10⁻⁶ in D at s = 0.01), so the resonance and its
terms are all of the shift. At full strength it does not converge: the merged ring sits at |w| ≈ 0.4, and past order 5
or 7 the terms stop helping. The fold of solution 3's second pair is lost above s = 0.85 at order 5 and above 0.68 at
order 6; its order 7 value was found by a fresh start and may be another fold. Without the push of harmonic 2m the
higher orders do not move from order 4 (`--mutate=pump`, exit 1).

## 4. The average is that of the rays' Hamiltonian'''
sub('## 4. The average is that of the rays\' Hamiltonian', new)
sub('''  0.036 to 0.048 in D. It is exact as s → 0 (+1 % at s = 0.001).''', '''  0.036 to 0.048 in D. It is exact as s → 0 (+1 % at s = 0.001).
* Its next orders land on the full equations at small s. At full strength they do not converge: the best reaches
  0.006 and 0.022 in D for two of the three ends and helps the third not at all.''')
sub('''* The size of δ at full strength: the next order of the driven oscillator is not included here.''',
    '''* The size of δ at full strength: the series of section 3 does not converge there.''')
sub('''| `python3 $S means --bg=BG --out=ring_resonance_means.csv`''', '''| `python3 $S normal --bg=BG --ends=solver/newmath/ring_resonance_ends.csv --out=ring_resonance_normal.csv` | ring_resonance_normal.csv | 0; with `--mutate=pump` 1 |
| `python3 $S means --bg=BG --out=ring_resonance_means.csv`''')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
