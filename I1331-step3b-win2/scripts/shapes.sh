# usage: bash shapes.sh  (the shapes of solution 2's three modes and the two controls)
cd /d/choptuik-1331control-out/step3b
export PYTHONIOENCODING=utf-8 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P=C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe
R=D:/choptuik-1331control/solver/matter/rt_shape.py
for k in 1 2 3; do
  timeout 900 $P $R st/s2_d12_M48.rts s2/initpw_4096.npz r$k.bin --out=s2/shape_m$k.npz > s2/shape_m$k.log 2>&1 &
done
timeout 900 $P $R st/s2_d12_M48.rts s2/initpw_4096.npz r2.bin --mutate=rate:2.3 --out=s2/shape_rate.npz > s2/shape_rate.log 2>&1 &
timeout 900 $P $R st/s2_d12_M48.rts s2/initpw_4096.npz r2.bin --mutate=sign --out=s2/shape_sign.npz > s2/shape_sign.log 2>&1 &
wait
for k in m1 m2 m3 rate sign; do echo "== $k"; tail -n 5 s2/shape_$k.log; done
