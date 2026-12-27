#!/bin/bash
wait-arriba proc 'jobD2.sh' >/dev/null 2>&1
cd ~/wlogrev
export RAYON_NUM_THREADS=4
I=$HOME/inlog
nice -n 10 ~/venv/bin/python -I solver/inner_conv/log_colloc.py walk $HOME/outlogrev/runs/d10w 10,12 $I/n4_D7.5_M73_N132_1.3_0.0108_n1.npz,$I/t4_D8_M65_N124_1.3_0.0153_n1.npz,$I/t4_D8.5_M65_N116_1.3_0.0206_n1.npz 57 96 --uend=1.3 --aim=1e-9 --dN=12 --tries=1 --show
