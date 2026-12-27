# I1326-s4log-dh610: solution 4 below D 7 by collocation in a logarithmic radius (log_colloc.py)

Machine: dh610-fedora (3 threads, nice 8, ulimit -v 24000000 until the other job on it ends).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: choptuik-large-d branch wip/i1326-s4-log (from f1d087a73), solver/inner_conv/log_colloc.py, unchanged.

- seeds/: the new solver's states at D 8.5 and 8 (map n1, uend 1.3), as given. The states at D 7.5 and 7 stay in ~/Source/in-s4log and are not copied.
- st/: states, solve records (X.jsonl) and point records (X_points.jsonl) of this run.
- forecast.md: written before the runs.
- logs/: one log per command.
- REPORT.md, check_values.txt, RESUME.md: results, the numbers they quote, how to go on.

Run note: the first walk (D 7.5, logs/w1_D7.5.log) was started twice by mistake, from 23:00 and 23:01 UTC, and both
wrote the same files until the second was stopped at 23:26 UTC. The seconds of its solves (6 threads on this machine
instead of 3) and the duplicate lines of st/s4.jsonl come from that. The states are the same solves.
