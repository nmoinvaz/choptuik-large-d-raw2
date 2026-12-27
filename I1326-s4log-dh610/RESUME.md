# RESUME: I1326-s4log-dh610

State at 27 Dec 2026 01:56 UTC: stopped by the coordinator. Nothing runs.

Done: rows D 7.5 (M 73, N 148) and D 7 (M 89, N 172) in st/s4_points.jsonl; D 6.6 check value (M 81, N 184, M step
-1.4e-6, no row). See REPORT.md and check_values.txt.

Not done: D 6.6 M 89 and below. D 6.3 and lower belong to the solver in pieces.

To restart a point, from this folder (one solve at a time, each below 10 GB by 1.4*8*(2(M+1)(N+1))^2 bytes while the
coordinator's large job runs):
    systemd-run --user --unit=NAME --collect --working-directory=$PWD ./run_walk4.sh logs/LOG D STATE,STATE,... M N
with the largest states of the finished D and the seeds at D 8 and 8.5.

Table: python3 solver/inner_conv/log_colloc.py rows hp/data/points_log_s4_low.csv 4:dh610-fedora:RAW/I1326-s4log-dh610/st/s4_points.jsonl
Push: ../pushraw.sh "title".  Branch: wip/i1326-s4-log (worktree ~/Source/choptuik-s4log).
