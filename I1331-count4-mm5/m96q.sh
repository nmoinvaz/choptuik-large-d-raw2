#!/bin/bash
# Newton steps on the M 96 state from a random vector, for each line "tag re im" of a queue file:
# three steps, and three more while the last step is above 1e-8. m96q.sh FOLDER QUEUE
cd /Users/nathan/Source/out-count4 || exit 2
export RAYON_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=1
P=/Users/nathan/Source/venv-1336dd/bin/python
d=$1
while read -r t x y; do
  $P -B rand.py $d/$t.start $x $y 1
  for r in 1 2 3; do
    echo "start $t round $r $(date -u '+%F %H:%M:%S')" >> $d/status.txt
    /usr/bin/time -l -o $d/$t.$r.rtime nice -n 10 ./in/rtl10 modes in/s4_M96.rts --vectors=$d/$t.start --refine=3 --out=$d/$t.vec < /dev/null > $d/$t.$r.refine 2> $d/$t.$r.rerr
    rc=$?
    echo "done $t round $r rc $rc $(date -u '+%F %H:%M:%S')" >> $d/status.txt
    cp $d/$t.$r.refine $d/$t.refine
    [ $rc = 0 ] || break
    $P -c 'import re,sys; sys.exit(0 if float(re.findall(r"last step ([0-9.e+-]+)", open(sys.argv[1]).read())[-1].rstrip(",")) <= 1e-8 else 1)' $d/$t.refine && break
    cp $d/$t.vec $d/$t.start
  done
  echo "tag done $t" >> $d/status.txt
done < "$2"
echo "queue done $2 $(date -u '+%F %H:%M:%S')" >> $d/status.txt
