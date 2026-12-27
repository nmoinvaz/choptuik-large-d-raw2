#!/bin/bash
# solution 6: the return test at D 8.5 and D 9.4, once the rechecks have ended
cd ~/Source/out-1326low6; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6
~/.local/bin/wait-arriba file --interval 60s --timeout 3h ~/Source/out-1326low6/st6.rc || /opt/homebrew/bin/wait-arriba file --interval 60s --timeout 3h ~/Source/out-1326low6/st6.rc
for s in D9.4_M97_N28+28+28+28+28+42_1.2_0.0141 D8.5_M129_N25+25+25+25+25+25+24+24+48_1.2_0.00816; do
  /opt/homebrew/bin/gtimeout 5400 nice -n 10 ~/Source/venv-1328s4/bin/python -u tool20/log_inputs.py back "st/r6_${s}_n1.npz" --off=1e-5 --points=st/r6_points.jsonl; echo "rc $? $s $(date -u +%T)"
done > back6.log 2>&1
echo "end $(date -u +%T)" > back6.rc
