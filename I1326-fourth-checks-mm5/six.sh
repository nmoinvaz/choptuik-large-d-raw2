#!/bin/bash
# solution 4 at D 5 on 128 points with the noise levels to 1e-24, recorded for the table
cd ~/Source/out-s4rev; ~/Source/venv-1336dd/bin/python -B ~/Worktrees/choptuik-large-d/low4/solver/rt/rt_low.py fine s4 4 5 --exe=$HOME/Source/out-low4/rtl10 --threads=4 --nodes=0.048,0.165,0.28,0.385,0.49,0.595,0.7,0.8,0.91 --kc=256 --iter=16 --noise=1e-12,1e-16,1e-19,1e-22,1e-24 > six.log 2>&1; echo "six rc $? $(date -u +%H:%M)" > end6
