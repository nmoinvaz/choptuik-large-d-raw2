# tailfac: what runs and what comes next (#1326)

## What runs

Nothing since 2027-01-02 10:17 UTC: the walk reached 0.91 and ended. The rest of this section says how to start it.

`walk.py`, started detached through WMI, so it outlives the session that started it. It walks held states up in alpha^2
in small predicted steps at M 29: omega 11.4376 (J 420 and 460) and omega 12 (J 360 and 420), to 0.91.

- Log: `walk.log` here. Each line's states, readings and log are in `w<omega>_J<J>_M29/`.
- State: `venv/Scripts/python.exe walk.py --list` prints the highest good state of each line.
- Start again (safe at any time, finished states are kept): from PowerShell
  `Invoke-CimMethod Win32_Process -MethodName Create -Arguments @{CommandLine='conhost.exe --headless cmd.exe /c C:\Users\nathan\Source\out-tailfac\walk.cmd'}`
  First check that no `walk.py` runs already.
- Stop: make a file `STOP` here; running solves finish, no new one starts.
- Stop rules: a state off the family curve (`walk.py` TOL, PHASE) or a solve the ladder cannot finish halves the step;
  a line ends when the step falls below 0.002; a step is ended after 2 h; none starts after 2027-01-02 10:00 UTC.
- The code is `D:/Worktrees/choptuik-large-d/tailfac` (branch `wip/i1326-tailfac`). Keep the worktree while it runs.

## How to read the result

    sh retable.sh                               family check and data/tailfac*.csv in the worktree
    sh push.sh "what was added"                 states, readings, logs and states.csv to raw2 (after retable.sh)

`states.csv` lists the states on the family; `states_off_family.csv` lists the wrong roots. A reading at the top power
swings with period pi/omega in ln S: quote the fitted value of `data/tailfac.csv`, not a log line.

## What is void

- `r1`, `r2` readings (wrong formula).
- The states in `states_off_family.csv` (other roots), `queue.py` (long steps, which land on them) and `void/`.
- omega 9.996 at alpha^2 0.91: J 340 and J 360 differ by 1.1 in ln; no value.
- M 21 at omega 12, alpha^2 0.83 and above: it is too few harmonics there.

## What comes next

1. When a line has new good states: `retable.sh`, then from `solver/inner_conv` `tailfac.py balance --md=...`
   (solutions 45 and 60, at alpha^2 0.93, are carried past the table in shape).
2. Commit the CSVs, update `notes/TAILFAC.md`, push to raw2.
