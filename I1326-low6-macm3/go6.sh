#!/bin/bash
# solution 6 below D 9.4: D - 3 down by a factor 0.95 a point
cd ~/Source/out-1326low6; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=5 OMP_NUM_THREADS=5 OPENBLAS_NUM_THREADS=5
nice -n 10 ~/Source/venv-1328s4/bin/python -u tool10/log_chain.py walk st/r6 9.1,8.8,8.5,8.25,8,7.75,7.5,7.3,7.1,6.9 st/r6.jsonl --exact --harm=14 --fill=1.4 > go6.log 2>&1
echo "rc $?" > go6.rc
