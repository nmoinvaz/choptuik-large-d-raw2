# usage: sample_track.sh STATEFILE GUESS OUTCSV : samples a state and tracks the two rings from GUESS
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd ~/Source/out-ringend
PY=/home/nathan/Source/venv-1326s5/bin/python
W=/home/nathan/Worktrees/choptuik-large-d/ringend/solver/newmath
nice -n 10 $PY -u $W/light_rays_higher.py sample $1 --out=r4/samp --Nq=160 >> r4/s2_sample.log 2>&1
b=$(basename $1 .rts)
nice -n 10 $PY -u $W/ring_end.py track r4/samp/${b}_nq160.npz --guess=$2 --out=$3 > ${3%.csv}.log 2>&1
echo "exit $?" >> ${3%.csv}.log
