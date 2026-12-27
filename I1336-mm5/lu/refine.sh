#!/bin/bash
# the note's --factor=dd refinement of solution 3 at (60, 31), new kernel then the C++ one
O=/Users/nathan/Source/out-1336/lu
for v in new:/Users/nathan/Worktrees/choptuik-large-d/wip-i1336-rust/solver/inner_conv old:$O/old_tree/solver/inner_conv; do
  k=${v%%:*}; cd "${v#*:}" || exit 1; s=$(date +%s)
  nice -n 10 gtimeout 2400 /Users/nathan/Source/venv-1326k/bin/python mode_second.py $O/centers/s3.json spectrum --prec=dd --lu=block --factor=dd --J=60 --M=31 --tj=0.7 --no_walk '--also=2.167013+1.149527j,2.757804+2.280365j' --claim=7 --out=$O/res/ref60_$k > $O/logs/ref60_$k.log 2>&1
  echo "exit=$? $k wall $(( $(date +%s)-s )) s | $(tail -n 2 $O/logs/ref60_$k.log | tr '\n' ' ')"
done
echo done=1
