#!/bin/bash
cd ~/wlogrev
export RAYON_NUM_THREADS=4
nice -n 10 ~/venv/bin/python -I solver/inner_conv/log_colloc.py solve $HOME/inlog/t4_D8.5_M65_N116_1.3_0.0206_n1.npz 8.5 65:92:1.3:0.0206:n1 65:100:1.3:0.0206:n1 65:108:1.3:0.0206:n1 65:116:1.3:0.0206:n1 65:124:1.3:0.0206:n1 65:132:1.3:0.0206:n1 --out=$HOME/outlogrev/runs/b85N --show
