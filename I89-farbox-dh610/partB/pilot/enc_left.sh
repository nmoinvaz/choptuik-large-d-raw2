#!/bin/bash
cd /home/nathan/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv || exit 9
P=$HOME/Source/venv-1326n/bin/python; O=$HOME/Source/out-i89box/partB/pilot
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
el=$($P -c "import numpy as np;print(repr(float(np.load('$O/left_rho3.npz')['e'])))")
nice -n 10 timeout 3000 $P -u far_box_pilot.py enclose --center=$O/left_rho3.npz --ere=$el --N=200 --L=160 --X=1.2 --SG=0.02 --out=$O/left_rho3.pkl > $O/left_rho3.log 2>&1
echo "rc $? $(date -u +%T)" >> $O/enc_left.rc
