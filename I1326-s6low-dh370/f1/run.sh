#!/bin/bash
# flow_period from the two RT states at D 7.2, on grids G1 and G2 (4 threads)
export PYTHONPATH=/home/nathan/Worktrees/choptuik-large-d/s6low/solver/newmath:/home/nathan/Worktrees/choptuik-large-d/s6low/solver/rt:/home/nathan/Worktrees/choptuik-large-d/s6low/solver:/home/nathan/Worktrees/choptuik-large-d/s6low PATH=$HOME/.local/bin:$HOME/.cargo/bin:$PATH OPENBLAS_NUM_THREADS=1 RAYON_NUM_THREADS=4
cd ~/Source/out-s6low/f1
F=~/Source/out-s6low/flowsrc/solver/newmath; P=$F/flow_period/target/release/flow_period; PY=/home/nathan/Source/venv-1326k/bin/python
for s in A B; do
  $PY $F/flow_period.py start ../r4/7.2$s/out.rts start_$s.txt --pieces=20 --bin=$P > start_$s.log 2>&1 || { echo "start $s exit $?" >> fail; continue; }
  for g in G1 G2; do
    if [ $g = G1 ]; then K="n0=20 nn=24 nf=18 k=50"; else K="n0=26 nn=30 nf=22 k=60"; fi
    echo "$P solve start_$s.txt sol_${s}_$g.txt $K" > cmd_${s}_$g
    /usr/bin/time -v nice -n 10 $P solve start_$s.txt sol_${s}_$g.txt $K > log_${s}_$g 2>&1
    echo "exit $? $(date -u +%H:%M)" > done_${s}_$g
  done
done
echo "all $(date -u +%H:%M)" > done
