#!/bin/bash
# r4_step4.sh ROUND: solution 2's three families, aimed edge, p = 0, +1e-9, -1e-9, double-double, with probes
cd /home/nathan/Source/out-cutpick || exit 1
R=$1; mkdir -p $R
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
go() {
  F=$1; P=$2
  nice -n 10 /home/nathan/Source/venv-1336dd/bin/python -B /home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter/one_strength.py run s2_${F}_2.txt $P --in=in/cone --cone=r5/cone_s2_${F}_2.txt --floor=1 --dd=1 --cache=cache --maxn=900000 --end=30 --probe=1 --aim=1 --aimfrom=3 --per=2.90256 --ref=.0771 --band=.02 > $R/s2_${F}_p$P.log 2>&1
  echo "s2_${F} p $P rc $? $(date -u +%H:%M)" >> $R/done.log
}
export -f go; export R
printf '%s\n' "b 0" "c 0" "a 0" "b 1e-9" "c 1e-9" "a 1e-9" "b -1e-9" "c -1e-9" "a -1e-9" | xargs -P3 -L1 bash -c 'go $0 $1'
echo "step4 rc $? $(date -u +%H:%M)" >> $R/done.log
