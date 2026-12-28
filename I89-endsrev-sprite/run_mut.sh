#!/bin/sh
# exit codes of the mutations (from solver/inner_conv)
cd ~/wendsrev/solver/inner_conv
D=$HOME/inboxjoin; P=$HOME/outboxjoin/test_poly7.json; O=$HOME/outendsrev/logs
lane1() { for m in shift rho kappa weights; do nice -n 10 ~/venv/bin/python far_box_ends_review.py check --data=$D --fast --mutate=$m > $O/code_$m.log 2>&1; echo "$m $?" >> $O/codes.txt; done; }
lane2() { for m in conj unique solver; do nice -n 10 ~/venv/bin/python far_box_ends_review.py check --data=$D --fast --mutate=$m > $O/code_$m.log 2>&1; echo "$m $?" >> $O/codes.txt; done
  nice -n 10 ~/venv/bin/python far_box_ends_review.py check --data=$D --fast --poly=$P --box=1/173,1/98 --mutate=cone > $O/code_cone.log 2>&1; echo "cone $?" >> $O/codes.txt; }
lane3() { for m in baseline expect; do nice -n 10 ~/venv/bin/python far_box_ends_faults.py run --data=$D --poly7=$P --tmp=$HOME/outendsrev/tmp/m_$m --mutate=$m > $O/faults_$m.log 2>&1; echo "faults_$m $?" >> $O/codes.txt; done
  nice -n 10 ~/venv/bin/python far_box_ends_review.py check --data=$D --fast --poly=$P --box=1/173,1/98 > $O/code_check_clean.log 2>&1; echo "check_clean $?" >> $O/codes.txt; }
rm -f $O/codes.txt; lane1 & lane2 & lane3 & wait; echo done >> $O/codes.txt
