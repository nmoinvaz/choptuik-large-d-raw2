set -uo pipefail
export RAYON_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd ~/Source/out-ringend || exit 2
PY=/home/nathan/Source/venv-1326s5/bin/python
S=/home/nathan/Worktrees/choptuik-large-d/ringend/solver/newmath/light_rays_higher.py
prev=in2/D3.531250000000008.rts; cur=in2/D3.731250000000008.rts
for to in 3.75 3.77 3.79 3.81; do
  d=r4/w2_$to
  nice -n 10 target/release/rtshoot walk $d $cur $prev --to=$to --step=0.02 --max_step=0.02 --min_step=0.004 --kc=80 --ks=80 --top=1e-9 > $d.log 2>&1
  last=$(ls -t $d/*.rts 2>/dev/null | head -1)
  [ -z "$last" ] && { echo "no state at $to" >> r4/s2_chain.log; break; }
  nice -n 10 $PY -u $S sample $last --out=r4/samp --Nq=160 >> r4/s2_sample.log 2>&1
  prev=$cur; cur=$last
  echo "stage $to done $(date -u +%H:%M) $last" >> r4/s2_chain.log
done
echo chain done $(date -u +%H:%M) >> r4/s2_chain.log
