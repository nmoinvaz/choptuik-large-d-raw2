#!/bin/zsh
# sequential rerun of far_weighted_block.py check and its mutations; results in ~/outfarblockrev/mut_results.txt
cd ~/wfarblockrev/solver/inner_conv
for m in base "$@"; do
  mm=(); [[ $m != base ]] && mm=(--mutate=$m)
  ( ulimit -v 3500000; export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2; t0=$(date -u +%H:%M); nice -n 10 ~/venv/bin/python far_weighted_block.py check --center=$HOME/in89/c70_57_70_100.npz --fields=$HOME/outfarblock/f70.pkl $mm > ~/outfarblockrev/mut/check_$m.log 2>&1; rc=$?; echo "$m exit $rc start $t0 end $(date -u +%H:%M) $(grep -c '^FAIL' ~/outfarblockrev/mut/check_$m.log) FAIL lines: $(grep '^FAIL' ~/outfarblockrev/mut/check_$m.log | cut -c1-50 | tr '\n' ';')" >> ~/outfarblockrev/mut_results.txt )
done
