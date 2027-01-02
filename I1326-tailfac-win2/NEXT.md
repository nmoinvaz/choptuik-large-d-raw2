# tailfac: what runs and what comes next (#1326)

## What runs

`queue.py`, started detached through WMI, so it outlives the session that started it. It makes the held states still
wanted at omega 11.4376 (alpha^2 0.85 to 0.91), 12 (0.85 to 0.91) and 12.4 (0.8 to 0.91), M 21, then a second J at
11.4376.

- Log: `queue.log` here. Each job's log, readings and state are in `q/w<omega>_a<alpha^2>_J<J>/`.
- State: `venv/Scripts/python.exe queue.py --list` prints each job as done, failed, ready or waiting.
- Start again (safe at any time, finished states are kept): from PowerShell
  `Invoke-CimMethod Win32_Process -MethodName Create -Arguments @{CommandLine='conhost.exe --headless cmd.exe /c C:\Users\nathan\Source\out-tailfac\queue.cmd'}`
  First check that no `queue.py` runs already. Remove a job's `FAILED` file to have it tried again.
- Stop: make a file `STOP` here; running solves finish, no new one starts.
- Stop rules: no job starts after 2027-01-02 10:00 UTC; a job is ended after 4 h; a solve the ladder cannot finish
  ends its job; a state whose `|Y_(0,1)/Y_(0,0)|` differs from its source's by more than 20% is set aside as `.wrong`.
- The code is `D:/Worktrees/choptuik-large-d/tailfac` (branch `wip/i1326-tailfac`). Keep the worktree while it runs.

Four rounds started by hand (`r39`, `r40`, `r43`, `r44`) should end by about 07:00 UTC; the driver redoes what they
leave out.

## How to read the result

    sh push.sh "what was added"                 states, readings, logs and states.csv to raw2
    sh retable.sh                               data/tailfac.csv and data/tailfac_series.csv in the worktree

`retable.sh` takes the rounds it names and `q/*/read_*.csv`. A reading at the top power swings with
period pi/omega in ln S: quote the fitted value of the table, not a log line.

## What is void

- `r1`, `r2` readings (wrong formula).
- `r28` states at omega 11.4376, and `r38` at alpha^2 0.85: a large step in alpha^2 landed on another family
  (first-harmonic ratio 0.14 against 0.10). Not copied to raw2.

## What comes next

1. Push the new states to raw2 after each omega (`push.sh`).
2. Rebuild the table, run `tailfac.py balance` (periods of solutions 45 and 60 use omega 11.4376 to 12.4), commit the
   CSVs.
3. Finish `notes/TAILFAC.md`, the report and the repository checks (`wrap_prose.py --since origin/main`,
   `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check`, `check_csv_makers.py`,
   `solver/proof/check_la_sites.py`).
