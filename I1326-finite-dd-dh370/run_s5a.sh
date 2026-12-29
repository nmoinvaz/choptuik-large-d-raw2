export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd ~/Worktrees/choptuik-large-d/findd/solver/inner_conv
PY=~/Source/venv-1336dd/bin/python
wait-arriba log ~/Source/out-findd/logs/cmp_s4_30.log -p '(PASS|FAIL)' --timeout 90m
nice -n 10 $PY mode_finite_dd.py build ~/Source/rawpush-rt3/I1326-ninth-mm5/newton/nodes/s3b/s3_D24.4812_M33_J200_a0.08.txt --J=110 --M=33 --out=~/Source/out-findd/blocks/s3_D24.4812_J110_M33 --procs=5 > ~/Source/out-findd/logs/build_s3_24_J110_M33.log 2>&1
nice -n 10 $PY mode_finite_dd.py spectrum ~/Source/out-findd/blocks/s3_D24.4812_J110_M33 --shifts=0.5,1.45,2.05,2.29,2.76+0.9j --procs=5 --out=~/Source/out-findd/spec_s3_D24.4812_J110_M33.json > ~/Source/out-findd/logs/spec_s3_24_J110_M33.log 2>&1
nice -n 10 $PY mode_finite_dd.py compare ~/Source/out-findd/spec_s3_D24.4812_J110_M33.json --ref=1.445560,2.290089,2.050591,2.757021+0.897255j,2.757021-0.897255j --tol=2e-3 > ~/Source/out-findd/logs/cmp_s3_24.log 2>&1
nice -n 10 $PY mode_finite_dd.py build ~/Source/rawpush-rt3/I1326-ninth-mm5/newton/nodes/s4_m41f/s4_D38.9488_M41_J200_a0.07.txt --J=110 --M=33 --out=~/Source/out-findd/blocks/s4_D38.9488_J110_M33_term --procs=5 --mutate=term > ~/Source/out-findd/logs/build_s4_38_term.log 2>&1
nice -n 10 $PY mode_finite_dd.py spectrum ~/Source/out-findd/blocks/s4_D38.9488_J110_M33_term --shifts=0.5,1.56,2.07+0.24j,2.63+1.1j,3.23+1.88j --procs=5 --out=~/Source/out-findd/spec_s4_D38.9488_J110_M33_term.json > ~/Source/out-findd/logs/spec_s4_38_term.log 2>&1
nice -n 10 $PY mode_finite_dd.py compare ~/Source/out-findd/spec_s4_D38.9488_J110_M33_term.json --ref=1.56396,2.0679607+0.2401461j,2.0679607-0.2401461j,2.6278689+1.0987355j,2.6278689-1.0987355j,3.2296499+1.8847037j,3.2296499-1.8847037j --tol=2e-3 > ~/Source/out-findd/logs/cmp_s4_38_term.log 2>&1
echo "term control exit $?" >> ~/Source/out-findd/logs/cmp_s4_38_term.log
prev=~/Source/out-findd/spec_s5_D49.7935_J160_M25.json
for item in "46.9096:~/Source/rawpush-rt3/I1326-ninth-mm5/newton/nodes/s5e/s5_D46.9096_M41_J210_a0.065.txt" "46:~/Source/rawpush-rt3/I1326-ninth-mm5/newton/nodes/s5_d46/s5_D46_M49_J250_a0.065.txt" "43:~/Source/out-findd/states/s5_D43_M49_J250_a0.065.txt" "40.5:~/Source/out-findd/states/s5_D40.5_M49_J250_a0.065.txt" "38:~/Source/out-findd/states/s5_D38_M49_J250_a0.065.txt" "35.5:~/Source/out-findd/states/s5_D35.5_M49_J250_a0.065.txt"; do
  D=${item%%:*}; S=${item#*:}
  B=~/Source/out-findd/blocks/s5_D${D}_J160_M25
  nice -n 10 $PY mode_finite_dd.py build $S --J=160 --M=25 --out=$B --procs=5 > ~/Source/out-findd/logs/build_s5_${D}_J160_M25.log 2>&1
  nice -n 10 $PY mode_finite_dd.py spectrum $B --list=$prev --procs=5 --out=~/Source/out-findd/spec_s5_D${D}_J160_M25.json > ~/Source/out-findd/logs/spec_s5_${D}_J160_M25.log 2>&1
  prev=~/Source/out-findd/spec_s5_D${D}_J160_M25.json
done
