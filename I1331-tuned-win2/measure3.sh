# usage: bash measure3.sh  (solution 2 with nothing added: as it is, with the margin's fields times 1.01 after every
# step, and on twice the cells; the fields up to the end at the same times)
export PYTHONIOENCODING=utf-8 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd /d/choptuik-1331control-out/tuned
NB=D:/choptuik-1331control-venv/Scripts/python.exe
S=D:/choptuik-1331control/solver/matter/near_tuned.py
T=0.05,0.1,0.15,0.19
mkdir -p measure
go() {
  timeout 3000 $NB $S run --data=st/s2_K$1.npz --p=0 --E=0 --zeros=40 --chunk=1 --at=$T --poke=$2 --out=measure/$3.npz > measure/$3.log 2>&1 &
}
go 512 1.0 poke_off_K512
go 512 1.01 poke_on_K512
go 1024 1.0 poke_off_K1024
wait
grep -h "^{" measure/poke_*.log | cut -c1-520
