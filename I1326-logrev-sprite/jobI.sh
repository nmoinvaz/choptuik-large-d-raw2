#!/bin/bash
wait-arriba proc 'jobH.sh' >/dev/null 2>&1
cd ~/wlogrev
export RAYON_NUM_THREADS=4
R=$HOME/outlogrev/runs
P="nice -n 10 $HOME/venv/bin/python -I solver/inner_conv/log_colloc.py"
S=$R/d7_D7_M65_N148_1.3_0.00717_n1.npz
$P solve $S 7 73:148:1.3:0.00717:n1 --out=$R/d7 --show
# then D 10 and 12
I=$HOME/inlog
$P walk $R/d10w 10,12 $I/n4_D7.5_M73_N132_1.3_0.0108_n1.npz,$I/t4_D8_M65_N124_1.3_0.0153_n1.npz,$I/t4_D8.5_M65_N116_1.3_0.0206_n1.npz 57 96 --uend=1.3 --aim=1e-9 --dN=12 --tries=1 --show
