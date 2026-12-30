#!/bin/bash
# solution 3 from D 5.6 down to 4 on the logarithmic radius with the grids that solution 4 needed at the same echo length (12 to 13 harmonics per unit of the period, cut 0.7, uend 1.2)
cd ~/Source/out-wholed3 || exit 1; export RAYON_NUM_THREADS=9 OMP_NUM_THREADS=9 OPENBLAS_NUM_THREADS=9 VECLIB_MAXIMUM_THREADS=9 PYTHONUNBUFFERED=1
P="nice -n 10 $HOME/Source/venv-1336dd/bin/python -B"; C=$HOME/Worktrees/choptuik-large-d/wholed3/solver/inner_conv/log_chain.py
s() { D=$1; F=$2; G=$3; $P $C solve $F $D $G --fine --it=25 --out=st/r >> refine.log 2>&1; echo "refine $D rc $? $(date -u +%H:%M)" >> rc.txt; }
s 5.4 st/n_d3m81_D5.4_M81_N4x28+64_1.3_0.0045_n1.npz 109:9x25+41:1.2:0.0022:n1:0.7
s 5.3 st/f_D5.3_M81_N4x28+64_1.3_0.0045_n1.npz 109:9x25+41:1.2:0.0019:n1:0.7
s 5.5 st/r.jsonl 101:9x24+41:1.2:0.0026:n1:0.7
s 5.6 st/r.jsonl 101:9x24+41:1.2:0.003:n1:0.7
$P $C walk st/w 5.2,5.1,5,4.9,4.8,4.7,4.6,4.5,4.4,4.3,4.2,4.1,4 st/r.jsonl --fine --harm=13 --cut=0.7 --uend=1.2 --aim=1e-6 > walk.log 2>&1; echo "walk rc $? $(date -u +%H:%M)" >> rc.txt
date -u +%H:%M > end
