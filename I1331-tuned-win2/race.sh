# usage: bash race.sh  (the planted race: solution 1's bisection with the end started at r = 1.075)
export PYTHONIOENCODING=utf-8 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd /d/choptuik-1331control-out/tuned
NB=D:/choptuik-1331control-venv/Scripts/python.exe
S=D:/choptuik-1331control/solver/matter/near_tuned.py
D=bis/s1_K512_a_race
timeout 7200 $NB $S bisect --data=st/s1_K512.npz --x0=1.075 --lo=-0.01 --hi=-0.0096 --pair=a --procs=11 --dir=$D > $D.log 2>&1
echo "exit $? $(date -u '+%H:%M:%S')"; tail -n 4 $D.log | cut -c1-300
