#!/bin/bash
# detached: dd sweep to its end, then its S, the kappa tail on 13 groups from the group files, extra, the closing numbers. Each step runs only if the one before passed.
R=/home/nathan/Source/out-exmat
W=/home/nathan/Worktrees/choptuik-large-d/exmat/solver/rt
PY=/home/nathan/Source/venv-1236/bin/python
export PATH=$HOME/.local/bin:$PATH OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd $R/r6
C="--orbit $R/r1/orbit/orbit.npz --float $R/in/I1326-exist2/s2_n80_h3.npz --gdir $R/r4/groups --nc 550 --G 280 --k1 400"
FL="--orbit $R/r1/orbit/orbit.npz --float $R/in/I1326-exist2/s2_n80_h3.npz"
GN=1e-15,1e-13,1e-12,1e-11,5.7e-11,1.5e-10,7.6e-8
NICE="nice -n 10"
st() { echo "$(date -u '+%Y-%m-%d %H:%M') $*" | tee -a driver.log; }
stop() { st "STOPPED at step $1: $2"; sed -i "s/^STATUS:.*/STATUS: stopped at step $1 ($2), see driver.log/" NEXT.md; exit 1; }
ok() { sed -i "s/^STATUS:.*/STATUS: $1/" NEXT.md; st "$1"; }
nblocks() { ls sw_dd/s???.npz 2>/dev/null | wc -l; }

ok "1 waiting for the dd sweep"
wait-arriba proc --full "cone_matrix_dd.py sweep" || stop 1 "wait"
for try in 1 2; do
  [ $(nblocks) -eq 280 ] && break
  st "sweep has $(nblocks) of 280 blocks, resuming with 14 procs"
  $NICE $PY $W/cone_matrix_dd.py sweep $C --cdir $R/r6/chain_dd --procs 14 --out $R/r6/sw_dd > sw_dd_resume$try.log 2>&1
done
[ $(nblocks) -eq 280 ] || stop 1 "dd sweep has $(nblocks) of 280 blocks"

ok "2 dd S (ssum)"
$NICE $PY $W/cone_matrix_dd.py ssum $C --cdir $R/r6/chain_dd --out $R/r6/sw_dd --against $R/r6/sw_f --gn $GN > ssum_dd.log 2>&1 || stop 2 "ssum_dd.log"
[ -f sw_dd/S.json ] || stop 2 "no S.json"
same() { jq -e --argjson f $1 '((.S_float * $f / .float64_S) - 1 | fabs) < 1e-4' sw_dd/S.json > /dev/null; }
same 1 || stop 2 "dd S_float differs from the float64 sweep's by more than 1e-4 (a discrepancy to report, not to fix)"
same 0.5 && stop 2 "control: a halved S_float passed the comparison"
st "dd S_float agrees with the float64 sweep within 1e-4, and the halved control fails it, as it must"

ok "3 kappa on 13 groups from the group files"
$NICE $PY $W/cone_transport.py tail $FL --gdir $R/r4/groups 0 20 60 100 120 140 160 180 200 220 240 253 279 > tail_new.log 2>&1 || stop 3 "tail_new.log"
$NICE $PY $W/cone_transport.py chain $FL --ages 80 --out $R/r6/vchain_new.npy > chain_new.log 2>&1 || stop 3 "chain_new.log"
$NICE $PY $W/cone_transport.py kappa $R/r6/vchain_new.npy tail_new.log > kappa_new.log 2>&1 || stop 3 "kappa_new.log"

ok "4 waiting for Z1"
wait-arriba proc --full "cone_matrix.py z1" || stop 4 "wait"
[ -f z1/z1.json ] || stop 4 "no z1/z1.json (see z1.log)"

ok "5 extra (float64, the worst blocks of the dd S)"
cs=$(jq -r '[.worst_c, .worst_c_rows, 140, 279] | unique | map(tostring) | join(",")' sw_dd/S.json)
$NICE $PY $W/cone_matrix.py extra $C --cdir $R/r6/chain_f --cs $cs --out $R/r6/extra.json > extra.log 2>&1 || stop 5 "extra.log"

ok "6 closing numbers"
mkdir -p close; cp sw_dd/S.json close/S.json; cp z1/z1.json close/z1.json; cp sw_f/scheck.json close/scheck.json
CL="close $C --cdir $R/r6/chain_f --out $R/r6/close --mult $R/r6/mult.json --ball $R/r1/ball_s2_g280.log --interp $R/r1/interp.json --tlog $R/r6/tlog_b.log"
$NICE $PY $W/cone_matrix.py $CL --extra $R/r6/extra.json > close_dd.log 2>&1; rc=$?
echo "close exit $rc" >> close_dd.log
$NICE $PY $W/cone_matrix.py $CL --extra $R/r6/extra.json --mutate=halved > close_dd_halved.log 2>&1 && stop 6 "control --mutate=halved exited 0"
st "close exit $rc (the closing test's own verdict; the control exits nonzero as it must)"
ok "DONE: all steps ran, close exit $rc; read close_dd.log, ssum_dd.log, kappa_new.log, extra.log"
