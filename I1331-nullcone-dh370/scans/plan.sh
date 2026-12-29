#!/bin/bash
# scored scans; two streams of 3 processes each
export PYTHONPATH=/home/nathan/Worktrees/choptuik-large-d/nullcone/solver/matter OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=$HOME/Source/venv-1326k/bin/python
O=$HOME/Source/out-nullcone/test
sc() { nice -n 10 $PY -m near_null scan "$1" "$2" "$3" "$4" "$5" "$O/$6" 3 >> "$O/$6.log" 2>&1; }
streamA() {
  sc s2:a:1 320 -0.06 0.06 25 s2a1_N320_fine.jsonl
  sc s2:a:1 320 -2 2 21 s2a1_N320_wide.jsonl
  sc s2:a:2 320 -0.06 0.06 25 s2a2_N320_fine.jsonl
  sc s2:a:2 320 -2 2 21 s2a2_N320_wide.jsonl
  sc s2:b:1 320 -0.2 0.2 41 s2b1_N320_fine.jsonl
  sc s2:b:2 320 -0.2 0.2 41 s2b2_N320_fine.jsonl
  sc s2:b:1 320 -3 3 21 s2b1_N320_wide.jsonl
  sc s2:b:2 320 -3 3 21 s2b2_N320_wide.jsonl
  sc s1:a:1 320 -1.5 1.5 31 s1a1_N320_scan.jsonl
  sc s1:a:2 320 -1.5 1.5 31 s1a2_N320_scan.jsonl
  sc s1:b:1 320 -1.5 1.5 31 s1b1_N320_scan.jsonl
  sc s1:b:2 320 -1.5 1.5 31 s1b2_N320_scan.jsonl
  sc s2:a:2 640 -0.06 0.02 21 s2a2_N640_fine.jsonl
  sc s2:b:2 640 -0.1 0.1 21 s2b2_N640_fine.jsonl
  echo A done > $O/streamA.done
}
streamB() {
  sc s2:a:1 640 -0.06 0.02 21 s2a1_N640_fine.jsonl
  sc s1:a:1 640 -1.5 1.5 16 s1a1_N640_scan.jsonl
  sc s2:b:1 640 -0.1 0.1 21 s2b1_N640_fine.jsonl
  sc s1:b:1 640 -1.5 1.5 16 s1b1_N640_scan.jsonl
  echo B done > $O/streamB.done
}
streamA &
streamB &
wait
