#!/bin/bash
# every new walk against its stored or C++ twin, point by point
cd /Users/nathan/Source/out-1336/lu
P=/Users/nathan/Source/venv-1326k/bin/python
T=stored/I361-361s4modes/res
run() { local name=$1; shift; printf '%s: ' "$name"; $P cmp_walk.py "$@"; echo "  exit=$?"; }
run s3_stored res/s3/walk_J30_M15_re-0.1to1.2 $T/ctl_walk_J30/walk_J30_M15_re-0.1to1.2
run s4_1.2_stored res/s4/walk_J96_M31_re-0.1to1.2 $T/s4_J96_M31/walk_J96_M31_re-0.1to1.2
run s4_whole_stored res/s4/walk_J96_M31_re-0.1tonorm $T/s4_J96_M31/walk_J96_M31_re-0.1tonorm
run s2_new_cpp res/s2_new/walk_J60_M31_re-0.1tonorm res/s2_old/walk_J60_M31_re-0.1tonorm
run s2_shift res/s2_new/walk_J60_M31_re-0.1tonorm res/s2_old/walk_J60_M31_re-0.1tonorm --mutate=shift
