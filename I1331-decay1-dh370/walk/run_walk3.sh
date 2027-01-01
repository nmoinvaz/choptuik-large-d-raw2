#!/bin/bash
cd /home/nathan/Source/out-decay1/walk
export RAYON_NUM_THREADS=2 SOLVE_ARGS="it=30"
/home/nathan/Worktrees/choptuik-large-d/decay1/solver/newmath/decay1/walk_s1.sh . G1 s1_4.0_G1.txt 4 4.25 4.5 5 5.5 6 6.5 7 8 8.5 9 9.5 10 10.25 10.5 10.75 11 11.25 11.5 11.75 12 >> walk.out 2>&1
