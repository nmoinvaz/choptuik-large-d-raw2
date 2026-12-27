cd ~/Source/out-1326math; mv tool4/capd.py tool4/need.py . ; mv tool4/s4_D12_M41_J600.txt st/; export RAYON_NUM_THREADS=8 OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=8; PY=~/Source/venv-1326k/bin/python; W="nice -n 10 $PY tool4/log_chain.py"; g() { grep "it \|^D\|Err" | cut -c1-150; }
$W solve st/s4_D12_M41_J600.txt 12 41:3x24+40:1.2:0.08:n1:0.4 --out=st/k4 --fine --show | g
B=st/k4_D12_M41_N3x24+40_1.2_0.08_n1.npz
$W solve $B 12 37:3x24+40:1.2:0.08:n1:0.4 --out=st/k5 --fine --show --it=6 | g
$W solve $B 12 45:3x24+40:1.2:0.08:n1:0.4 --out=st/k5 --fine --show --it=6 | g
for v in 24+24@41+24@41+40@41 24+24+24+40@41; do echo "== M 45 $v"; $W solve $B 12 45:$v:1.2:0.08:n1:0.4 --out=st/k5 --fine --show --it=6 | g; $PY capd.py $B st/k5_D12_M45_N${v}_1.2_0.08_n1.npz; done
