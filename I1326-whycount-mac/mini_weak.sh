#!/bin/bash
cd ~/Source/choptuik-1326count
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
P="nice -n 10 $HOME/Source/venv-1326t/bin/python -B solver/newmath/why_count.py weak"
S=~/Source/out-count/states O=~/Source/out-count/weak
r() { $P $S/$1 $2 --grid=$3 --keeps=$4 --out=$O/$5_$3.csv; }
r s1_D4_M48.rts 1 c 18,16,14 s1_4
r s2_D4_M96.rts 2 c 18,16,14 s2_4
r s3_D4_M128.rts 3 c 18,16,14 s3_4
r s4_D4_M192.rts 4 c 18,16,14 s4_4
r s1_D4_M48.rts 1 b 20,18,16 s1_4
r s2_D4_M96.rts 2 b 20,18,16 s2_4
r s3_D4_M128.rts 3 b 20,18,16 s3_4
r s4_D4_M192.rts 4 b 20,18,16 s4_4
r I1335-waves2-surface_in_s2rt_D3.531250000000008.rts 2 c 18,16,14 s2_3.5
r s3_D3.5.rts 3 c 18,16,14 s3_3.5
r s4_D3.5.rts 4 c 18,16,14 s4_3.5
r s4_D4.4.rts 4 c 18,16,14 s4_4.4
r s3_D5.rts 3 c 18,16,14 s3_5
r s4_D5_M128.rts 4 c 18,16,14 s4_5
r s4_D5_M128.rts 4 a 23,20,17 s4_5
r s4_D4.4.rts 4 a 23,20,17 s4_4.4
r I1326-whole-d-dh170_at_s2_D6_M96.rts 2 c 18,16,14 s2_6
echo done
