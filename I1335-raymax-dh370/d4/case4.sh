#!/bin/bash
# D 4 anchor cases at p* of ring_threshold_pstar.csv: verify the bracket, then angles k=1..8 and p_ring (logs in s2/logs as tag fam_4_N160)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
S=/home/nathan/Source/out-raymax/s2
BIN=/home/nathan/Source/out-raymax/nc/null_collapse_raymax2
cd /home/nathan/Worktrees/choptuik-large-d/raymax
PY=/home/nathan/Source/venv-1336dd/bin/python
RT="nice -n 10 $PY solver/newmath/ring_threshold.py"
wait-arriba proc --full "m3/run.sh" --timeout 240m
for spec in "shell 0.295955586479977 0.29595558650326" "gauss 1.19082831759006 1.19082831768319"; do
  set -- $spec; fam=$1; pl=$2; ph=$3; N=160; tag=${fam}_4_N$N
  mkdir -p $S/work_$tag
  v=$($RT scan --family=$fam --n=2 --N=$N --ps=$pl,$ph --log=$S/logs/pstar_$tag.jsonl --bin=$BIN --work=$S/work_$tag | awk '{print $3}' | tr '\n' ' ')
  echo "$tag verify $v" >> $S/done.txt
  [ "$v" = "dispersed black_hole " ] || continue
  echo "$pl $ph" > $S/logs/bracket_$tag.txt
  $RT angles --family=$fam --n=2 --N=$N --pstar=$ph --ks=1,2,3,4,5,6,7,8 --log=$S/logs/angles_$tag.jsonl --bin=$BIN --work=$S/work_$tag --out=$S/logs/angles_$tag.csv > $S/logs/angles_$tag.log 2>&1
  echo "$tag angles exit $?" >> $S/done.txt
  $RT pring --family=$fam --n=2 --N=$N --lo=0.02 --hi=$ph --tol=1e-6 --log=$S/logs/pring_$tag.jsonl --bin=$BIN --work=$S/work_$tag > $S/logs/pring_$tag.log 2>&1
  echo "$tag pring exit $?" >> $S/done.txt
done
