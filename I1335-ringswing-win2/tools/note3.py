p = 'D:/choptuik-ringswing/notes/RING_RESONANCES.md'
s = open(p, encoding='utf-8').read()


def sub(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)


sub('''  up to four brings the three ends within 0.33 of them.
''', '''  up to four brings the three ends within 0.33 of them.
* The extra pairs just above D = 3 are resonances too, with the whole numbers 2 (solution 2) and 3 (solution 3).
  Solution 1, Choptuik's, has one as well, with the whole number 1, below D = 3.0296. There the count n of the averaged
  ring is not enough; the rotation number of that ring under the full pulsing decides.
''')

sub('''  of this end is −0.11 s², second order gives +0.019 s², and orders 5 and 6 give −0.109 s².
''', '''  of this end is −0.11 s², second order gives +0.019 s², and orders 5 and 6 give −0.109 s².

**A further pair of solution 4, predicted below D = 3.9.** States at D 3.5 to 3.7 came later. Before any search below
D = 3.8 the prediction was pushed to the raw folder: the pair m = 1 ends at D 3.64 (the leading formula, 3.597, plus the
0.043 by which it came out low on solutions 2 and 3). On the full equations it ends at **D 3.6496** with rotation number
1, and both its rings are there at D 3.6 (`further`; a miss of −0.010). The same prediction puts the pairs m = 2 and 3
near D 3.41 and 3.22, where there are no states yet.
''')

sub('''## 9. What is not settled
''', '''## 9. The extra pairs just above D = 3

[RING_MAP.md](RING_MAP.md) section 6 has one more pair near the center for solutions 2 and 3, and for solution 1 finds
only two rings at D 3.0475. `ring_resonance.py low` takes the ring of the averaged background at each stored state,
follows it to full pulsing, and finds the ends.

| pair | whole number | ends at D | rotation number there | n − m there | δ there | end by the leading formula |
|---|---|---|---|---|---|---|
| solution 1 | 1 | 3.029643 | 1.00000 | 0.346 | 0.368 | 3.0248 (−0.0049) |
| solution 2 | 2 | 3.048226 | 2.00000 | 0.457 | 0.397 | 3.0594 (+0.0111) |
| solution 3, upper | 3 | 3.018843 | 3.00000 | SOL3_NM | SOL3_D | SOL3_LEAD |
| solution 3, lower | 3 | 3.005974 | 3.00000 | LOW_NM | LOW_D | none |

* The stable ray of each extra pair **is** the ring of the averaged background, followed to full pulsing. The pulsing
  lowers its rotation number well below n: at D 3.01 from 1.56 to 1.40, from 2.94 to 2.50 and from 3.92 to 3.26 for
  solutions 1 to 3. The pair exists while the full number is above m.
* Outside that window the ring is destroyed before the pulsing is full, at a whole rotation number.
* Solution 3's full number falls back to 3 at D 3.0060, where its pair ends downward. n does not: it rises to 4.32 at
  D 3.0026. The count with the mean of ρ⁻² does pass 3 there (3.006 at D 3.0065, 2.89 at D 3.005), but it misses the
  upper end by 0.02.
* **Solution 1's second pair.** The prediction, pushed before any search: whole number 1, an upper end between D 3.015
  and 3.030, present at D 3.005 and 3.01. The net of `ring_map.py pairs`, down to x = 0.005, finds both rays at every
  state from D 3.00175 to 3.028 and neither at D 3.0475 (`ring_resonance_low_search.csv`). The unstable one has rotation
  number 1. At D 3.00085 and below it finds the stable ray only, so the lower end of this pair is not known.
* n is above 1 for solution 1 at D 3.0475 (1.24) without a second pair there. "n above the whole number" is not the rule;
  n − m above δ comes within 0.011 in D of the ends for solutions 1 and 2, and only SOL3_ERR for solution 3.
* The drive moves these predicted ends by far more than the pairs' widths allow to ignore: without δ the ends would be
  several hundredths of D higher.

## 10. What is not settled
''')

sub('''* Further pairs of solution 4 below D 3.8, for which no states existed.''', '''* The further pairs m = 2 and 3 of solution 4, for which no states existed below D 3.5.
* The lower end of solution 1's second pair, and whether a pair of whole number 2 exists for it near D = 3.''')
sub('## 10. Commands', '## 11. Commands')
sub('''`STATES4` those of solution 4 (`I1326-low4-mm5` and `I1326-s4modes-mm5`),
and `BG`, `BG4` two empty directories.''' if '`STATES4` those of solution 4 (`I1326-low4-mm5` and `I1326-s4modes-mm5`),\nand `BG`, `BG4` two empty directories.' in s else 'and `BG`, `BG4` two empty directories.',
    '''`STATES4` those of solution 4 (`I1326-low4-mm5` and `I1326-s4modes-mm5`),
and `BG`, `BG4` two empty directories. `STATESLOW` are the states near D = 3: solution 1 from `I1328-rt-low-grids` and
`I1335-hidring-macm3`, solution 2 from `I1335-hidring-macm3` and `I1335-lightpage`, solution 3 from
`I1326-lowd-mm5/rt/rtwalk` of the first raw-data repository, named `sK_D.rts`; `STATES4LOW` adds `I1326-s4low-win2` to
`STATES4`.''' if '`STATES4` those of solution 4 (`I1326-low4-mm5` and `I1326-s4modes-mm5`),\nand `BG`, `BG4` two empty directories.' in s else
    '''and `BG`, `BG4` two empty directories. `STATESLOW` are the states near D = 3 (solution 1 from `I1328-rt-low-grids` and
`I1335-hidring-macm3`, solution 2 from `I1335-hidring-macm3` and `I1335-lightpage`, solution 3 from
`I1326-lowd-mm5/rt/rtwalk` of the first raw-data repository, named `sK_D.rts`), `STATES4LOW` adds `I1326-s4low-win2` to
`STATES4`, and `BGLOW`, `BG4LOW` are empty directories for them.''')
sub('''| `python3 solver/newmath/plot_ring_resonance.py --check` |''', '''| `python3 $S sample STATESLOW/*.rts --bg=BGLOW` | | 0 |
| `python3 solver/newmath/ring_map.py pairs BGLOW/s1_*.npz --solution=1 --xmin=0.005 --nx=56 --csv=ring_resonance_low_search.csv` | ring_resonance_low_search.csv | 0 |
| `python3 $S low --bg=BGLOW --search=solver/newmath/ring_resonance_low_search.csv --out=ring_resonance_low.csv --ends_out=ring_resonance_low_ends.csv` | ring_resonance_low.csv, ring_resonance_low_ends.csv | 0; `--mutate=whole` 1 |
| `python3 $S sample STATES4LOW/*.rts --bg=BG4LOW` | | 0 |
| `python3 $S further --k=4 --m=1 --start=3.87 --D=3.6 --bg=BG4LOW --out=ring_resonance_further.csv` | ring_resonance_further.csv | 0; `--mutate=whole` 1 |
| `python3 solver/newmath/plot_ring_resonance.py --check` |''')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
