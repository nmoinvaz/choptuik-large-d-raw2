set -uo pipefail
export RAYON_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd ~/Source/out-ringend || exit 2
PY=/home/nathan/Source/venv-1326s5/bin/python
S=/home/nathan/Worktrees/choptuik-large-d/ringend/solver/newmath/light_rays_higher.py
prev=r4/w2_3.75/D3.731250000000008.rts; cur=r4/w2_3.75/D3.75.rts
nice -n 10 $PY -u $S sample $cur --out=r4/samp --Nq=160 >> r4/s2_sample.log 2>&1
for to in 3.77 3.79 3.81; do
  d=r4/w3_$to
  nice -n 10 target/release/rtshoot walk $d $cur $prev --to=$to --step=0.02 --max_step=0.02 --min_step=0.004 --kc=80 --ks=80 --top=1e-9 > $d.log 2>&1
  new=$(ls $d/D*.rts 2>/dev/null | sort -V | tail -1)
  [ "$new" = "$d/$(basename $cur)" ] || [ -z "$new" ] && { echo "no new state at $to" >> r4/s2_chain3.log; break; }
  nice -n 10 $PY -u $S sample $new --out=r4/samp --Nq=160 >> r4/s2_sample.log 2>&1
  prev=$cur; cur=$new
  echo "stage $to done $(date -u +%H:%M) $new" >> r4/s2_chain3.log
done
echo chain done $(date -u +%H:%M) >> r4/s2_chain3.log
