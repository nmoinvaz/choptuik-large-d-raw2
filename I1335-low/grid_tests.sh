#!/bin/bash
cd ~/wlowrot/solver/inner_conv; export OPENBLAS_NUM_THREADS=1
O=~/outlowrot/I1335-low; BG=$O/bg; PY=~/venv/bin/python; ST=~/inlowrot/up70_D67.7422.npz; S10=~/inlowrot/up_D10.0000.npz
run() { echo "\$ $*"; ( set -o pipefail; ulimit -v 2500000; nice -n 10 "$@" 2>&1 | cut -c1-260 ); echo "exit $?"; }
run $PY mode_wave_grid.py flat
run $PY mode_wave_grid.py flat --mutate=parity
run $PY mode_wave_grid.py bgcheck $ST --nq=24 --bg=$BG
for nq in 4 6; do run $PY mode_wave_grid.py zero $ST --nq=$nq --mp=8 --bg=$BG --tol=1e-4; done
run $PY mode_wave_grid.py zero $S10 --nq=14 --mp=16 --bg=$BG --tol=1e-3
run $PY mode_wave_grid.py zero $S10 --nq=18 --mp=16 --bg=$BG --tol=1e-3
run $PY mode_wave_grid.py mp_monodromy $S10 --nq=18 --steps=150 --bg=$BG --type=tensor --l=0
for second in "" "--second"; do run $PY mode_wave_grid.py scan $S10 --nqs=10,12,14,16 --mp=12 --bg=$BG --parity=odd --l=0 $second; done
run $PY mode_wave_grid.py scan $ST --nqs=4,6,8,10 --mp=10 --bg=$BG --parity=odd --l=0 --second
run $PY mode_wave_grid.py flat --nq=14
