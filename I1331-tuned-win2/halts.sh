# usage: bash halts.sh  (the three halted ends again, to record where each halt starts)
export PYTHONIOENCODING=utf-8 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd /d/choptuik-1331control-out/tuned
NB=D:/choptuik-1331control-venv/Scripts/python.exe
S=D:/choptuik-1331control/solver/matter/near_tuned.py
mkdir -p halts
timeout 1800 $NB $S run --data=st/s2_K1024.npz --E=1e-5 --p=0.008 --zeros=40 --out=halts/a.npz > halts/a.log 2>&1 &
timeout 1800 $NB $S run --data=st/s2_K1024.npz --E=1e-5 --p=0.016 --zeros=40 --out=halts/b.npz > halts/b.log 2>&1 &
timeout 1800 $NB $S run --data=st/s2_K512.npz --p=0 --zeros=40 --out=halts/c.npz > halts/c.log 2>&1 &
wait
for f in halts/*.log; do grep "^{" $f | grep -o '"outcome".*' | grep -o '"outcome": "[^"]*"\|"why": "[^"]*"\|"halt_depth": [^,]*\|"t_end"[^,]*\|"halt": \[[^]]*\]'; grep -o '"t_end": [^,]*\|"smin": [^,]*\|"peak_depth": [^,]*\|"deep_mu": [^,]*\|"max_mu": [^,]*' $f | tr '\n' ' '; echo; done
