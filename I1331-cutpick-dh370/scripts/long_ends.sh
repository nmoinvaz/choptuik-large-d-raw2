#!/bin/bash
# long_ends.sh ROUND: the step-cap ends of solution 2's tuned brackets, run with a step cap of 900000 and up to 60 crossings
cd /home/nathan/Source/out-cutpick || exit 1
R=$1; mkdir -p $R
go() { # TAG BASE P CONE
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 /home/nathan/Source/venv-1336dd/bin/python -B /home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter/one_strength.py run $2 $3 --in=in/cone --cone=$4 --floor=1 --dd=1 --cache=cache --maxn=900000 --end=60 > $R/$1.log 2>&1
  echo "$1 rc $? $(date -u +%H:%M)" >> $R/done.log
}
go s2_b_hi s2_b_2.txt -7.104e-10 r5/cone_s2_b_2.txt &
go s2_c_lo s2_c_2.txt 3.28128e-9 r5/cone_s2_c_2.txt &
go s2_a_lo s2_a_2.txt 7.507481344e-6 r5/cone_s2_a_2.txt &
wait
# table format of one_strength_table.py: one line per run, written as the lower end, tag long
for f in a b c; do
  src=$(ls $R/s2_${f}_lo.log $R/s2_${f}_hi.log 2>/dev/null | head -1)
  { echo "fix J 80 c 0.25 d 0.05 floor 1: one run at the tuned p of r9, step cap 900000 (long_ends.sh)"; sed 's/^/  lo /' $src; } > $R/s2_${f}_2_long.log
done
