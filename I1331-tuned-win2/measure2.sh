# usage: bash measure2.sh  (black holes continued from 0.5 to 0.8: three of each solution, the steps of the bisection)
export PYTHONIOENCODING=utf-8 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd /d/choptuik-1331control-out/tuned
NB=D:/choptuik-1331control-venv/Scripts/python.exe
S=D:/choptuik-1331control/solver/matter/near_tuned.py
mkdir -p measure
go() {
  timeout 3000 $NB $S run --data=st/s$1_K512.npz --p=$2 --pair=a --zeros=40 --bh=0.8 --out=measure/bh_s$1_$3.npz > measure/bh_s$1_$3.log 2>&1 &
}
go 2 -0.006666666666666667 a
go 2 -0.007333333333333333 b
go 2 -0.008 c
go 1 -0.009061437582617538 a
go 1 -0.01 b
go 1 -0.02 c
wait
grep -h "^{" measure/bh_*.log | cut -c1-700
