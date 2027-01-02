# top150: what to do with the result

The solve of 150 straight from 100, 110, 125 failed at its second step (failed150/: fields 5.5e73, too large for the 4
integer words).  The test of three states on the solved 125 (90, 100, 110) failed the
gate too: center 2.1e-3.  137 from 80, 90, 100, 110, 125 took one Newton step (center 5.9e-4) and then overflowed 4 and 5 integer words
(run/x137_first_runs.log).  chain.sh now goes on from that iterate in 8,7 words.  If that fails too it moves the files
to failed137/ and goes over 130: 130 from 80..125, 137 from 90..130, 150 from 100..137.  J = order + 80 in all.

The first step's center does not measure the start: at 125 the first step moved omega by 4e-6 while its start was off
by 1.3e-4, and it took 17 steps.  Starts of 137 from different five states agree to 1e-4 (spread.py).

1. Compare omega with the dated forecasts: forecast.md here, and t5's own.
2. The result for n (137, then 150) is omega on line 2 of up/nN_M113.txt.  The steps to M 113 (nN_M113 less nN_M105)
   and to J + 20 (nN_Jup less nN_M105) are its errors in M and J.  chain.log has "solution N done ..., high exit 0" when
   all tests pass (number by the turns of the phase within 0.1, step in M below 1e-5, step in J below 1e-6).
3. Add the rows of src/solver/inner_conv/data/ladder_inf_high.csv for 137 and 150 to the file of that name on
   wip/i1326-top150 (keep the rows of 110 and 125), and a line to notes/LADDER_LAW.md under "Solutions above 100".
4. If the chain stopped: read chain.log, test125/x125.txt.log and up/*.log.  To go on: `nohup ./chain.sh >> chain.log
   2>&1 < /dev/null &`.  A finished stage is skipped, a stopped solve goes on from up/*.part.it.  A Newton step that
   grows from one step to the next after the third is divergence: do not rerun it unchanged.

Code: src/ is solver/inner_conv of commit bfe9cdbf7 (branch wip/i1326-k500: main's ladder plus the iterate saved after
each step, not merged).  bin/ladder sha256 1ca33ed2f792...; 8 threads at nice 10.
Words 8,7 for the solves (150 takes 8,6 if 137's peak says 8,7 would pass 14 GB), 8,5 for the checks.
