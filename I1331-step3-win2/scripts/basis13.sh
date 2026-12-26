# basis runs to degree 13 at amplitude 1e-11: basis13.sh INITDIR OUTDIR JOBS
set -e
NB=D:/choptuik-1331control-venv/Scripts/python.exe
S=D:/choptuik-1331control/solver/matter/near_start.py
mkdir -p $2
for c in 2048 4096 8192; do cp -n $1/ctrlpw_$c.npz $2/ || true; done
timeout 900 $NB $S basis --dir=$2 --degree=13 > $2/basis.log 2>&1
: > $3
for c in 8192 4096 2048; do
  for k in 0 1 2 3 4 5 6 7 8 9 10 11 12 13; do
    for f in q r; do echo "runbas_$f${k}_$c $2/basis_$f$k.npz $c $1 $2" >> $3; done
  done
done
timeout 10000 xargs -P 11 -n 5 bash run11.sh < $3
echo "batch exit $? $(date -u '+%H:%M')"
