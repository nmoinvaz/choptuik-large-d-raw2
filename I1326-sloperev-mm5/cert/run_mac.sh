#!/bin/sh
# stored J56 run, then the r1 term times 1, 40 and -40 at J48 (cert_scaled.py); one thread
export PATH=/opt/homebrew/bin:$HOME/.local/bin:$PATH
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
W=/Users/nathan/Worktrees/choptuik-large-d/sloperev/solver/newmath
C=/Users/nathan/Source/out-sloperev/in/center/inf130.json
O=/Users/nathan/Source/out-sloperev/cert
PY=/Users/nathan/Source/venv-1326k/bin/python
cd $W
rm -f $O/exits_mac.txt $O/rerun.csv $O/scaled.csv
nice -n 10 /usr/bin/time -l $PY front_slope_cert.py run $C --J=56 --M=41 --x=4/5 --k=2 --csv=$O/rerun.csv --out=$O/rerun.json > $O/stored_mac.log 2>&1
echo "stored J56 exit $?" >> $O/exits_mac.txt
for f in 1 40 -40; do
  nice -n 10 $PY review/front_slope/cert_scaled.py $f run $C --J=48 --M=41 --x=4/5 --k=2 --csv=$O/scaled.csv --out=$O/scaled_$f.json > $O/scaled_$f.log 2>&1
  echo "scaled r1 x$f J48 exit $?" >> $O/exits_mac.txt
done
date -u '+done %Y-%m-%d %H:%M' >> $O/exits_mac.txt
