set -uo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Source/out-ringstay/r2 || exit 2
PY=/home/nathan/Source/venv-1326s5/bin/python
RE=/home/nathan/Worktrees/choptuik-large-d/ringstay/solver/newmath/ring_end.py
N=$1; S=$2
if [ "$S" = 1 ]; then
  nice -n 10 $PY -u $RE rays /home/nathan/Source/out-ringstay/r1/samp_up/D3.4685_nq160.npz /home/nathan/Source/out-ringstay/r1/samp_up/D3.483_nq160.npz /home/nathan/Source/out-ringstay/r1/samp_up/D3.49_nq160.npz \
    --x0=0.3646837559 --y0=-0.8672538317 --K=8 --rk4=$N --own=/home/nathan/Source/out-ringend/r1/samp/D3.46220703125_nq160.npz --out=rays_sol1_N$N.csv > rays_sol1_N$N.log 2>&1
else
  nice -n 10 $PY -u $RE rays /home/nathan/Source/out-ringend/r4/samp/D3.74525_nq160.npz /home/nathan/Source/out-ringend/r4/samp/D3.75_nq160.npz \
    --x0=0.2971396443 --y0=-0.6103331324 --K=8 --rk4=$N --own=/home/nathan/Source/out-ringend/r4/samp/D3.73925_nq160.npz --out=rays_sol2_N$N.csv > rays_sol2_N$N.log 2>&1
fi
echo "done $S $N $? $(date -u +%H:%M)" >> chain.log
