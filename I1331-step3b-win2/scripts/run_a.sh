# one perturbed pass at its own amplitude: run_a.sh NAME SHAPE CELLS INITDIR OUTDIR EPS
NB=D:/choptuik-1331control-venv/Scripts/python.exe
S=D:/choptuik-1331control/solver/matter/near_start.py
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 2400 $NB $S evolve --init=$4/initpw_$3.npz --out=$5/$1.npz --replay=$4/ctrlpw_$3.npz --ray-k=30 --x0=1.15 --kend=8 --threads=1 --bump=$6 --shape=$2 > $5/$1.log 2>&1
echo "$1 exit $? $(date -u '+%H:%M')"
