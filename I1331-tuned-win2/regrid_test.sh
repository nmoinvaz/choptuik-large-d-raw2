# usage: bash regrid_test.sh  (solution 1's slice with nothing added: with and without regridding, and the two mutations; one run at a time)
export PYTHONIOENCODING=utf-8 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd /d/choptuik-1331control-out/tuned
NB=D:/choptuik-1331control-venv/Scripts/python.exe
PY=C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe
S=D:/choptuik-1331control/solver/matter/near_tuned.py
mkdir -p regrid
for K in 512 1024; do
  timeout 1200 $NB $S run --data=st/s1_K$K.npz --p=0 --E=0 --zeros=4 --out=regrid/on_K$K.npz > regrid/on_K$K.log 2>&1
  timeout 1200 $NB $S run --data=st/s1_K$K.npz --p=0 --E=0 --zeros=4 --no-regrid --out=regrid/off_K$K.npz > regrid/off_K$K.log 2>&1
done
for m in two stretch; do
  timeout 1200 $NB $S run --data=st/s1_K512.npz --p=0 --E=0 --zeros=4 --mutate=$m --out=regrid/$m.npz > regrid/$m.log 2>&1
done

for f in regrid/*.log; do echo "== $f"; tail -n 3 $f | cut -c1-420; done
timeout 900 $PY $S dist --s1=st/s1_D12_M25_J130_a0.07.npz --s2=st/s2_D12.npz --like=st/like.npz regrid/*.npz
