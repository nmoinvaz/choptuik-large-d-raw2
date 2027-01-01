#!/bin/bash
cd /home/nathan/Worktrees/choptuik-large-d/chicert/solver/rt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
V="/home/nathan/Source/venv-exb/bin/python cone_defect.py verify data/exist2_orbit.json --bar 1e-26"
case $1 in
 a1) $V --first 0 --last 40 --extra 160:16:80 --ichi /home/nathan/Source/out-chicert/r1/ichi_a1.npz --profiles /home/nathan/Source/out-chicert/r1/prof_a1.npz --csv /home/nathan/Source/out-chicert/r1/a1.csv ;;
 a2) $V --first 40 --last 73 --extra 160:16:80 --ichi /home/nathan/Source/out-chicert/r1/ichi_a2.npz --profiles /home/nathan/Source/out-chicert/r1/prof_a2.npz --csv /home/nathan/Source/out-chicert/r1/a2.csv ;;
 b) $V --first 73 --last 104 --extra 100:10:60 --ichi /home/nathan/Source/out-chicert/r1/ichi_b.npz --profiles /home/nathan/Source/out-chicert/r1/prof_b.npz --csv /home/nathan/Source/out-chicert/r1/b.csv ;;
 cd) $V --first 104 --last 118 --extra 160:16:80 --ichi /home/nathan/Source/out-chicert/r1/ichi_c.npz --profiles /home/nathan/Source/out-chicert/r1/prof_c.npz --csv /home/nathan/Source/out-chicert/r1/c.csv > /home/nathan/Source/out-chicert/r1/c.log 2>&1
     $V --first 118 --last 129 --extra 240:24:100 --ichi /home/nathan/Source/out-chicert/r1/ichi_d.npz --profiles /home/nathan/Source/out-chicert/r1/prof_d.npz --csv /home/nathan/Source/out-chicert/r1/d.csv ;;
 e) $V --first 129 --last 140 --extra 240:24:100 --ichi /home/nathan/Source/out-chicert/r1/ichi_e.npz --profiles /home/nathan/Source/out-chicert/r1/prof_e.npz --csv /home/nathan/Source/out-chicert/r1/e.csv ;;
esac
