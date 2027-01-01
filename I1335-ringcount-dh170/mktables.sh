#!/bin/bash
SOL=/home/nathan/Worktrees/choptuik-large-d-raw2/ringturn/I1326-five_low-dh370/sol
cd /home/nathan/Worktrees/choptuik-large-d/ringcount/solver/newmath
for D in 3.6 3.567 3.533 3.5 3.63 3.66; do
  /home/nathan/Source/venv-1326s5/bin/python flow_rings.py table $SOL/w5_${D}_G1.txt /home/nathan/Source/out-ringcount/met10/s5_${D}_G1.npz --w0=-10 --nc=400
done
echo ALLDONE
