#!/bin/bash
# bracket of p* of gauss D 4 at N 160 (RING_THRESHOLD.md): dispersed at the lower end, black hole at the upper end
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Worktrees/choptuik-large-d/raymax
PY=/home/nathan/Source/venv-1336dd/bin/python
C=/home/nathan/Source/out-raymax/c1
PS=1.19082831759,1.19082831768
for tag in priv raymax raymax_drop; do
  case $tag in
    priv) BIN=/home/nathan/Source/out-ringidea/nc/bin/null_collapse_priv;;
    *) BIN=/home/nathan/Source/out-raymax/nc/null_collapse_raymax;;
  esac
  [ $tag = raymax_drop ] && export NC_DROP_DELTA=1
  nice -n 10 $PY solver/newmath/ring_threshold.py scan --family=gauss --n=2 --N=160 --ps=$PS --log=$C/$tag.jsonl --bin=$BIN --work=$C/work_$tag > $C/$tag.log 2>&1
  echo "$tag exit $?" >> $C/done.txt
done
