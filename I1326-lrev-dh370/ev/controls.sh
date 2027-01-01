#!/bin/bash
# Controls of l_review.py, run on the committed program. Each line of ev/controls.txt: the command, its last 3 lines, its exit code.
O=/home/nathan/Source/out-lrev; D=$O/data
P=/home/nathan/Source/venv-1326k/bin/python
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PATH=$HOME/.local/bin:$PATH
R="nice -n 10 $P solver/rt/l_review.py"
X="--exist2 $D/I1326-exist2"; OB="--orbit $D/I1326-exist2/s2_n80_h3.npz"; IC="--ichi $D/I1326-lcert-dh370/r4/ichi_float.npy"
C=$O/ctl.sh
$C $R run $X $IC --group 261 --n 500 --per 10 --save $O/log/rec261_n500.npz --floor 2.43
$C $R run $X $IC --group 261 --n 500 --per 10 --floor 2e4
$C $R run $X $IC --group 261 --n 500 --per 10 --mutate=smallell
$C $R run $X $IC --group 261 --n 500 --per 10 --mutate=sign
$C $R run $X $IC --group 261 --n 500 --per 10 --mutate=sign2
$C $R chain $X $OB $IC --group 261
$C $R chain $X $OB $IC --group 261 --mutate=sign
$C $R chain $X $OB $IC --group 261 --mutate=sign2
$C $R chain $X $OB $IC --group 261 --mutate=drop
$C $R chain $X $OB $IC --group 135
$C $R chain $X $OB $IC --group 135 --mutate=drop
$C $R sets $X $OB --parts 0,100,270,522
$C $R sets $X $OB --parts 0,100,270,522 --mutate=prof99
$C $R ball $X $OB $IC --group 261 --save $O/log/rec261_n500.npz --amp 1
$C $R ball $X $OB $IC --group 261 --save $O/log/rec261_n500.npz --amp 1e4
$C $R ball $X $OB $IC --group 261 --save $O/log/rec261_n500.npz --mutate=coefscale
$C $R conv --logs $O/log --theirs $D/I1326-lcert-dh370/r4 --group 261
$C $R conv --logs $O/log --theirs $D/I1326-lcert-dh370/r4 --group 135
