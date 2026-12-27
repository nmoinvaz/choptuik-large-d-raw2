#!/bin/bash
cd ~/wlogrev
export RAYON_NUM_THREADS=4
R=$HOME/outlogrev/runs
P="nice -n 10 $HOME/venv/bin/python -I solver/inner_conv/log_colloc.py"
$P solve $R/d10w_D12_M57_N96_1.3_0.0787_n1.npz 12 57:72:1.3:0.0787:n1 57:84:1.3:0.0787:n1 57:76:1.3:0.0787:n1 57:84:1.3:0.0787:n1 --out=$R/d12 --show
