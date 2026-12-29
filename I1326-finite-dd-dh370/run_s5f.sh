export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Worktrees/choptuik-large-d/findd/solver/inner_conv
PY=~/Source/venv-1336dd/bin/python
for D in 38 40.5; do
  B=/home/nathan/Source/out-findd/blocks/s5_D${D}_J160_M33
  nice -n 10 $PY mode_finite_dd.py build /home/nathan/Source/out-findd/states/s5_D${D}_M49_J250_a0.065.txt --J=160 --M=33 --out=$B --procs=5 > /home/nathan/Source/out-findd/logs/build_s5_${D}_J160_M33.log 2>&1
  nice -n 10 $PY mode_finite_dd.py spectrum $B --list=/home/nathan/Source/out-findd/spec_s5_D${D}_J160_M25.json --procs=5 --out=/home/nathan/Source/out-findd/spec_s5_D${D}_J160_M33.json > /home/nathan/Source/out-findd/logs/spec_s5_${D}_J160_M33.log 2>&1
done
