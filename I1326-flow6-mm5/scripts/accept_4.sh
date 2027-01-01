#!/bin/bash
# D 4: second grid on 9 threads, then the third grid and both moved starts side by side on 3 each, then cfl 2.5 on 9
. /Users/nathan/Source/out-flow6/lib.sh; cd $O
T="tol=1e-13"; PY=/Users/nathan/Source/venv-1326k/bin/python; W=/Users/nathan/Worktrees/choptuik-large-d/flow6
cp walk/s6_4.txt sol/s6_4.txt
one() { th=$1; t=$2; shift 2; grep -q "^SOLVED" logs/$t.log 2>/dev/null && return; /usr/bin/time -l -o mem_$t.txt bash -c '. /Users/nathan/Source/out-flow6/lib.sh; run "$@"' _ $th solve "$@" > logs/$t.log 2>&1
  echo "$(date -u +%H:%M) $t $(tail -1 logs/$t.log) peak $(awk '/maximum resident/{printf "%.2f GB", $1/1e9}' mem_$t.txt)"; }
one 9 s6_4_G2 sol/s6_4.txt sol/s6_4_G2.txt it=8 $G2 $T
dh=$(awk 'NR==3{printf "%.6f", 0.001*$1}' sol/s6_4_G2.txt)
one 3 s6_4_G3 sol/s6_4_G2.txt sol/s6_4_G3.txt it=8 $G3 $T &
one 3 s6_4_G2_hup sol/s6_4_G2.txt sol/x_4_up.txt it=30 dh=$dh $G2 $T &
one 3 s6_4_G2_hdn sol/s6_4_G2.txt sol/x_4_dn.txt it=30 dh=-$dh $G2 $T &
wait
one 8 s6_4_G2_cfl25 sol/s6_4.txt sol/x_4_cfl.txt it=8 $G2 cfl=2.5 $T
echo "constraint $(run 8 constraint sol/s6_4_G3.txt | tail -1)"
RAYON_NUM_THREADS=1 $PY $W/solver/newmath/flow_period.py center sol/s6_4_G3.txt --bin=$P
RAYON_NUM_THREADS=1 $PY ident/probe.py sol/s6_4_G3.txt
echo "ACCEPT RUNS DONE 4"
