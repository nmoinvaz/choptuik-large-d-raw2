#!/bin/bash
cd /home/nathan/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv
export OMP_NUM_THREADS=14 OPENBLAS_NUM_THREADS=14 MKL_NUM_THREADS=14
for L in 1 0; do timeout 2400 nice -n 5 /home/nathan/Source/venv-1326n/bin/python -u far_box_lean.py peak --m=27362 --n=11442 --lean=$L >> /home/nathan/Source/out-i89box/partE/lean/peak.log 2>&1; echo "lean $L rc $?" >> /home/nathan/Source/out-i89box/partE/lean/peak.log; done
echo done > /home/nathan/Source/out-i89box/partE/lean/peak.rc
