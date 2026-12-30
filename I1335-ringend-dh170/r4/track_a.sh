export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd ~/Source/out-ringend
nice -n 10 /home/nathan/Source/venv-1326s5/bin/python -u /home/nathan/Worktrees/choptuik-large-d/ringend/solver/newmath/ring_end.py track r4/samp/D3.731250000000008_nq160.npz r4/samp/D3.75_nq160.npz --guess=0.28630823:-0.528999313,0.323920136:-0.833395482 --out=r4/track_s2_a.csv > r4/track_s2_a.log 2>&1
echo "exit $?" >> r4/track_s2_a.log
