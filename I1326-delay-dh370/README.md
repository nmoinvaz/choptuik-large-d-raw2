# I1326-delay-dh370: the delay of the strongest gravity, three leads scored against the lag of R238

Machine: dh370-fedora (Fedora, one thread per job). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: branch wip/i1326-delay of the code repository, solver/newmath/delay_core.py, tip afd387c6f when the runs were made
(the runs used 54806989e for check, family and events, and fb8d0dbe6 for ray and iso).
Metric tables: rebuilt from I1326-shellD-dh370/tables.sh into /home/nathan/Source/out-shellD/tab (not copied here, 228 MB).

- forecast.md: written before any computation.
- delay_core.csv: the table written by the script (table,D,solution,label,name,value).
- ev/family.log, events.log, ray.log, iso.log, score.log: output of each subcommand; run_all.sh runs them; ev/run_all.log and run2.log are its logs.
- ev/controls.txt: the checks and their mutation controls with exit codes (ctl.sh); controls_first.txt is the first run, whose planted ray check failed (the tail of the ray was linear, not logarithmic).
- scratch/: the exploratory scripts (explore1 to 7, ss_cpk, prof) and their logs; not the record of the results.
