set -uo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Source/out-ringstay/r1 || exit 2
for D in 3.483 3.49; do nice -n 10 /home/nathan/Source/venv-1326s5/bin/python -u /home/nathan/Worktrees/choptuik-large-d/ringstay/solver/newmath/light_rays_higher.py sample w_up/D$D.rts --out=samp_up --Nq=160 > samp_$D.log 2>&1; done
echo sampled $(date -u +%H:%M) >> chain.log
