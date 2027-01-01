# I1326-rpi5-checks: logs of running every check command that the notes, docstrings and workflows name

Machine: rpi5-ubuntu (aarch64, 4 cores, 8 GB)
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: branch `wip/i1326-checks` of choptuik-large-d. The run used the tree at d2b6b6d6b, before the fixes on that
branch; `fix/` and `reruns/` are later runs.

    python3 check_commands.py run --trees=A,B --logs=run
    python3 check_commands.py record --trees=A,B --logs=run     # writes data/check_commands.csv
    python3 triage.py run/results.jsonl                         # triage.tsv and counts.txt
    python3 build_report.py                                     # REPORT.md

`run/NNNN.log` is the output of one command and `run/results.jsonl` names each. `reruns.sh` ran the documented full
forms; `reruns/results.tsv` names them. `forecast.md` holds the forecasts and their scores.
