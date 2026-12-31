#!/bin/bash
# r4_step5a.sh ROUND: wide scan of the aimed edge for solution 2's three families, final-outcome side, double-double
cd /home/nathan/Source/out-cutpick || exit 1
R=$1; mkdir -p $R
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 R
go() {
  F=$1; P=$2
  nice -n 10 /home/nathan/Source/venv-1336dd/bin/python -B /home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter/one_strength.py run s2_${F}_2.txt $P --in=in/cone --cone=r5/cone_s2_${F}_2.txt --floor=1 --dd=1 --cache=cache --maxn=900000 --end=30 --probe=1 --aim=1 --aimfrom=3 --q=auto --per=2.90256 --ref=.0771 --band=.02 --final=1 > $R/s2_${F}_p$P.log 2>&1
  echo "s2_${F} p $P rc $? $(date -u +%H:%M)" >> $R/done.log
}
export -f go
{
  for P in 1e-3 -1e-3 1e-4 -1e-4 1e-5 -1e-5 1e-6 -1e-6 1e-7 -1e-7; do echo "a $P"; echo "c $P"; done
  for P in 1e-4 -1e-4 1e-6 -1e-6; do echo "b $P"; done
} | xargs -P${PROCS:-2} -L1 bash -c 'go $0 $1'
echo "step5a rc $? $(date -u +%H:%M)" >> $R/done.log
