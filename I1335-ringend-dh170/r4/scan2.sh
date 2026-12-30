export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd ~/Source/out-ringend
nice -n 10 /home/nathan/Source/venv-1326s5/bin/python -u /home/nathan/Worktrees/choptuik-large-d/ringend/solver/newmath/ring_end.py track r4/samp/D3.74525_nq160.npz --scan=1 --out=r4/track_s2_scan3745.csv > r4/track_s2_scan3745.log 2>&1
echo "exit $?" >> r4/track_s2_scan3745.log
