#!/bin/bash
# cone check and its two mutations, one after another
R=/home/nathan/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv
P=/home/nathan/Source/venv-1326n/bin/python
PY7=/home/nathan/Worktrees/choptuik-large-d-raw2-i89farbox/I89-boxjoin-sprite/centers/test_poly7.json
cd $R
for m in plain nochange nodes; do
  a=""; [ $m != plain ] && a="--mutate=$m"
  timeout 1500 nice -n 10 $P far_box_cone.py check $PY7 --tmp=/home/nathan/Source/out-i89box/partE/cone_check_tmp $a > /home/nathan/Source/out-i89box/partE/cone_check_$m.log 2>&1
  echo "check $m rc $?" >> /home/nathan/Source/out-i89box/partE/cone_check.rc
done
