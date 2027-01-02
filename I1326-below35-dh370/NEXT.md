# NEXT: below35 (dh370-fedora), written 2027-01-02 06:05 UTC

Running now: nothing. Every solve finished; no job is detached.
Results: results.csv (collect.sh makes it from logs/s*_G*.log), forecast.md, REPORT.md. Raw: choptuik-large-d-raw2 folder I1326-below35-dh370. Branch wip/i1326-below35.
Read a result: the last `SOLVED D .. period P file T s` line of logs/<name>.log; its `it` lines are the Newton steps (residual before, after).
Binary: out-below35/flow_period_new (built from the branch; `flow_period` there is old and has no resid).

Restart a solve (detached, 2 threads, stop rule is its own it=10 cap and the floor rule of the program):
  cd /home/nathan/Source/out-below35; setsid nohup ./solve.sh NAME 2 sol/IN.txt n0=.. nn=.. nf=.. k=.. it=10 d=D > /dev/null 2>&1 < /dev/null &
Continue the solution 4 walk below 3.3: predict from the last four states (walk4.sh/walk5.sh do it, list in sol/walk_s4.list), at step 0.0125 with nodes 0.0125-0.05 apart; check the start with lanes.sh first (residual under 0.3 before a solve).

Comes next: solution 4 at D 3.45 and 3.4 on n0 32 (G3: n0=32 nn=30 nf=22 k=60) from the G2 states sol/s4_3.45_G2.txt, sol/s4_3.4_G2.txt; then add rows to flow_period.csv (needs --keep from wip/i1326-five_max e7d33e938);
solution 5 at D 3.45 is not settled (spread 7.8e-9 over n0 20/32/40; n0 26 off by 6.6e-7).
