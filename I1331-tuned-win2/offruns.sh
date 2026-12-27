# usage: bash offruns.sh SOL K PAIR  (the negative control: p off p* by +-1e-3 of the field's size, then the analysis)
export PYTHONIOENCODING=utf-8 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd /d/choptuik-1331control-out/tuned
NB=D:/choptuik-1331control-venv/Scripts/python.exe
PY=C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe
S=D:/choptuik-1331control/solver/matter/near_tuned.py
D=bis/s$1_K$2_$3$4
P=$($PY -c "import json,sys; b=json.load(open(sys.argv[1])); m=(b['lo']+b['hi'])/2; print(repr(m+1e-3), repr(m-1e-3))" $D/bisect.json)
E=$($PY -c "import json,sys; print(json.load(open(sys.argv[1]))['settings']['E'])" $D/bisect.json)
set -- $1 $2 $3 $P $E
timeout 1800 $NB $S run --data=st/s$1_K$2.npz --p=$4 --E=$6 --pair=$3 --zeros=40 --out=$D/off_plus.npz > $D/off_plus.log 2>&1
timeout 1800 $NB $S run --data=st/s$1_K$2.npz --p=$5 --E=$6 --pair=$3 --zeros=40 --out=$D/off_minus.npz > $D/off_minus.log 2>&1
# one at a time: 12 processes at most with a bisection beside it
timeout 900 $PY $S analyze $D $D/off_plus.npz $D/off_minus.npz > $D/analysis.log 2>&1
cat $D/analysis.log
timeout 1800 $PY $S dist --s1=st/s1_D12_M25_J130_a0.07.npz --s2=st/s2_D12.npz --like=st/like.npz $D/run_$($PY -c "import json,sys; print(repr(json.load(open(sys.argv[1]))['lo']))" $D/bisect.json).npz
