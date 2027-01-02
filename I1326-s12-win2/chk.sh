#!/bin/sh
# chk.sh NAME STATE D [options of s12_walk.py again]
cd D:/Worktrees/choptuik-large-d/s12/solver/inner_conv || exit 1
O=C:/Users/nathan/Source/out-s12
export LADDER=$O/target/release/ladder.exe OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 THREADS=${T:-2}
N=$1; S=$2; D=$3; shift 3
D:/choptuik-lowd28/venv/Scripts/python.exe -u s12_walk.py again $O/walk12 $S $D "$@" --f64=0 > $O/check_$N.log 2>&1
echo "exit $?" >> $O/check_$N.log
cat $O/check_$N.log
