export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd ~/Source/out-ringend
PY=/home/nathan/Source/venv-1326s5/bin/python
W=/home/nathan/Worktrees/choptuik-large-d/ringend/solver/newmath
nice -n 10 $PY -u $W/light_rays_higher.py sample r4/w4/D3.73925.rts --out=r4/samp --Nq=240 >> r4/s2_sample.log 2>&1
nice -n 10 $PY -u $W/ring_end.py track r4/samp/D3.73925_nq240.npz --guess=0.2971396:-0.610333,0.3138944:-0.744293 --out=r4/track_s2_3.73925_nq240.csv > r4/track_s2_3.73925_nq240.log 2>&1
echo "exit $?" >> r4/track_s2_3.73925_nq240.log
