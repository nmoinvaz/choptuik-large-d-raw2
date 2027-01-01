#!/bin/bash
# NAME NK MODES [KNOBS [SHAPE]]: solve at a tiny size of the shape, ramp it to 0.0585, then move the clock out
cd /Users/nathan/Worktrees/choptuik-large-d/wip-i1331-tune3 || exit 2
n=$1
common="--raw=WORK/dd/I1331-cascade_dd-dh610 --out=WORK/run"
export TUNE_PROCS=1
nice -n 10 /Users/nathan/Source/venv-1336dd/bin/python -u WORK/verbose2.py solve ${n}_s --sol=2 --nk=$2 --modes=$3 --shape=${5:-g0_10} --eps=0.005 --knobs=${4:-strength,g5_20,g4_50} --T=1,6 $common || exit 1
nice -n 10 /Users/nathan/Source/venv-1336dd/bin/python -u WORK/verbose2.py ramp $n --from=${n}_s --T=6 --to=0.0585 --step=0.005 --tol=5e-4 $common || exit 1
cp WORK/run/${n}_0.0585.json WORK/run/$n.json
nice -n 10 /Users/nathan/Source/venv-1336dd/bin/python -u WORK/verbose2.py solve $n --from=$n --sol=2 --nk=$2 --modes=$3 --shape=${5:-g0_10} --eps=0.0585 --knobs=${4:-strength,g5_20,g4_50} --T=12,18,24,30 $common
