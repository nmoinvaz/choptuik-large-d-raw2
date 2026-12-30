set -uo pipefail
export RAYON_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd ~/Source/out-ringend || exit 2
PY=/home/nathan/Source/venv-1326s5/bin/python
S=/home/nathan/Worktrees/choptuik-large-d/ringend/solver/newmath/light_rays_higher.py
nice -n 10 target/release/rtshoot walk r4/w4 in2/D3.731250000000008.rts r4/w2_3.75/D3.531250000000008.rts --to=3.75 --step=0.005 --max_step=0.005 --min_step=0.002 --kc=80 --ks=80 --top=1e-9 > r4/w4.log 2>&1
for f in $(ls r4/w4/D3.7[345]*.rts | sort -V); do
  case $f in *D3.731250000000008.rts) continue;; esac
  nice -n 10 $PY -u $S sample $f --out=r4/samp --Nq=160 >> r4/s2_sample.log 2>&1
done
echo walk4 done $(date -u +%H:%M) >> r4/s2_chain4.log
