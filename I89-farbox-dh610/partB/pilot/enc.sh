#!/bin/bash
cd /home/nathan/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv || exit 9
P=$HOME/Source/venv-1326n/bin/python; O=$HOME/Source/out-i89box/partB/pilot
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for rho in 3 2; do
  er=$($P -c "import numpy as np;print(repr(float(np.load('$O/right_rho$rho.npz')['e'])))")
  ey=$($P -c "import numpy as np;h=(1/98-1/173)/2;r=$rho;print(repr(h*(r-1/r)/2))")
  ec=$($P -c "print(repr((1/98+1/173)/2))")
  nice -n 10 timeout 3000 $P -u far_box_pilot.py enclose --center=$O/right_rho$rho.npz --ere=$er --N=200 --L=160 --X=1.2 --SG=0.02 --out=$O/right_rho$rho.pkl > $O/right_rho$rho.log 2>&1 &
  nice -n 10 timeout 3000 $P -u far_box_pilot.py enclose --center=$O/top_rho$rho.npz --ere=$ec --eim=$ey --N=200 --L=160 --X=1.2 --SG=0.02 --out=$O/top_rho$rho.pkl > $O/top_rho$rho.log 2>&1 &
done
wait
echo done $(date -u +%T) > $O/enc.rc
