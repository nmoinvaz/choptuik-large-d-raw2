# RESUME: I1326-s4log-dh610

State at 27 Dec 2026 00:55 UTC.

Done (rows in st/s4_points.jsonl): D 7.5 (M 73, N 148) and D 7 (M 89, N 172).
Running: D 6.6, unit s4log-w3, log logs/w3_D6.6.log, start M 73 N 172 (run_walk4.sh, aim 1e-6).
Next: D 6.3 (start M 73 N 178 or smaller so the last solve stays below 10 GB by 1.4*8*(2(M+1)(N+1))^2).
Stop: after D 6.3 (coordinator's order of 00:5x UTC: nothing below D 6.3), or 05:00 UTC.

Do not look at the rows of the piecewise solver before D 6.6 and D 6.3 are written.

Command for a point, from this folder:
    systemd-run --user --unit=NAME --collect --working-directory=$PWD ./run_walk4.sh logs/LOG D STATE,STATE,... M N
with the states of the finished points (st/*.npz, largest M, N of each D) and the seeds at D 8 and 8.5.

Table: python3 solver/inner_conv/log_colloc.py rows hp/data/points_log_s4_low.csv 4:dh610-fedora:RAW/I1326-s4log-dh610/st/s4_points.jsonl
Push: ../pushraw.sh "title" (copies this folder into raw-s4log-push, makes the index, pushes).
Branch: wip/i1326-s4-log, worktree ~/Source/choptuik-s4log.
