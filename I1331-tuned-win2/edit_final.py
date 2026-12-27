import textwrap

p = 'notes/NEAR_SECOND.md'
s = open(p, encoding='utf-8', newline='').read()


def swap(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)


def paragraph(start, new):
    """the paragraph or list item that starts with start, replaced by new"""
    lines = s.split('\n')
    i = next(k for k, v in enumerate(lines) if v.startswith(start))
    j = i + 1
    while lines[j].strip() and not lines[j].startswith('- '):
        j += 1
    lines[i:j] = new.split('\n')
    return '\n'.join(lines)


def wrap(text, indent=''):
    return '\n'.join(textwrap.wrap(' '.join(text.split()), 120, break_long_words=False, break_on_hyphens=False,
                                   subsequent_indent=indent))


s = paragraph('- **Step 3 is run at D = 12', wrap('''- **Step 3 is run at D = 12, not near D = 20** (sections 8 to 10). Each
    of solution 2's growing modes can be added alone (section 9). With one tuned parameter, data near solution 1 reach
    its echo. Data near solution 2 hold one echo of theirs, and whether they then reach solution 1 depends on the time
    step, so it is not decided (section 10).''', '  '))
s = paragraph('**Data near solution 1, tuned in one parameter', wrap('''**Data near solution 1, tuned in one parameter,
    echo with its period and sit on a threshold. Which solution data near solution 2 end on is not decided: it depends on
    the time step.** At step 0.3, the step of every other run here, their change of label is where the moving end stops a
    run, and it is no threshold. At step 0.15 it is a threshold, and the runs at it hold solution 2's first echo and then
    echo with solution 1's period. Numerical evidence. Code: `solver/matter/near_tuned.py`; numbers:
    `solver/matter/data/near_tuned.csv` and `I1331-tuned-win2` of choptuik-large-d-raw2.'''))

a = s.index('**The result: the two steps disagree')
b = s.index('Commands, from `solver/matter`, with RAW')
result = [wrap('''**The result: the two steps disagree, so it is not decided.** Solution 1's control at step 0.15 is a
threshold with one change of label, at p* = -0.0090689344, 7.5e-6 from step 0.3. s falls 69- and 44-fold towards it, and
the five full echoes are within 0.07 % of 2.389189.'''),
          '''| Solution 2, E = 1e-5, h = 1/1024 | step 0.3 | step 0.15 |
| :-- | :-- | :-- |
| change of label at p | 0.000186112532 | 0.000187492966 |
| changes of label | 5, within 8e-10 | 1, among 182 runs |
| smallest s of the two runs next to p*: black hole, other | 4.10e-4, 4.11e-4 | 2.4e-7, 2.1e-6 |
| largest deep 2m/r of the two | 0.500, 0.4996 | 0.504, 0.077 |
| what the other side does | halted at the end | disperses |
| the committed rule | not a threshold | threshold: s falls 104- and 81-fold |''',
          wrap('''Of the rules set at 04:32, one change within 1e-5 of the old p* passes; s within 20 % of 4.10e-4 and
2m/r without a jump fail. The changed rule of 04:34, which does not rule, fails too: the two verdicts differ. So the
sentence "in runs whose domain ends at 1.15 there is no threshold at this change of label" is true at step 0.3 only, and
is not the result.'''),
          wrap('''At step 0.15 the 103 p of the step 0.3 runs change label once. 13 runs were then added on the
dispersing side, which the move of p* had left with two runs near p*, and the bisection was carried to 2e-13. The runs at
p = 0.00018611 to 0.00018692 that are no deep collapse at step 0.3, halted at the end with the bump at 2m/r = 0.50 to
0.42, are black holes at step 0.15: their bump goes on to 0.5. So the change of label at step 0.3 was where the error at
the end stopped a run before its collapse finished.'''),
          wrap('''**At step 0.15 the data near solution 2 reach solution 1.** The two runs next to p* share ten zeros.
The distances are those of the black hole run:'''),
          '''| zero | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: |
| period from it | 2.895 | 2.842 | 2.207 | 2.302 | 2.425 | 2.379 | 2.391 | 2.389 |
| distance to solution 1 | 0.030 | 0.031 | 0.033 | 0.110 | 0.010 | 0.001 | 0.000 | 0.000 |
| distance to solution 2 | 0.000 | 0.001 | 0.006 | 0.092 | 0.091 | 0.095 | 0.092 | 0.093 |''',
          wrap('''The first echo is within 0.25 % of solution 2's period, and two later ones, from zeros 6 and 8, are
within 0.41 % of solution 1's at a distance of at most 0.0012 from it. So the pass conditions of this test, in the words
that set them, are met at step 0.15, and `check --part=step` grades that. The older bar, used at step 0.3, first asks for
the distance to solution 2 to pass 0.1. Runs on solution 1 are only 0.089 to 0.096 from solution 2, as its own control
shows, so a run that reaches solution 1 need not meet that mark. The bar is left as it was written.'''),
          wrap('''The fields next to the end move by 1e-2 to 1e-1 with the time step from t = 0.602 on. Only two steps
and one grid were tried on solution 2, p* moves by 1.4e-6 between them, and a third step, which would tell whether 0.15
is converged, was not run. So whether solution 2 can be reached in a collapse stays open.''')]
s = s[:a] + '\n\n'.join(result) + '\n\n' + s[b:]

swap('python3 near_tuned.py table RAW --out=data/near_tuned.csv\n',
     '''python3 near_tuned.py bisect --data=base.npz --lo=-0.02 --hi=0 --cfl=0.15 --dir=RAW/bis/s1_K512_a_cfl0.15
python3 near_tuned.py scan --data=base.npz --like=RAW/bis/s2_K1024_a_E1e-5 --E=1e-5 --cfl=0.15 --dir=RAW/bis/s2_K1024_a_E1e-5_cfl0.15
python3 near_tuned.py table RAW --out=data/near_tuned.csv
''')
swap('python3 near_tuned.py check --part=control\n', '''python3 near_tuned.py check --part=control
python3 near_tuned.py check --part=step
''')
s = paragraph('`check` grades every bar and exits 1', wrap('''`check` grades every bar and exits 1: solution 2's are
missed. `--part=control` leaves out solution 2's tuned runs and passes; `--mutate=two`, `stretch`, `off`, `label`,
`target`, `race`, `shallow`, `second` and `rounding` each make it exit 1. `--part=step` is the test at step 0.15 alone: it
misses the bars on s and on 2m/r, and `--mutate=step` misses all seven. The mended ends are the `run` line with
`--x0=1.00` and one of `--speed=1.10`, `--margin=32` or `--fill`, the floor with `--chunk=8`, and the other steps with
`--cfl=0.25`.'''))
open(p, 'w', encoding='utf-8', newline='').write(s)
