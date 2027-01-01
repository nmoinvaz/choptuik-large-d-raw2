#!/bin/bash
# fm_chain.sh D...: for each D, wait for its walk state, then run the false-mode check on it
cd /home/nathan/Source/out-aim2p
for d in "$@"; do
  while ! grep -q '^SOLVED' walk/s1_D$d.log 2>/dev/null; do wait-arriba log walk/s1_D$d.log -p '^SOLVED' -n 1 --existing --timeout 600s >/dev/null 2>&1; done
  walk/fm.sh D$d walk/s1_D$d.txt 30 44 > walk/fm_D$d.out 2>&1
done
