#!/bin/bash
# one collapse case: FAMILY D N [LO HI]  ->  p* bisection, runs at 1 - p/p* = 10^-k, p_ring bisection (logs in s2/logs)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
fam=$1; D=$2; N=$3
n=$(python3 -c "print($D-2)")
S=/home/nathan/Source/out-raymax/s2
BIN=/home/nathan/Source/out-raymax/nc/null_collapse_raymax2
cd /home/nathan/Worktrees/choptuik-large-d/raymax
PY=/home/nathan/Source/venv-1336dd/bin/python
RT="nice -n 10 $PY solver/newmath/ring_threshold.py"
tag=${fam}_${D}_N${N}
if mkdir $S/equiv.lock 2>/dev/null; then
  ph=$(cat $S/logs/bracket_shell_3.5_N160.txt | awk '{print $2}')
  mkdir -p $S/equiv
  $RT angles --family=shell --n=1.5 --N=160 --pstar=$ph --ks=3 --log=$S/equiv/a.jsonl --bin=$BIN --work=$S/equiv/work --out=$S/equiv/a.csv > $S/equiv/a.log 2>&1
  python3 - >> $S/equiv/cmp.txt 2>&1 <<PYEOF
import json
a=[json.loads(l) for l in open("$S/logs/angles_shell_3.5_N160.jsonl") if '"--nr"' in l or 'nr' in l]
b=[json.loads(l) for l in open("$S/equiv/a.jsonl")]
ra=[r for r in a if r["p"]==b[-1]["p"]][-1]
rb=b[-1]
keys=["p","verdict","u","mbh","steps","mring","uring","rring","hist","maxang","maxang_group","groups","alive"]
bad=[k for k in keys if ra[k]!=rb[k]]
print("equiv keys differing:",bad)
print({k:(ra[k],rb[k]) for k in bad})
raise SystemExit(1 if bad else 0)
PYEOF
  echo "equiv priv-vs-raymax2 exit $?" >> $S/done.txt
fi
mkdir -p $S/logs $S/work_$tag
LO=0.02; HI=
for p in 0.1 0.2 0.3 0.45 0.6 0.8 1.0 1.2 1.4 1.6 1.8 2.0; do
  v=$($RT scan --family=$fam --n=$n --N=$N --ps=$p --log=$S/logs/pstar_$tag.jsonl --bin=$BIN --work=$S/work_$tag | awk '{print $3}')
  if [ "$v" = black_hole ]; then HI=$p; break; fi
  LO=$p
done
[ -n "$HI" ] || { echo "$tag bracket none" >> $S/done.txt; exit 1; }
echo "$tag bracket $LO $HI" >> $S/done.txt
$RT pstar --family=$fam --n=$n --N=$N --lo=$LO --hi=$HI --tol=${TOL:-1e-9} --log=$S/logs/pstar_$tag.jsonl --bin=$BIN --work=$S/work_$tag > $S/logs/pstar_$tag.log 2>&1
rc=$?
echo "$tag pstar exit $rc" >> $S/done.txt
[ $rc = 0 ] || exit 1
read pl ph < <(tail -1 $S/logs/pstar_$tag.log | awk '{print $(NF-3), $(NF-2)}')
echo "$pl $ph" > $S/logs/bracket_$tag.txt
$RT angles --family=$fam --n=$n --N=$N --pstar=$ph --ks=${KS:-1,2,3,4,5,6,7,8} --log=$S/logs/angles_$tag.jsonl --bin=$BIN --work=$S/work_$tag --out=$S/logs/angles_$tag.csv > $S/logs/angles_$tag.log 2>&1
echo "$tag angles exit $?" >> $S/done.txt
$RT pring --family=$fam --n=$n --N=$N --lo=0.02 --hi=$ph --tol=1e-6 --log=$S/logs/pring_$tag.jsonl --bin=$BIN --work=$S/work_$tag > $S/logs/pring_$tag.log 2>&1
echo "$tag pring exit $?" >> $S/done.txt
