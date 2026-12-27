#!/bin/bash
O=$HOME/Source/out-i89box/step1; P=$HOME/Source/venv-1326n/bin/python
C=$HOME/Source/raw-1331-push/I89-d100-dh170/centres/c70_57_70_100.npz; F=$HOME/Source/choptuik-large-d-raw2/I89-farblock-sprite/f70.pkl
cd $HOME/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv || exit 9
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
run() { n=$1; shift; s=$(date +%s); timeout 3000 nice -n 10 "$@" > $O/$n.log 2>&1; echo "$n rc $? $(( $(date +%s) - s )) s" >> $O/rc3.txt; }
run est_J12 $P far_box_bn.py estimate --center=$C --fields=$F --J=12 --M=7 --M2=21 --Lm=60 --N1=40 --J0=45 --out=$O/est_J12.json &
run est_J24 $P far_box_bn.py estimate --center=$C --fields=$F --J=24 --M=9 --M2=21 --Lm=60 --N1=60 --J0=45 --out=$O/est_J24.json &
run est_J45 $P far_box_bn.py estimate --center=$C --fields=$F --J=45 --M=17 --M2=41 --Lm=55 --N1=57 --J0=45 --out=$O/est_J45.json &
run est_J60 $P far_box_bn.py estimate --center=$C --fields=$F --J=60 --M=21 --M2=45 --Lm=59 --N1=72 --J0=60 --out=$O/est_J60.json &
wait
echo done >> $O/rc3.txt
