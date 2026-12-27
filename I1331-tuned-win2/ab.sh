# usage: bash ab.sh  (the last two runs on solution 2, E = 1e-5, pair a: A at step .1 on h = 1/1024 and then, only if A
# passes, B at step .15 on h = 1/2048. Three hours in all; a run stops itself at its own limit and at the end of them)
export PYTHONIOENCODING=utf-8 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd /d/choptuik-1331control-out/tuned
NB=D:/choptuik-1331control-venv/Scripts/python.exe
PY=C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe
S=D:/choptuik-1331control/solver/matter/near_tuned.py
P15=0.00018749296588274633
UNTIL=$(($(date +%s) + 10800))

stage() { name=$1; shift; echo "$name start $(date -u '+%H:%M:%S')"; timeout 11400 $NB $S "$@" >> $D.log 2>&1
          echo "$name exit $? $(date -u '+%H:%M:%S')"; }

rest() {    # K CFL CAP LO HI: the bisection to 1e-11, 8 runs on each side from 1e-6 to 1e-5, the analysis, the distances
    stage bisect bisect --data=st/s2_K$1.npz --lo=$4 --hi=$5 --E=1e-5 --cfl=$2 --tol=1e-11 --cap=$3 --until=$UNTIL --procs=11 --dir=$D
    [ -f $D/bisect.json ] || { echo "no bracket"; return 1; }
    PS=$($NB -c "import json; b=json.load(open('$D/bisect.json')); p=(b['lo']+b['hi'])/2; print(','.join(repr(p+s*1e-6*10**(i/7)) for s in (-1,1) for i in range(8)))")
    stage spread scan --data=st/s2_K$1.npz --ps=$PS --E=1e-5 --cfl=$2 --cap=$3 --until=$UNTIL --procs=11 --dir=$D
    stage analyze analyze $D
    for k in lo hi; do
        P=$($NB -c "import json; print(repr(json.load(open('$D/bisect.json'))['$k']))")
        timeout 900 $PY $S dist --s1=st/s1_D12_M25_J130_a0.07.npz --s2=st/s2_D12.npz --like=st/like.npz $D/run_$P.npz >> $D.log 2>&1
        echo "dist $k exit $? $(date -u '+%H:%M:%S')"
    done
}

D=bis/s2_K1024_a_E1e-5_cfl0.1; A=$D
mkdir -p $D
read LO HI < <($NB -c "p=$P15; print(repr(p-1e-5), repr(p+1e-5))")
rest 1024 0.1 2400 $LO $HI
timeout 900 $NB $S ab --a=$A > ab_A.txt 2>&1
rc=$?
echo "A graded, exit $rc $(date -u '+%H:%M:%S')"; cat ab_A.txt
[ $rc = 0 ] || { echo "A does not pass: B is not run"; exit 0; }

D=bis/s2_K2048_a_E1e-5_cfl0.15
mkdir -p $D
PS=$($NB -c "p=$P15; print(','.join(repr(p+d) for d in (-3e-4,-1e-4,-3e-5,-1e-5,-3e-6,0,3e-6,1e-5,3e-5,1e-4,3e-4)))")
stage coarse scan --data=st/s2_K2048.npz --ps=$PS --E=1e-5 --cfl=0.15 --cap=5400 --until=$UNTIL --procs=11 --dir=$D
cp $D/scan.json $D/scan_coarse.json
ENDS=$($NB pickab.py $D/scan.json $P15)
[ -n "$ENDS" ] || { echo "B: the coarse scan has no change of label"; exit 0; }
echo "ends $ENDS"
rest 2048 0.15 5400 $ENDS
timeout 900 $NB $S ab --a=$A --b=$D > ab.txt 2>&1
echo "both graded, exit $? $(date -u '+%H:%M:%S')"; cat ab.txt
