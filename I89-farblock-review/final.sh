#!/bin/zsh
cd ~/wfarblockrev/solver/inner_conv
rm -f ~/outfarblockrev/final_results.txt
run() { # label module mutate
  ( ulimit -v 5000000; export OMP_NUM_THREADS=2 PYTHONPATH=$HOME/outfarblockrev/planted:$HOME/wfarblockrev/solver/inner_conv; [[ -n $2 ]] && export FWB_MODULE=$2
    mm=(); [[ -n $3 ]] && mm=(--mutate=$3)
    nice -n 10 ~/venv/bin/python far_weighted_block_review.py check --fields=$HOME/outfarblock/f70.pkl $mm > ~/outfarblockrev/mut/final_$1.log 2>&1; rc=$?
    echo "$1 exit $rc nfail $(grep -c '^FAIL' ~/outfarblockrev/mut/final_$1.log) $(grep '^FAIL' ~/outfarblockrev/mut/final_$1.log | cut -c1-90 | head -2 | tr '\n' ';')" >> ~/outfarblockrev/final_results.txt )
}
run base "" ""; run gramshift "" gramshift; run plant_shift fwb_shift ""; run plant_leave fwb_leave ""
