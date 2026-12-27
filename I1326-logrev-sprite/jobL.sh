#!/bin/bash
cd ~/wlogrev
export RAYON_NUM_THREADS=4
I=$HOME/inlog; R=$HOME/outlogrev/runs
P="nice -n 10 $HOME/venv/bin/python -I solver/inner_conv/log_colloc.py"
S8=$I/t4_D8_M65_N124_1.3_0.0153_n1.npz
$P solve $S8 8 65:108:1.3:0.0153:n1 65:116:1.3:0.0153:n1 65:124:1.3:0.0153:n1 65:132:1.3:0.0153:n1 --out=$R/d8N --show
$P solve $S8 8 73:124:1.3:0.0153:n1 65:124:1.3:0.0153:n1 57:124:1.3:0.0153:n1 49:124:1.3:0.0153:n1 --out=$R/d8M --show
S75=$I/n4_D7.5_M73_N148_1.3_0.0108_n1.npz
$P solve $S75 7.5 65:148:1.3:0.0108:n1 57:148:1.3:0.0108:n1 49:148:1.3:0.0108:n1 --out=$R/d75M --show
