#!/bin/bash
cd ~/wlowrot/solver/inner_conv; export OPENBLAS_NUM_THREADS=1
O=~/outlowrot/I1335-low; BG=$O/bg; PY=~/venv/bin/python; I=~/inlowrot
run() { echo "\$ $*"; ( set -o pipefail; ulimit -v 2500000; nice -n 10 "$@" 2>&1 | cut -c1-260 ); echo "exit $?"; }
for f in up_D10.0000 lift1231_D8.0000_M96 lift1231_D6.0000_M96 lift1231_D5.0000_M96 d4hm_D4.0000_M96; do
  run $PY mode_wave_grid.py scan $I/$f.npz --nqs=12,14,16 --mp=12 --bg=$BG --parity=odd --l=0 --second
  run $PY mode_wave_grid.py scan $I/$f.npz --nqs=12,14,16 --mp=12 --bg=$BG --parity=even --l=2 --second --type=tensor --target=-2
  run $PY mode_wave_grid.py scan $I/$f.npz --nqs=12,14,16 --mp=12 --bg=$BG --parity=even --l=2 --second --type=vector --target=-1
done
