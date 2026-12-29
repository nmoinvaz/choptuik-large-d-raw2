#!/bin/bash
# run_caught.sh: one `light_rays_check.py caught` per state, 3 at a time
cd ~/Source/out-ringsup
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P=~/Source/venv-1326n/bin/python; C=~/Worktrees/choptuik-large-d/ringsup/solver/newmath/light_rays_check.py
mkdir -p csv/caught
ls bg/s2_D4.131*_nq160.npz bg/s2_D5.031*_nq160.npz bg/s2_D5.931*_nq160.npz bg/s3_{4,5,6}_nq160.npz bg_log640/p4_D5_M189*nq640_o2.npz bg_log640/p4_D6_M109_N26*nq640_o2.npz bg/s4_7_nq160.npz bg/s4_8_nq160.npz 2>/dev/null | xargs -P 3 -I{} sh -c 'f={}; b=$(basename $f .npz); ulimit -t 3000; nice -n 10 '"$P"' -u '"$C"' caught $f --out=csv/caught/$b.csv > csv/caught/$b.log 2>&1; echo $b rc $? >> csv/caught/rc.txt'
echo all done >> csv/caught/rc.txt
