#!/bin/bash
# after the last group: hashes, chains, normalization check, dd sweep and float64 sweep in parts, S, multipliers. Stops at the first failure.
R=/home/nathan/Source/out-exmat
W=/home/nathan/Worktrees/choptuik-large-d/exmat/solver/rt
PY=/home/nathan/Source/venv-1236/bin/python
export PATH=$HOME/.local/bin:$PATH
C="--orbit $R/r1/orbit/orbit.npz --float $R/in/I1326-exist2/s2_n80_h3.npz --gdir $R/r4/groups --nc 550 --G 280 --k1 400"
cd $R/r6
step() { echo "$(date -u +%H:%M) $*"; }
wait-arriba proc --full "r4/run_groups.sh" || exit 1
n=$(ls $R/r4/groups/g*.json | wc -l); [ $n -eq 280 ] || { step "only $n groups"; exit 1; }
step "groups done"
(cd $R/r4/groups && sha256sum g*.npz > ../groups.sha256)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
nice -n 10 $PY $W/cone_matrix.py chain --gdir $R/r4/groups --cdir $R/r6/chain_f --G 280 > chain_f.log 2>&1 || { step "chain_f failed"; exit 1; }
nice -n 10 $PY $W/cone_matrix_dd.py chain --gdir $R/r4/groups --cdir $R/r6/chain_dd --G 280 > chain_dd.log 2>&1 || { step "chain_dd failed"; exit 1; }
step "chains done"
nice -n 10 $PY $W/cone_matrix_dd.py normcheck --cdir $R/r6/chain_dd > normcheck.log 2>&1 || { step "normcheck failed"; exit 1; }
nohup setsid nice -n 10 $PY $W/cone_matrix_dd.py sweep $C --cdir $R/r6/chain_dd --procs ${DDPROCS:-14} --out $R/r6/sw_dd > sw_dd.log 2>&1 < /dev/null &
step "dd sweep started"
nice -n 10 $PY $W/cone_matrix.py sweep $C --cdir $R/r6/chain_f --procs ${FPROCS:-4} --out $R/r6/sw_f > sw_f.log 2>&1 || { step "sweep f failed"; exit 1; }
step "float64 sweep done"
nice -n 10 $PY $W/cone_matrix.py ssum $C --cdir $R/r6/chain_f --out $R/r6/sw_f > ssum_f.log 2>&1 || { step "ssum f failed"; exit 1; }
nice -n 10 $PY $W/cone_matrix.py scheck $C --cdir $R/r6/chain_f --out $R/r6/sw_f > scheck_f.log 2>&1 || { step "scheck failed"; exit 1; }
step "S float64 done"
nice -n 10 $PY $W/cone_matrix.py mult $C --cdir $R/r6/chain_f --out $R/r6/mult.json > mult.log 2>&1 || { step "mult failed"; exit 1; }
step "pipeline done (Z1 and the dd S are next)"
