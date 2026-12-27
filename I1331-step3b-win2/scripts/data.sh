# usage: bash data.sh  (initial data of solution 2 at D 12: in_N, cut 1.05,1.25, and initpw_N, cut 1.2,1.4)
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONIOENCODING=utf-8
PY=C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe
S=D:/choptuik-1331control/solver/matter/near_start.py
D=D:/choptuik-1331control-out/step3b/s2
mkdir -p $D
cp D:/choptuik-1331control-out/step3b/st/s2_D12_series.npz $D/state_s2_D12_M33.npz
for c in 2048 4096 8192; do
  for k in init initpw; do
    cut=1.05,1.25
    if [ $k = initpw ]; then cut=1.2,1.4; fi
    timeout 900 $PY $S data --state=$D/state_s2_D12_M33.npz --M=128 --j0=53 --cut=$cut --like=D:/choptuik-1331control-out/up2_D20.0437_M48.npz --cells=$c --out=$D/${k}_$c.npz > $D/${k}_$c.log 2>&1 &
  done
done
wait
for c in 2048 4096 8192; do echo "== $c"; tail -n 1 $D/initpw_$c.log; tail -n 1 $D/init_$c.log | head -c 200; echo; done
