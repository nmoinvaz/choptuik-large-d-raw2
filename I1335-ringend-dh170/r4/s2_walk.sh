set -uo pipefail
export RAYON_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd ~/Source/out-ringend || exit 2
nice -n 10 target/release/rtshoot walk r4/s2_walk in2/D3.731250000000008.rts in2/D3.531250000000008.rts --to=3.80 --step=0.01 --max_step=0.01 --min_step=0.002 --kc=80 --ks=80 > r4/s2_walk.log 2>&1
echo walk done $(date -u +%H:%M) >> r4/s2_walk.log
for f in r4/s2_walk/D3.7*.rts r4/s2_walk/D3.8*.rts; do
  [ -e "$f" ] && nice -n 10 /home/nathan/Source/venv-1326s5/bin/python -u /home/nathan/Worktrees/choptuik-large-d/ringend/solver/newmath/light_rays_higher.py sample $f --out=r4/samp --Nq=160 >> r4/s2_sample.log 2>&1
done
echo sampled $(date -u +%H:%M) >> r4/s2_sample.log
