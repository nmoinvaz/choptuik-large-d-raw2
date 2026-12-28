#!/bin/bash
# five enclosures of the fields (X 1.02, SG 0.2 as far_box_node.enclose's F), one thread each
cd /home/nathan/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv || exit 9
P=$HOME/Source/venv-1326n/bin/python; O=$HOME/Source/out-i89box/partE/dn; S=$HOME/Source/out-i89box/states
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for D in 100 115 130 150 175; do
  if [ -f $O/c33_D$D.npz ]; then c=$O/c33_D$D.npz; else c=$S/m33_$D.npz; fi
  e=$($P -c "print(repr(1/($D-2)))")
  nice -n 10 timeout 3300 $P -u far_box_pilot.py enclose --center=$c --ere=$e --N=200 --L=160 --X=1.02 --SG=0.2 --out=$O/f_D$D.pkl > $O/f_D$D.log 2>&1 &
done
wait
echo "enc5 done $(date -u +%T)" >> $O/enc5.rc
