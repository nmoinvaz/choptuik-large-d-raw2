#!/bin/bash
wait-arriba proc 'jobB.sh' >/dev/null 2>&1
cd ~/wlogrev
export RAYON_NUM_THREADS=4
nice -n 10 ~/venv/bin/python -I solver/inner_conv/log_colloc.py solve $HOME/inlog/n4_D7.5_M73_N132_1.3_0.0108_n1.npz 7 65:132:1.3:0.00717:n1 65:124:1.3:0.00717:n1 65:116:1.3:0.00717:n1 57:132:1.3:0.00717:n1 57:116:1.3:0.00717:n1 49:132:1.3:0.00717:n1 --out=$HOME/outlogrev/runs/d7 --show
