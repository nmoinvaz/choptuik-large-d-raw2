#!/bin/bash
# usage: run_cmp.sh CASE [extra options of compare]; the log is cmp/CASE[_tag].log
set -o pipefail
cd /home/nathan/Worktrees/choptuik-large-d/wip-i1332-fast/solver/cauchy
export OUTER_FAST=${OUTER_FAST:-$PWD/outer_fast/target/release/outerfast} OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export OUTER_CONE=/home/nathan/Source/out-1332g/data/cone_data.csv
PY=/home/nathan/Source/venv-1326k/bin/python
O=/home/nathan/Source/out-1332fast/cmp
case "$1" in
A) C="4:64 --bits=483 --J=53 --Jc=240 --tol=1e-60 --s0=0.12 --send=12" ;;
B) C="12:64:4 --s0=0.12 --J=77 --Jc=350 --tol=1e-88 --bits=576 --send=12" ;;
C) C="56:96:7 --points=104 --s0=0.12 --J=73 --Jc=334 --tol=1e-84 --bits=562 --send=12" ;;
esac
tag=$1; shift
for x in "$@"; do tag=${tag}_${x#--mutate=}; done
{ date -u '+start %F %H:%M'; echo "outer_patch.py compare $C --fast $*"; nice -n 10 $PY outer_patch.py compare $C --fast "$@"; echo "exit $?"; date -u '+end %F %H:%M'; } > $O/$tag.log 2>&1
