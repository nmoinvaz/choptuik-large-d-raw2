#!/bin/bash
# pp_scan.sh: plain pulse, f64 light-ray edge, one run per amplitude
cd /home/nathan/Source/out-cutpick || exit 1
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 /home/nathan/Source/venv-1326k/bin/python -B w2/full.py plain_pulse.txt 0 none --in=in/cone --floor=1 --procs=4 --deltas=$1
