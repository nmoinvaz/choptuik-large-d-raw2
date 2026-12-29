export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Worktrees/choptuik-large-d/findd/solver/inner_conv
PY=~/Source/venv-1336dd/bin/python
wait-arriba log /home/nathan/Source/out-findd/logs/spec_s5_35.5_J160_M25.log -p 'known modes off' --existing --timeout 120m
process-arriba kill --full run_s5b.sh
wait-arriba file /home/nathan/Source/out-findd/spec_s5_D35.5_J160_M25.json --timeout 10m
for D in 38 40.5 43 35.5; do
  nice -n 10 $PY mode_finite_dd.py winding /home/nathan/Source/out-findd/blocks/s5_D${D}_J160_M25 --spec=/home/nathan/Source/out-findd/spec_s5_D${D}_J160_M25.json --walk=0.5,0.25 --procs=5 > /home/nathan/Source/out-findd/logs/wind_s5_${D}_J160_M25.log 2>&1
done
for D in 38 40.5 43 35.5; do
  B=/home/nathan/Source/out-findd/blocks/s5_D${D}_J200_M25
  nice -n 10 $PY mode_finite_dd.py build /home/nathan/Source/out-findd/states/s5_D${D}_M49_J250_a0.065.txt --J=200 --M=25 --out=$B --procs=5 > /home/nathan/Source/out-findd/logs/build_s5_${D}_J200_M25.log 2>&1
  nice -n 10 $PY mode_finite_dd.py spectrum $B --list=/home/nathan/Source/out-findd/spec_s5_D${D}_J160_M25.json --procs=5 --out=/home/nathan/Source/out-findd/spec_s5_D${D}_J200_M25.json > /home/nathan/Source/out-findd/logs/spec_s5_${D}_J200_M25.log 2>&1
done
bash /home/nathan/Source/out-findd/run_s5d.sh
