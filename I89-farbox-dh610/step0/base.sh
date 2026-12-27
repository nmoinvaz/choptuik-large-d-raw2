#!/bin/bash
# Step 0 baseline: block check on the small case, plan ellipse, one mutation of each
O=$HOME/Source/out-i89box/step0; P=$HOME/Source/venv-1326n/bin/python
C=$HOME/Source/raw-1331-push/I89-d100-dh170/centres/c70_57_70_100.npz; F=$HOME/Source/choptuik-large-d-raw2/I89-farblock-sprite/f70.pkl
cd $HOME/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv || exit 9
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
run() { n=$1; shift; s=$(date +%s); timeout 1800 nice -n 10 "$@" > $O/$n.log 2>&1; echo "$n rc $? $(( $(date +%s) - s )) s" >> $O/rc.txt; }
run check_base $P far_weighted_block.py check --center=$C --fields=$F &
run ellipse $P far_box_plan.py ellipse &
wait
run check_mut_gram $P far_weighted_block.py check --center=$C --fields=$F --mutate=gram &
run ellipse_mut $P far_box_plan.py ellipse --mutate=nofactor &
wait
echo done >> $O/rc.txt
