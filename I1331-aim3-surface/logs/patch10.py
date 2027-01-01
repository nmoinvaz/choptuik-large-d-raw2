p = 'notes/AIM_THREE.md'
s = open(p, encoding='utf-8').read()


def sub(old, new):
    global s
    assert s.count(old) == 1, (old, s.count(old))
    s = s.replace(old, new)


sub('RESULT\n', '''**A collapse that starts next to solution 3 goes to solution 1, and does not stay near solution 2.** This is numerical
evidence at D = 12, for starts 10⁻³ from solution 3 along its first two growing modes, with either sign, tuned in the
strength p alone. The end point is refitted inside the run.

- Solution 3 is left after one zero of dφ/du at the center (none for the minus sign of mode 2).
- The closest pass to solution 2 is 0.14 to 0.26 of its field, at one zero. No run comes within 0.1.
- Solution 1 is within 0.1 from zero 2 to 6 on, and the run then leaves it at its own growing rate.

Strength and aim, J = 60, double-double, both ends of the bracket (`data/aim_three_runs.csv`, `aim_three_zeros.csv`):

| start | p* | closest to solution 2, at zero | first zero on solution 1 | zeros shared |
| :-- | --: | --: | --: | --: |
| mode 1, eps +10⁻³ | −1.7399×10⁻³ | 0.142, 4 | 6 | 15 |
| mode 2, eps +10⁻³ | −7.690×10⁻⁴ | 0.178, 3 | 5 | 15 |
| mode 1, eps −10⁻³ | +1.5337×10⁻³ | 0.263, 3 | 4 | J60M1N |
| mode 2, eps −10⁻³ | −1.1900×10⁻³ | 0.150, 1 | 2 | J60M2N |
| solution 3 itself | −6.6×10⁻⁹ | 0.35, 1 | not reached | 7 |

J80TABLE

- **Solution 3 itself** is held for three zeros. Then the direction of leaving is set by the run's own errors, not by
  the data. On J = 60 the end point moves past what the start data reach, and the run says nothing further.
- **Starts of 10⁻².** Only mode 1 with the minus sign has a border near 0: p* = +0.015419 on both domains, and it is on
  solution 1 from zero 3. With the plus sign p* is −0.058 on the domain of 1.4 and −0.039 on that of 1.2, so the data
  beyond the cone decide it. Mode 2 makes a black hole down to p = MODE2DEEP.

### A second tuned number

SECOND
''')

sub('CASE\n', '''AIM_TUNE's start from solution 2 (mode 2, eps 10⁻³, J = 80) gives p* = −3.333370×10⁻⁴ here, against −3.333347×10⁻⁴
in that note. The start data are made again here, and the rational continuation rounds differently on another machine
at its outer end. A float64 border from the stored start data gives the note's −3.333347×10⁻⁴.
''')

sub('CONTROLS\n', '''`python3 solver/matter/aim_three.py check` exits 0, and 1 with each of its mutations.

- **End point held 2 % early** (float64, J = 60, three starts): the runs have 2 to 4 zeros and none shows solution 1.
- **Solutions exchanged** (`--mutate=swap`): no run is on solution 2 for three half periods.
- **Data beyond the cone.** Domains of 1.2 and 1.4 times the cone give the same p* to 1.2×10⁻⁹ for solution 3 itself,
  and to 7×10⁻⁵ of its value or better for the starts of 10⁻³, except 1.7×10⁻³ for mode 2 with the plus sign.
- **Leaving solution 1.** RATES
''')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
