# top150: what to do with the result

The solve of 150 straight from 100, 110, 125 failed at its second step (failed150/: fields 5.5e73, too large for the 4
integer words).  The test of three states on the solved 125 (90, 100, 110) failed the
gate too: center 2.1e-3.  chain.sh now solves 137 from 80, 90, 100, 110, 125, then 150 from 90, 100, 110, 125, 137:
five states, as 110 and 125 were solved (center 8.0e-5, 8.8e-5).
Both take J = order + 80 (1155 and about 1251): ln|g| about 95.  The bare rule is far too low here: the stored J
steps follow |step in Delta| = e^(c - ln|g|) with c = 41 at 110 and 52 at 125 (data/ladder_inf_high.csv).

1. Compare omega with the dated forecasts: forecast.md here, and t5's own.
2. The result for n (137, then 150) is omega on line 2 of up/nN_M113.txt.  The steps to M 113 (nN_M113 less nN_M105)
   and to J + 20 (nN_Jup less nN_M105) are its errors in M and J.  chain.log has "solution N done ..., high exit 0" when
   all tests pass (number by the turns of the phase within 0.1, step in M below 1e-5, step in J below 1e-6).
3. Add the rows of src/solver/inner_conv/data/ladder_inf_high.csv for 137 and 150 to the file of that name on
   wip/i1326-top150 (keep the rows of 110 and 125), and a line to notes/LADDER_LAW.md under "Solutions above 100".
4. If the chain stopped: read chain.log, test125/x125.txt.log and up/*.log.  To go on: `nohup ./chain.sh >> chain.log
   2>&1 < /dev/null &`.  A finished stage is skipped, a stopped solve goes on from up/*.part.it.  A Newton step that
   grows from one step to the next after the third is divergence: do not rerun it unchanged.

Three states against five: the errors of omega and A at the start do not tell them apart, the first center step does.
|R| does not either: the failed start of 150 had 1.78e4, below 125's 1.94e4.

Code: src/ is solver/inner_conv of commit bfe9cdbf7 (branch wip/i1326-k500: main's ladder plus the iterate saved after
each step, not merged).  bin/ladder sha256 1ca33ed2f792...; words 8,4; 8 threads at nice 10.
150 takes 8,5 words if the largest fields of 110, 125, 137 trend to 1e65 or more at 150 (4 integer words hold 1e73.4).
