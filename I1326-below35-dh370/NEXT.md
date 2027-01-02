# NEXT: below35 (dh370-fedora), written 2027-01-02 06:05 UTC

Running now: nothing. Every solve finished; no job is detached.
Results: results.csv (collect.sh makes it from logs/s*_G*.log), forecast.md, REPORT.md. Raw: choptuik-large-d-raw2 folder I1326-below35-dh370. Branch wip/i1326-below35.
Read a result: the last `SOLVED D .. period P file T s` line of logs/<name>.log; its `it` lines are the Newton steps (residual before, after).
Binary: out-below35/flow_period_new (built from the branch; `flow_period` there is old and has no resid).

Restart a solve (detached, 2 threads, stop rule is its own it=10 cap and the floor rule of the program):
  cd /home/nathan/Source/out-below35; setsid nohup ./solve.sh NAME 2 sol/IN.txt n0=.. nn=.. nf=.. k=.. it=10 d=D > /dev/null 2>&1 < /dev/null &
Continue the solution 4 walk below 3.3: predict from the last four states (walk4.sh/walk5.sh do it, list in sol/walk_s4.list), at step 0.0125 with nodes 0.0125-0.05 apart; check the start with lanes.sh first (residual under 0.3 before a solve).

Comes next: solution 4 at D 3.45 and 3.4 on n0 32 (G3: n0=32 nn=30 nf=22 k=60) from the G2 states sol/s4_3.45_G2.txt, sol/s4_3.4_G2.txt; then add rows to flow_period.csv (needs --keep from wip/i1326-five_max e7d33e938);
solution 5 at D 3.45 is not settled (spread 7.8e-8 over n0 20/32/40; n0 26 off by 6.6e-7).

## Moved starts of solution 5 (started 2027-01-02 06:05 UTC, task from t5)
Running, detached (setsid): `moved.sh up` and `moved.sh dn` (one process each, 2 threads, 21600 CPU s cap per solve = 3 h wall), and `accept.sh`.
- each lane solves s5 at D 3.4 on G1 (logs/s5_3.4_G1_up|dn.log, sol/ same name), then D 3.45 on n0 32 nn 30 nf 22 k 60 (s5_3.45_G3_up|dn), from the converged
  state with h moved by +0.02 / -0.02 (period +-0.04). A finished solve (SOLVED in its log and a sol file) is not redone: rerun `setsid nohup ./moved.sh up ...`.
- progress: `grep '  it ' logs/s5_3.4_G1_up.log | tail`; finished lines in logs/done.txt (`<name> rc=<code> <time>`).
- `accept.sh` waits for the four `rc=` lines (wait-arriba on logs/done.txt), then runs collect.sh, `flow_period.py table` over this folder into
  accepted_rows.txt (from the below35 worktree; it prints the accepted rows and exits 0, without --write it changes no csv), then the same over symlinked
  logs with n0 >= 32 into accepted_rows_n0ge32.txt, then stage_raw.sh (push to raw2) and writes `accept done` to logs/done.txt. If it died, run it again.
- read the result: a D is accepted when its line in accepted_rows.txt is a row of key=value, and not "not accepted yet". To put the rows in flow_period.csv run
  the table with `write` (and the --keep of wip/i1326-five_max, e7d33e938, which this branch lacks): that is t5's step.

## Moved starts: finished 2027-01-02 07:51 UTC, table run 12:01 UTC: accepted_rows.txt and accepted_rows_n0ge32.txt hold the rows (both D of solution 5 accepted; errors, the G3 start dependence of 7e-8 and the pole strengths outside 1 +- 0.03 are in REPORT.md). Nothing is running. accept.sh no longer waits (its wait-arriba saw only new lines); raw pushed to raw2, I1326-below35-dh370.
