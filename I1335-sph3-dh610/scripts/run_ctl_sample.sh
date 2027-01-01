#!/bin/bash
# usage: run_ctl_sample.sh none|p|norm     solution 3 D 4.55 sample at nt 768, Nq 2400, then sw bg (a mutant must fail)
. /home/nathan/Source/out-sph3b/scripts/env.sh
R=$S/r3/ctl/sampler2; m=$1; a=""; [ $m != none ] && a="--mutate=$m"; cd $W
nice -n 10 $PY nonspherical_second.py sample $S/in/sph3/in/s3/f96_4.55.rts --out=$R --nt=768 --Nq=2400 $a > $R/sample_$m.log 2>&1
f=$(ls $R/f96_4.55*_nq2400.npz | grep -E "$( [ $m = none ] && echo 'f96_4.55_nq2400' || echo "_${m}_nq2400")")
nice -n 10 $PY nonspherical_second.py sw bg $f > $R/bg_$m.log 2>&1
echo "exit $?" >> $R/bg_$m.log
