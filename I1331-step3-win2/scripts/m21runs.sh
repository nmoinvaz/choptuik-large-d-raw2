# solution 2 from the M = 21 state: data, the control to half a period and the two symmetry passes, one thread
PY=C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe
NB=D:/choptuik-1331control-venv/Scripts/python.exe
S=D:/choptuik-1331control/solver/matter/near_start.py
W=D:/choptuik-large-d-raw2/I1331-step3-win2/s2m21
mkdir -p $W
cp states/s2_D20.043653_M21.npz $W/state_s2_D20.043653_M21.npz
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for c in 4096 8192; do
  for k in init initpw; do
    cut=1.05,1.25
    if [ $k = initpw ]; then cut=1.2,1.4; fi
    timeout 900 $PY $S data --state=$W/state_s2_D20.043653_M21.npz --M=128 --j0=53 --cut=$cut --like=D:/choptuik-1331control-out/up2_D20.0437_M48.npz --cells=$c --out=$W/${k}_$c.npz > $W/${k}_$c.log 2>&1
    echo "${k}_$c exit $?"
  done
  timeout 3000 $NB $S evolve --init=$W/init_$c.npz --out=$W/in_$c.npz --kend=8 --threads=1 > $W/in_$c.log 2>&1
  echo "in_$c exit $?"
  timeout 3000 $NB $S evolve --init=$W/initpw_$c.npz --out=$W/ctrlpw_$c.npz --ray-k=30 --x0=1.15 --kend=8 --threads=1 > $W/ctrlpw_$c.log 2>&1
  echo "ctrlpw_$c exit $?"
  if [ $c = 4096 ]; then timeout 900 $NB $S gauge --control=$W/ctrlpw_4096.npz --dir=$W > $W/gauge.log 2>&1; echo "gauge exit $?"; fi
  for n in T scale; do bash run.sh run_gauge_${n}_$c $W/gauge_$n.npz $c $W $W; done
done
echo "m21runs done $(date -u '+%H:%M')"
