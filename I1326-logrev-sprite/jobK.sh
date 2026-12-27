#!/bin/bash
wait-arriba proc 'jobJ.sh' >/dev/null 2>&1
cd ~/wlogrev
export RAYON_NUM_THREADS=4
R=$HOME/outlogrev/runs
P="nice -n 10 $HOME/venv/bin/python -I solver/inner_conv/log_colloc.py"
S=$R/d12_D12_M57_N72_1.3_0.0787_n1.npz
for u in 0.0788 0.0790 0.0800 0.0787 0.0788; do
  $P solve $S 12 57:72:1.3:$u:n1 --out=$R/d12u --show
done
