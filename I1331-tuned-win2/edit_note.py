p = 'notes/NEAR_SECOND.md'
s = open(p, encoding='utf-8', newline='').read()
mark = 'Commands, from `solver/matter`, with RAW'
assert s.count(mark) == 1
text = '''**The result: the two steps disagree, so it is not decided.** Solution 1's control at step 0.15 is a threshold with one
change of label, at p* = -0.0090689344, 7.5e-6 from step 0.3. s falls 69- and 44-fold towards it, and the five full
echoes are within 0.07 % of 2.389189.

| Solution 2, E = 1e-5, h = 1/1024 | step 0.3 | step 0.15 |
| :-- | :-- | :-- |
| change of label at p | 0.000186112532 | 0.000187494 |
| changes of label | 5, within 8e-10 | 1 |
| smallest s next to p*: black hole side, other side | 4.10e-4, 4.11e-4 | 1.9e-5, 1.9e-4 |
| largest deep 2m/r of the two runs next to p* | 0.500, 0.4996 | 0.500, 0.077 |
| what the other side does | halted at the end | disperses |
| the committed rule | not a threshold | threshold: s falls 80- and 13.5-fold |

Of the rules set at 04:32, one change within 1e-5 of the old p* passes; s within 20 % of 4.10e-4 and 2m/r without a jump
fail. The changed rule of 04:34, which does not rule, fails too: the two verdicts differ. So the sentence "in runs whose
domain ends at 1.15 there is no threshold at this change of label" is true at step 0.3 only, and is not the result.

At step 0.15 the 103 p of the step 0.3 runs change label once. 13 runs were then added on the dispersing side, which the
move of p* had left with two runs near p*. The runs at p = 0.00018611 to 0.00018692 that are no deep collapse at step
0.3, halted at the end with the bump at 2m/r = 0.48 to 0.42, are black holes at step 0.15: their bump goes on to 0.5. So
the change of label at step 0.3 was where the error at the end stopped a run before its collapse finished.

The fields next to the end move by 1e-2 to 1e-1 with the time step from t = 0.602 on, two steps and one grid were tried
on solution 2, and solution 1's p* itself moves by 7.5e-6 between them. Whether solution 2 can be reached in a collapse
stays open.

'''
s = s.replace(mark, text + mark)
open(p, 'w', encoding='utf-8', newline='').write(s)
