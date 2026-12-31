#!/bin/bash
# sv.sh STATE...: for each state (path below out-s5walk, without .rts) the largest residual, the lowest singular values by
# double-double factors of the Jacobian, the size of the Newton step and what it does to Delta (rtl10 svals). One log each in svals/.
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=12
O=/Users/nathan/Source/out-s5walk
mkdir -p $O/svals
for s in "$@"; do
    log=$O/svals/${s//\//_}.log
    {
        date -u '+begin %Y-%m-%d %H:%M:%S'
        nice -n 10 gtimeout 1200 $O/bin/rtl10 svals $O/$s.rts --kc=256 --ks=320 --weak=4 --sweeps=4 2>&1
        echo "exit $?"
        date -u '+end %Y-%m-%d %H:%M:%S'
    } > "$log"
    echo "$s $(grep -h '^svals\|^step' "$log" | tr '\n' ' ')" >> $O/svals/all.txt
done
echo SVALS DONE
