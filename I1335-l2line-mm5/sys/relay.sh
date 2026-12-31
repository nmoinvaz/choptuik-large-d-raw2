#!/bin/zsh
# relay.sh NAME STATE M N...   hp/relayout.py onto the nodes of grid N (N22 at XMAX 1.4, N26 at 1.3), converged there
cd /Users/nathan/Worktrees/choptuik-large-d/l2line/hp
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
G=/Users/nathan/Worktrees/choptuik-large-d-raw2/l2line/I1335-l2line-mm5/grid
name=$1 st=$2 M=$3; shift 3
for n in $@; do
  x=1.4; [ $n -ge 26 ] && x=1.3
  nodes=$(cd ../solver/inner_conv && CUT=0.75 XMAX=$x ~/Source/venv-1326k/bin/python -B $G/grid_mp.py nodes $n 3)
  /usr/bin/time -l nice -n 10 ~/Source/venv-1326k/bin/python -B relayout.py $st $G/${name}_N$n.npz --nodes $nodes --M $M --threads 1 --tol 1e-20 > $G/relayout_${name}_N$n.log 2>&1
  echo "exit $?" >> $G/relayout_${name}_N$n.log
done
