# usage: bash ctrl.sh CELLS  (solution 2 at D 12: in_CELLS, one echo, and ctrlpw_CELLS, the passes' control)
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
NB=D:/choptuik-1331control-venv/Scripts/python.exe
S=D:/choptuik-1331control/solver/matter/near_start.py
D=D:/choptuik-1331control-out/step3b/s2
c=$1
timeout 3000 $NB $S evolve --init=$D/init_$c.npz --out=$D/in_$c.npz --kend=8 --threads=1 > $D/in_$c.log 2>&1 &
timeout 3000 $NB $S evolve --init=$D/initpw_$c.npz --out=$D/ctrlpw_$c.npz --ray-k=30 --x0=1.15 --kend=8 --threads=1 > $D/ctrlpw_$c.log 2>&1
echo "ctrlpw_$c exit $? $(date -u '+%H:%M')"
wait
echo "in_$c done $(date -u '+%H:%M')"
tail -n 2 $D/in_$c.log $D/ctrlpw_$c.log
