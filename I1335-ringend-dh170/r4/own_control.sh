export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd ~/Source/out-ringend
P="nice -n 10 /home/nathan/Source/venv-1326s5/bin/python /home/nathan/Worktrees/choptuik-large-d/ringend/solver/newmath/ring_end.py"
N=r1/samp/D3.46220703125_nq160.npz
$P rays r1/samp_up/D3.475_nq160.npz --x0=0.3646838 --y0=-0.867254 --K=2 --rk4=400 --own=$N --out=r4/own_ok.csv > r4/own_ok.log 2>&1; echo "exit $?" >> r4/own_ok.log
$P rays r1/samp_up/D3.475_nq160.npz --x0=0.3646838 --y0=-0.867254 --K=2 --rk4=400 --own=$N --out=r4/own_mut.csv --mutate=start > r4/own_mut.log 2>&1; echo "exit $?" >> r4/own_mut.log
