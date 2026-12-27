#!/bin/bash
cd ~/wlogrev
export RAYON_NUM_THREADS=4
I=$HOME/inlog; R=$HOME/outlogrev/runs
P="nice -n 10 $HOME/venv/bin/python -I solver/inner_conv/log_colloc.py"
for spec in 65:132 65:140 65:124 65:148; do
  $P solve $I/n4_D7.5_M73_N132_1.3_0.0108_n1.npz,$I/t4_D8_M65_N124_1.3_0.0153_n1.npz,$I/t4_D8.5_M65_N116_1.3_0.0206_n1.npz 7.25 $spec:1.3:auto:n1 --out=$R/d725 --show && break
done
S=$(ls -t $R/d725_D7.25_*.npz | head -1); echo "start for D 7: $S"
for spec in 65:132 65:140 65:148 57:148 57:140; do
  $P solve $S 7 $spec:1.3:auto:n1 --out=$R/d7 --show
done
