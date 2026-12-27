#!/bin/bash
# usage: gridD.sh STATE LABEL ; J x M grid with small sections (M2 = M + 24, Lm = M2 + 14, N1 = J + 12), one process per section
cd ~/wfarbox/solver/inner_conv
S=$1; L=$2; O=$HOME/outfarbox/logs/grid_$L.jsonl
for J in 90 75 60 45; do for M in 33 29 25 21 17; do M2=$((M+24)); Lm=$((M2+14)); N1=$((J+12))
  ( ulimit -v 4000000; nice -n 10 env OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 ~/venv/bin/python far_box_plan.py constants $S --J=$J --M=$M --M2=$M2 --Lm=$Lm --N1=$N1 --out=$O >> $HOME/outfarbox/logs/grid_$L.log 2>&1 ); echo "done $J $M rc $?" >> $HOME/outfarbox/logs/grid_$L.log
done; done
