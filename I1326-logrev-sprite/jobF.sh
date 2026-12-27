#!/bin/bash
cd ~/wlogrev
export RAYON_NUM_THREADS=4
I=$HOME/inlog; R=$HOME/outlogrev/runs
P="nice -n 10 $HOME/venv/bin/python -I solver/inner_conv/log_colloc.py"
$P solve $I/n4_D7.5_M73_N132_1.3_0.0108_n1.npz,$I/t4_D8_M65_N124_1.3_0.0153_n1.npz,$I/t4_D8.5_M65_N116_1.3_0.0206_n1.npz 7.25 73:132:1.3:auto:n1 --out=$R/d725 --show
S=$(ls $R/d725_D7.25_M73_N132_*.npz | head -1)
$P solve $S 7 73:132:1.3:auto:n1 65:132:1.3:auto:n1 65:140:1.3:auto:n1 65:148:1.3:auto:n1 57:148:1.3:auto:n1 57:140:1.3:auto:n1 --out=$R/d7 --show
