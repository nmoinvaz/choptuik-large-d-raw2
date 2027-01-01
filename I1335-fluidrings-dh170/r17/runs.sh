#!/bin/sh
cd /home/nathan/Worktrees/choptuik-large-d/fluidring/solver/newmath
R=/home/nathan/Source/out-fluidring/r17
P=/home/nathan/Source/venv-1326s5/bin/python
A=/home/nathan/Source/out-fluidring/r1/arb_k13.json
run() { n=$1; shift; nice -n 10 $P -u -W ignore fluid_rings.py "$@" > $R/$n.log 2>&1; echo "exit $?" >> $R/$n.log; }
run solve solve --arb=$A
run solve_mut_q solve --mutate=q --arb=$A
run solve_mut_Lz solve --mutate=Lz --arb=$A
run profile profile
run controls controls
run controls_mut_flat controls --mutate=flat
run controls_mut_schw controls --mutate=schw
run controls_mut_planted controls --mutate=planted
run rays rays
run rays_mut_factor rays --mutate=factor
run solve_mut_Nw solve --mutate=Nw --arb=$A
run solve_mut_NV solve --mutate=NV --arb=$A
run solve_mut_Dt solve --mutate=Dt --arb=$A
echo done > $R/runs_done
