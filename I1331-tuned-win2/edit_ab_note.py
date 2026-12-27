import textwrap

p = 'notes/NEAR_SECOND.md'
s = open(p, encoding='utf-8', newline='').read()


def wrap(text, indent=''):
    return '\n'.join(textwrap.wrap(' '.join(text.split()), 120, break_long_words=False, break_on_hyphens=False,
                                   subsequent_indent=indent))


def paragraph(start, new):
    """the paragraph or list item that starts with start, replaced by new"""
    lines = s.split('\n')
    i = next(k for k, v in enumerate(lines) if v.startswith(start))
    j = i + 1
    while lines[j].strip() and not lines[j].startswith('- '):
        j += 1
    lines[i:j] = new.split('\n')
    return '\n'.join(lines)


s = paragraph('- **Step 3 is run at D = 12', wrap('''- **Step 3 is run at D = 12, not near D = 20** (sections 8 to 10). Each
    of solution 2's growing modes can be added alone (section 9). With one tuned parameter, data near solution 1 reach
    its echo. Data near solution 2 hold one echo of theirs and, at smaller time steps, then reach solution 1. That is
    not decided: at step 0.1 the error at the moving end makes other black holes near the change of label
    (section 10).''', '  '))
s = paragraph('**Data near solution 1, tuned in one parameter', wrap('''**Data near solution 1, tuned in one parameter,
    echo with its period and sit on a threshold. Which solution data near solution 2 end on is not decided.** At step
    0.3, the step of every other run here, their change of label is where the moving end stops a run. At steps 0.15 and
    0.1 the runs next to p* hold solution 2's first echo and then echo with solution 1's period, but at step 0.1 two runs
    farther off are black holes from next to the end, which fails a condition fixed before them. Numerical evidence.
    Code: `solver/matter/near_tuned.py`; numbers: `solver/matter/data/near_tuned.csv` and `I1331-tuned-win2` of
    choptuik-large-d-raw2.'''))

mark = 'Commands, from `solver/matter`, with RAW'
assert s.count(mark) == 1
result = [wrap('''**A does not pass, so it is not decided, and B was not run.** By the conditions above, step 0.15 is not
converged. What fails is condition 1: five changes of label among 84 runs. One is at p* = 0.000187404858 +- 3.4e-12, as
at step 0.15. The other four come from two runs, 5.1e-6 and 8.4e-6 above p*, among runs that halt at the end: they are
black holes because 2m/r reaches 1.00000 at 0.94 and 0.92 of the end's radius. Conditions 2 to 4 pass.'''),
          '''| Solution 2, E = 1e-5 | step 0.3 | step 0.15 | step 0.1 | h = 1/2048, step 0.15 |
| :-- | :-- | :-- | :-- | :-- |
| change of label at p | 0.000186112532 | 0.000187492966 | 0.000187404858 | not run |
| changes of label | 5, within 8e-10 | 1 of 182 runs | 5 of 84 runs | not run |
| smallest s: black hole, other side | 4.10e-4, 4.11e-4 | 2.4e-7, 2.1e-6 | 1.3e-6, 1.0e-5 | not run |
| periods after solution 2's two near 2.89 and 2.84 | 2.235, no more | 2.379, 2.391, 2.389 | 2.379, 2.391 | not run |''',
          wrap('''p* moves by 8.8e-8 from step 0.15 to 0.1, after 1.4e-6 from 0.3 to 0.15. The grid moves it more: a run
timed at h = 1/2048 and step 0.15, at p* - 1e-5, disperses where h = 1/1024 gives a black hole. That is one run, in no
batch.''')]
s = s.replace(mark, '\n\n'.join(result) + '\n\n' + mark)

old = "`--cfl=0.25`."
assert s.count(old) == 1
s = s.replace(old, old + ''' The last two runs' conditions are graded by `near_tuned.py ab --a=DIR [--b=DIR]`, or `check
--part=ab`, which exits 1 on A's condition 1 and the absent B; `--mutate=ab` misses all four of A's. The script that
made them is `ab.sh` in the raw folder.''')
lines = s.split('\n')
i = next(k for k, v in enumerate(lines) if v.startswith('`check` grades every bar and exits 1'))
j = i
while lines[j].strip():
    j += 1
lines[i:j] = wrap(' '.join(lines[i:j])).split('\n')
open(p, 'w', encoding='utf-8', newline='').write('\n'.join(lines))
