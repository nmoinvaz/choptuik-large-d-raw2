#!/bin/bash
# edges of every set under the three plateau gates, to the repo's CSV
cd /home/nathan/Source/out-nulledge
PY=/home/nathan/Source/venv-1326k/bin/python
S=/home/nathan/Worktrees/choptuik-large-d/nulledge/solver/matter/near_null_edge.py
OUT=/home/nathan/Worktrees/choptuik-large-d/nulledge/solver/matter/data/near_null_edges.csv
$PY $S table $OUT r1/s1c1_N*_*.jsonl r2/s1c1_N1280_tune.jsonl r4/FIXED_a_*.jsonl r4/FIXED_s1_a_1_0.1_*.jsonl \
  r4/s2a0_N320_*.jsonl r4/s2a0_N640_scan.jsonl r4/s2a0_N640_tune?.jsonl r4/s2a1_N*_scan*.jsonl r4/s2b1_N320_scan_partial.jsonl \
  r4/s2b0_N*_scan.jsonl r4/s2b0_N*_fine.jsonl r4/s2b0_N*_tiny*.jsonl r4/s2b0_N*_tuneb.jsonl r4/s1b1_N*_tiny.jsonl r4/s1b1_N*_tune*.jsonl
