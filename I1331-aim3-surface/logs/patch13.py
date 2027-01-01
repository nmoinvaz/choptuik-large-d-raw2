p = 'notes/AIM_THREE.md'
s = open(p, encoding='utf-8').read()


def sub(old, new):
    global s
    assert s.count(old) == 1, (old, s.count(old))
    s = s.replace(old, new)


sub('Mode 2 makes a black hole down to p = MODE2DEEP.', '''Mode 2 has its borders at p = −0.45 and −0.59, with 1 and 2 zeros, far from solution 3.''')
sub('SECOND\n', '''The strength removes one of solution 2's three growing modes. A second number, the share q of solution 3's mode 2 in
the start, with p* found again at each q (float64, J = 60), moves the pass:

| q | closest to solution 2, at zero |
| --: | --: |
| −10⁻⁴ | 0.32, 1 |
| −4.5×10⁻⁵ | 0.21, 2 |
| −3×10⁻⁵ | 0.095, 2 |
| −2.4×10⁻⁵ | 0.044, 2 |
| −2×10⁻⁵ | 0.066, 2 |
| −10⁻⁵ of it and above | 0.105 or more |

- The best run found is at q = −2.4×10⁻⁵ to −2.5×10⁻⁵. It is next to solution 3 at zero 1 (0.004), 0.045 from solution
  2 at zero 2 and on solution 1 from zero 3. J = 80 gives 0.047 and the domain of 1.2 gives 0.046.
- So a second number brings the run to solution 2, for one zero. It does not make it stay. That would need a third.
''')
sub('NOTDONE\n', '''- J = 80 for the two starts with the minus sign in double-double. Their float64 borders are in the CSV files.
- The second number was scanned, not bisected, along one direction, in float64. No third number was tried.
- Modes 3 to 5 of solution 3 are not resolved, and no start adds them.
- The data beyond the cone are a choice. Two domains of one kind of data were compared.
- No mass scaling above a border, and no black hole is followed through its horizon.
''')
sub('REPRODUCE\n', '''From the repository root, with RAW the folder `I1331-aim3-surface` of choptuik-large-d-raw2:

```
python3 solver/matter/aim_three.py table --refs=RAW/refs/refs3_J80.npz,RAW/refs/refs3_J60.npz --dir=RAW/runs,RAW/runs_f64,RAW/runs_f64_m12,RAW/ctrl,RAW/ctrl12,RAW/q,RAW/q12,RAW/known
python3 solver/matter/aim_three.py exterior --cone=RAW/cone/s3_zero14.txt --refs=RAW/refs/refs3_J80.npz
python3 solver/matter/plot_aim_three.py --check
python3 solver/matter/aim_three.py check
```

One run, with STATE the series state `I1326-series-low-macm3/states/s3_D12_M41_J330.txt.gz` of choptuik-large-d-raw and
REFS12 the folder `I1331-aim12-win2/refs` of choptuik-large-d-raw2:

```
python3 solver/matter/aim_three.py cone --state=STATE --D=12 --zero --out=cone/s3_zero.txt
python3 solver/matter/aim_three.py cone --state=STATE --D=12 --zero --xe=1.4 --out=cone/s3_zero14.txt
python3 solver/matter/aim_three.py refs --cone=cone/s3_zero.txt --refs12=REFS12/refs_J60.npz --J=60 --out=refs/refs3_J60.npz
python3 solver/matter/aim_three.py border --cone=cone/s3_zero14.txt --refs=refs/refs3_J60.npz --J=60 --name=s3_m1_e1e-3 --mode=1 --eps=1e-3 --width=0.012 --out=runs_f64
python3 solver/matter/aim_three.py border --cone=cone/s3_zero14.txt --refs=refs/refs3_J60.npz --J=60 --name=s3_m1_e1e-3 --mode=1 --eps=1e-3 --dd --mid=-0.0017398629039553203 --width=3e-8 --tol=1e-22 --out=runs
```

The other runs change `--J`, `--mode`, `--eps`, `--margin` and `--aim`; each `border.json` records them.
''')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
