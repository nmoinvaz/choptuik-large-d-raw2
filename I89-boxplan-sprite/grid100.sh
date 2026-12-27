#!/bin/bash
# J and M grid at D 100 (small sections: M2 = M + 24, Lm = M2 + 14, N1 = J + 12)
cd ~/wfarbox/solver/inner_conv
S=$HOME/outfarbox/states/t100_73_90_100.npz; O=$HOME/outfarbox/logs/grid_d100.jsonl
for JM in "90 13" "90 17" "90 21" "90 25" "90 29" "75 33" "60 33" "45 33"; do set -- $JM; J=$1; M=$2; M2=$((M+24)); Lm=$((M2+14)); N1=$((J+12))
  ( ulimit -v 4000000; nice -n 10 env OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 ~/venv/bin/python far_box_plan.py constants $S --J=$J --M=$M --M2=$M2 --Lm=$Lm --N1=$N1 --out=$O >> $HOME/outfarbox/logs/grid_d100.log 2>&1 ); echo "done $JM rc $?" >> $HOME/outfarbox/logs/grid_d100.log
done
