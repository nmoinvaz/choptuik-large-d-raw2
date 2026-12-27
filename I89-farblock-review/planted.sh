#!/bin/zsh
cd ~/wfarblockrev/solver/inner_conv
for m in leave shift; do
  ( ulimit -v 3500000; export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 PYTHONPATH=$HOME/wfarblockrev/solver/inner_conv; t0=$(date -u +%H:%M)
    nice -n 10 ~/venv/bin/python ~/outfarblockrev/planted/fwb_$m.py check --center=$HOME/in89/c70_57_70_100.npz --fields=$HOME/outfarblock/f70.pkl > ~/outfarblockrev/mut/planted_author_$m.log 2>&1; rc=$?
    echo "author check on plant $m: exit $rc ($t0 - $(date -u +%H:%M)) FAIL lines: $(grep -c '^FAIL' ~/outfarblockrev/mut/planted_author_$m.log)" >> ~/outfarblockrev/planted_results.txt
    FWB_MODULE=fwb_$m nice -n 10 ~/venv/bin/python far_weighted_block_review.py check --fields=$HOME/outfarblock/f70.pkl > ~/outfarblockrev/mut/planted_mine_$m.log 2>&1; rc=$?
    echo "my check on plant $m: exit $rc FAIL: $(grep '^FAIL' ~/outfarblockrev/mut/planted_mine_$m.log | cut -c1-110 | head -3 | tr '\n' ';')" >> ~/outfarblockrev/planted_results.txt )
done
