#!/bin/bash
cd ~/Source/choptuik-coordinator-kit/next/count
export OPENBLAS_NUM_THREADS=1
P="nice -n 10 $HOME/Source/venv-i1239o/bin/python -B weakdss.py"
$P states/s3_D4_M128.rts --grid=c
$P states/s4_D4_M192.rts --grid=c
$P states/s4_D5_M128.rts --grid=c
$P states/s5_D6.rts --grid=c
$P states/s2_D4_M96.rts --grid=b
$P states/s1_D4_M48.rts --grid=b
$P states/s3_D4_M128.rts --grid=b
$P states/s4_D4_M192.rts --grid=b
