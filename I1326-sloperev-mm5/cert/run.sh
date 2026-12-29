#!/bin/bash
cd ~/wsloperev/solver/newmath
C=~/outsloperev/in/center/inf130.json
O=~/outsloperev/cert
ulimit -v 5500000
export OMP_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3
nice -n 10 ~/venv/bin/python front_slope_cert.py run $C --J=56 --M=41 --x=4/5 --k=2 --csv=$O/rerun.csv --out=$O/rerun.json > $O/stored.log 2>&1; echo "stored exit $?" >> $O/exits.txt
for f in 1 40 -40; do
  nice -n 10 ~/venv/bin/python review/front_slope/cert_scaled.py $f run $C --J=48 --M=41 --x=4/5 --k=2 --csv=$O/scaled.csv --out=$O/scaled_$f.json > $O/scaled_$f.log 2>&1; echo "scaled r1 x$f exit $?" >> $O/exits.txt
done
