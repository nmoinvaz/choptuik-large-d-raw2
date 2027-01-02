# top150: what runs, where to look, what comes next

```
solved              walk.sh                                          then
80 90 100 110 125 ──▶ 130 ──▶ 137 ──▶ checks 137 ──▶ 150 ──▶ checks 150 ──▶ checks 130
                     each solve: from the five solved states below it, J = order + 80
                     a solve fails  ──▶ same n with J = order + n - 25  ──▶ half the step in n
```

## What runs

- `walk.sh` in this folder, detached (nohup, no terminal), 8 threads at nice 10, peak 11 to 14 GB.  It needs nobody.
  The machine's system sleep is off.  (`chain.sh` was the runner until the switch; it stopped at the first failure.)
- Log: `chain.log`.  The solver's own lines of the running solve: `up/x<n>.txt.log`, one line per Newton step.
- A checkpoint after every Newton step: `up/x<n>.txt.part.it`.  Each finished stage goes to raw2, folder
  I1326-top150-mm5.
- Estimates, not measured: omega(130) about 13:00 UTC on 2 January, omega(137) about 19:00, checks of 137 by 04:00 on
  the 3rd, omega(150) about noon on the 3rd, checks of 150 by midnight.  A failed solve costs 1 to 2 hours more.

## Stop rule

- One solve: tolerance 1e-20, at most 24 Newton steps, or an overflow of the fixed point.
- A failed solve moves to `failed/<n>_from_<m>_more<J - order>/` and is not repeated.
- The walk ends at "## chain done", or at "## chain stopped: ..." when a step in n below 4 fails with both J, when a
  solver ends without a verdict (killed, out of memory), or when a new solve would start after 2027-01-06 12:00 UTC.
- To stop it by hand: end walk.sh first, then its python, time and ladder processes.
- To restart: `cd /Users/nathan/Source/out-top150 && nohup ./walk.sh >> chain.log 2>&1 < /dev/null &`.
  Solved states are skipped and a stopped solve goes on from its last step.  Check first that it is not running.
  No `nice` here: ladder_climb.py starts the solver at nice +10.  In zsh run `setopt nobgnice` first.

## How to read the result

- omega of solution n is line 2 of `up/n<n>_M105.txt` (first) and `up/n<n>_M113.txt` (the result).
- Errors: the step in M (`_M113` less `_M105`) and the step in J (`_Jup` less `_M105`).
- `chain.log` has "solution n done ..., high exit 0" when all tests pass: number by the turns of the phase within 0.1 of
  n, step in M below 1e-5, step in J below 1e-6.

## What comes next

1. Compare omega with the dated forecasts: `forecast.md` here, and the one held back for after the result.
2. Add the rows of `src/solver/inner_conv/data/ladder_inf_high.csv` (130, 137, 150) to the file of that name on
   wip/i1326-top150, keeping the rows of 110 and 125.
3. Add a line to notes/LADDER_LAW.md under "Solutions above 100".

## What failed so far

| solve | start | J - order | outcome |
|---|---|---|---|
| 150 | 100, 110, 125 | 0 | second step too large for 4 integer words |
| 125 (test) | 90, 100, 110 | 0 | center of the first step 2.1e-3, not run further |
| 137 | 80, 90, 100, 110, 125 | 80 | second step too large for 4, 5 and 7 integer words: a diverging step, not a word limit |

The first step's center does not measure the start: at 125 the first step moved omega by 4e-6 while its start was off
by 1.3e-4, and it took 17 steps.  Starts of 137 from different five states agree to 1e-4 (`spread.py`).

Code: `src/` is solver/inner_conv of commit bfe9cdbf7 (branch wip/i1326-k500: main's ladder plus the iterate saved
after each step, not merged).  `bin/ladder` sha256 1ca33ed2f792...  walk.sh uses 8 fraction and 5 integer words.
