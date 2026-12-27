cd ~/Source/out-1326math; export RAYON_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1; PY=~/Source/venv-1326k/bin/python; W="nice -n 10 $PY tool4/log_chain.py"
[ -f st/k4_D12_M41_N3x24+40_1.2_0.08_n1.npz ] || $W solve st/s4_D12_M41_J600.txt 12 41:3x24+40:1.2:0.08:n1:0.4 --out=st/k4 --fine --show | grep "it \|^D" | cut -c1-200
$PY need.py st/k4_D12_M41_N3x24+40_1.2_0.08_n1.npz
for v in 24+24+24+40@37 24+24+24+40@31 24+24@37+24@37+40@37; do echo "== $v"; $W solve st/k4_D12_M41_N3x24+40_1.2_0.08_n1.npz 12 41:$v:1.2:0.08:n1:0.4 --out=st/k5 --fine --show --it=4 | grep "it \|^D" | cut -c1-200; done
