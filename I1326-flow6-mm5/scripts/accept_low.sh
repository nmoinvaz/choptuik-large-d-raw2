#!/bin/bash
# accept_low.sh D THREADS: second grid against third grid; the walk's first-grid state only starts the solves
. /Users/nathan/Source/out-flow6/lib.sh; cd $O
D=$1; TH=${2:-4}; T="tol=1e-13"; PY=/Users/nathan/Source/venv-1326k/bin/python
W=/Users/nathan/Worktrees/choptuik-large-d/flow6
cp walk/s6_$D.txt sol/s6_$D.txt
one() { t=$1; shift; grep -q "^SOLVED" logs/$t.log 2>/dev/null && return; /usr/bin/time -l -o mem_$t.txt bash -c '. /Users/nathan/Source/out-flow6/lib.sh; run "$@"' _ $TH solve "$@" > logs/$t.log 2>&1
  echo "$(date -u +%H:%M) $t $(tail -1 logs/$t.log) peak $(awk '/maximum resident/{printf "%.2f GB", $1/1e9}' mem_$t.txt)"; }
one s6_${D}_G2 sol/s6_$D.txt sol/s6_${D}_G2.txt it=8 $G2 $T
one s6_${D}_G3 sol/s6_${D}_G2.txt sol/s6_${D}_G3.txt it=8 $G3 $T
dh=$(awk 'NR==3{printf "%.6f", 0.001*$1}' sol/s6_${D}_G2.txt)
one s6_${D}_G2_hup sol/s6_${D}_G2.txt sol/x_${D}_up.txt it=30 dh=$dh $G2 $T
one s6_${D}_G2_hdn sol/s6_${D}_G2.txt sol/x_${D}_dn.txt it=30 dh=-$dh $G2 $T
one s6_${D}_G2_cfl25 sol/s6_$D.txt sol/x_${D}_cfl.txt it=8 $G2 cfl=2.5 $T
echo "constraint $(run $TH constraint sol/s6_${D}_G3.txt | tail -1)"
RAYON_NUM_THREADS=1 $PY $W/solver/newmath/flow_period.py center sol/s6_${D}_G3.txt --bin=$P
echo "ACCEPT RUNS DONE $D"
