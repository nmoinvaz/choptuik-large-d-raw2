# I1326-rpi5-graphaudit: each current graph of choptuik-large-d-graphs checked against the findings and relations

Machine: rpi5-ubuntu.  Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Inputs: the main repository at df821aef2 (findings.csv to F1420, relations.csv) and
https://github.com/nmoinvaz/choptuik-large-d-graphs at cb183f0.

`graph_audit.csv` is one row per current graph: id, verdict (true, outdated, overclaims, finding missing, wrong number,
cannot tell), what is wrong, the finding or file that shows it, a proposed title and text (empty: no change) and a
proposed status. The verdicts are in `v*.py`; `audit.py` joins them and checks the ids they cite.

    sh run_audit.sh CHECKOUT GRAPHS_CLONE graph_audit.csv
    sh run_audit.sh CHECKOUT GRAPHS_CLONE /dev/null --mutate=badfinding     # exits 1
