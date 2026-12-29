export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd ~/Worktrees/choptuik-large-d/findd/solver/inner_conv
PY=~/Source/venv-1336dd/bin/python
wait-arriba log ~/Source/out-findd/logs/spec_s5_35.5_J160_M25.log -p 'known modes off' --existing --timeout 120m
process-arriba kill --full run_s5b.sh
wait-arriba file ~/Source/out-findd/spec_s5_D35.5_J160_M25.json --timeout 10m
for D in 38 40.5 43 35.5; do
  nice -n 10 $PY mode_finite_dd.py winding ~/Source/out-findd/blocks/s5_D${D}_J160_M25 --spec=~/Source/out-findd/spec_s5_D${D}_J160_M25.json --walk=0.5,0.25 --procs=5 > ~/Source/out-findd/logs/wind_s5_${D}_J160_M25.log 2>&1
done
for D in 38 40.5 43 35.5; do
  B=~/Source/out-findd/blocks/s5_D${D}_J200_M25
  nice -n 10 $PY mode_finite_dd.py build ~/Source/out-findd/states/s5_D${D}_M49_J250_a0.065.txt --J=200 --M=25 --out=$B --procs=5 > ~/Source/out-findd/logs/build_s5_${D}_J200_M25.log 2>&1
  nice -n 10 $PY mode_finite_dd.py spectrum $B --list=~/Source/out-findd/spec_s5_D${D}_J160_M25.json --procs=5 --out=~/Source/out-findd/spec_s5_D${D}_J200_M25.json > ~/Source/out-findd/logs/spec_s5_${D}_J200_M25.log 2>&1
done
bash ~/Source/out-findd/run_s5d.sh
