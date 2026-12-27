#!/bin/zsh
cd ~/wfarblockrev/solver/inner_conv
for m in base shift noweight fdformula leave gramlow gramshift dropW; do
  mm=(); [[ $m != base ]] && mm=(--mutate=$m)
  ( ulimit -v 5000000; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; t0=$(date -u +%H:%M); nice -n 10 ~/venv/bin/python far_weighted_block_review.py check --fields=$HOME/outfarblock/f70.pkl $mm > ~/outfarblockrev/mut/my_$m.log 2>&1; rc=$?; echo "$m exit $rc start $t0 end $(date -u +%H:%M) $(grep -c '^FAIL' ~/outfarblockrev/mut/my_$m.log) FAIL: $(grep '^FAIL' ~/outfarblockrev/mut/my_$m.log | cut -c1-70 | head -3 | tr '\n' ';')" >> ~/outfarblockrev/mymut_results.txt )
done
