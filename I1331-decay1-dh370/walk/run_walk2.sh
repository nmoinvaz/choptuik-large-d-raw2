#!/bin/bash
cd /home/nathan/Source/out-decay1/walk
export RAYON_NUM_THREADS=2
/home/nathan/Worktrees/choptuik-large-d/decay1/solver/newmath/decay1/walk_s1.sh . G1 s1_4.0_G1.txt 4 4.25 4.5 5 5.5 6 6.5 7 8 8.5 9 9.5 10 10.5 11 11.5 12
