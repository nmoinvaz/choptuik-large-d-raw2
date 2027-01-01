#!/bin/bash
cd ~/Worktrees/choptuik-large-d/chicert/solver/rt
PY=/home/nathan/Source/venv-exb/bin/python
O=/home/nathan/Source/out-chicert/r2
for t in "$@"; do
  echo "== $t"; $PY l_cert.py table $O/$t.jsonl --groups 280 > $O/${t}_table.csv; grep -E '^(rho|largest|4 S|the product|K2)' $O/${t}_table.csv
done
