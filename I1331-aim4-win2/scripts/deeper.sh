# the pure start's border narrowed from 1e-28 to 1e-31
cd C:/Users/nathan/Source/out-aim4
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P=D:/choptuik-lowd28/venv/Scripts/python.exe
T=D:/Worktrees/choptuik-large-d/aim4/solver/matter/aim_tune_d4.py
read mid width <<EOT
$($P -I -B -c "
import json; from decimal import Decimal, getcontext
getcontext().prec = 80
j = json.load(open('r3/n_e0_J160/border.json'))
lo, hi = Decimal(j['lo']), Decimal(j['hi'])
print(lo, float(hi - lo))" | tr -d '\r')
EOT
PYTHONPATH=C:/Users/nathan/Source/out-aim12/pylib nice -n 10 $P -B -W ignore -u $T border --refs=refs240/refs_J240.npz --margin=1 --J=160 --name=n_e0_J160 --sol=2 --mode=1 --eps=0 --out=r5 --dd --mid=$mid --width=$width --tol=2e-31 > r5_n_e0_J160.log 2>&1
echo "n_e0 deeper exit $? $(date -u +%H:%M)"
