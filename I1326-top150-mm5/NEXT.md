# top150: what to do with the result

1. Compare omega with the dated forecasts: forecast.md here, and t5's own.
2. The result is omega on line 2 of up/n150_M113.txt.  The steps to M 113 (n150_M113 less n150_M105) and to J + 40
   (n150_Jup less n150_M105) are its errors in M and J.  chain.log ends with the row and "high exit 0" when all three
   tests pass (number 150 by the turns of the phase, step in M below 1e-5, step in J below 1e-6).
3. Add the row of src/solver/inner_conv/data/ladder_inf_high.csv to the file of that name on wip/i1326-top150, and a
   line to notes/LADDER_LAW.md under "Solutions above 100".
4. If the chain stopped: read chain.log and up/*.log, then `nohup ./chain.sh >> chain.log 2>&1 < /dev/null &`.
   A finished stage is skipped, a stopped solve goes on from up/*.part.it.  A Newton step that grows from one step to
   the next after the third is divergence: do not rerun it unchanged.

Code: src/ is solver/inner_conv of commit bfe9cdbf7 (branch wip/i1326-k500: main's ladder plus the iterate saved after
each step, not merged).  bin/ladder sha256 1ca33ed2f792...; words 8,4; 8 threads at nice 10.
