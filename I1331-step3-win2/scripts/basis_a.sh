# basis runs to degree 13 at their own amplitudes: basis_a.sh SIZES INITDIR OUTDIR JOBS
set -e
NB=D:/choptuik-1331control-venv/Scripts/python.exe
S=D:/choptuik-1331control/solver/matter/near_start.py
mkdir -p $3
for c in 2048 4096 8192; do cp -n $2/ctrlpw_$c.npz $3/ || true; done
timeout 900 $NB $S basis --dir=$3 --degree=13 > $3/basis.log 2>&1
$NB amps.py $1 $2 $3 $4
timeout 10000 xargs -P 11 -n 6 bash run_a.sh < $4
echo "batch exit $? $(date -u '+%H:%M')"
