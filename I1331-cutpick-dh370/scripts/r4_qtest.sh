#!/bin/bash
# r4_qtest.sh ROUND: solution 1's data with --q=auto at p = 0 and at the lo end of r42, held half echoes to compare with 7 and 16
cd /home/nathan/Source/out-cutpick || exit 1
R=$1; mkdir -p $R
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 R
go() {
  P=$1
  nice -n 10 /home/nathan/Source/venv-1336dd/bin/python -B /home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter/one_strength.py run s1_c_2.txt $P --in=in/cone --cone=cone_s1_c_2_r3.json --floor=1 --dd=1 --cache=cache --maxn=900000 --end=30 --probe=1 --aim=1 --aimfrom=3 --q=auto --ref=.0545 --band=.02 > $R/s1_c_p$P.log 2>&1
  echo "s1_c p $P rc $? $(date -u +%H:%M)" >> $R/done.log
}
export -f go
printf '%s\n' 0 3.7886796894208e-11 | xargs -P2 -L1 bash -c 'go $0'
echo "qtest rc $? $(date -u +%H:%M)" >> $R/done.log
