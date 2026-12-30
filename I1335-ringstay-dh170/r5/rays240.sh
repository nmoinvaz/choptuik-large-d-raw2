set -uo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Source/out-ringstay/r5 || exit 2
PY=/home/nathan/Source/venv-1326s5/bin/python
RE=/home/nathan/Worktrees/choptuik-large-d/ringstay/solver/newmath/ring_end.py
Q=/home/nathan/Source/out-ringstay/r4
nice -n 10 $PY -u $RE rays $Q/s1_240/D3.4685_nq240.npz $Q/s1_240/D3.483_nq240.npz $Q/s1_240/D3.49_nq240.npz \
  --x0=0.3646837559 --y0=-0.8672538317 --K=8 --rk4=1600 --own=$Q/s1_240/D3.46220703125_nq240.npz --out=rays_sol1_nq240.csv > rays_sol1_nq240.log 2>&1
echo "done 1 $? $(date -u +%H:%M)" >> chain.log
nice -n 10 $PY -u $RE rays $Q/s2_240/D3.74525_nq240.npz $Q/s2_240/D3.75_nq240.npz \
  --x0=0.2971396443 --y0=-0.6103331324 --K=8 --rk4=1600 --own=$Q/s2_240/D3.73925_nq240.npz --out=rays_sol2_nq240.csv > rays_sol2_nq240.log 2>&1
echo "done 2 $? $(date -u +%H:%M)" >> chain.log
