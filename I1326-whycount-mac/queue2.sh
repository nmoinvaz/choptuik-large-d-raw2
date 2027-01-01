#!/bin/bash
cd ~/Source/choptuik-coordinator-kit/next/count
export OPENBLAS_NUM_THREADS=1
P="nice -n 10 $HOME/Source/venv-i1239o/bin/python -B weakdss2.py --grid=c --keeps=12,14,16,18"
$P states/s3_D3.5.rts
$P states/s3_D3.75.rts
$P states/s3_D5.rts
$P states/s3_D7.rts
$P states/s2_D7.rts
$P states/s4_D4.4.rts
$P states/s4_D5_M128.rts
$P states/s4_D4_M192.rts
nice -n 10 $HOME/Source/venv-i1239o/bin/python -B weakdss2.py --grid=a --keeps=14,17,20,23 states/s4_D4_M192.rts
