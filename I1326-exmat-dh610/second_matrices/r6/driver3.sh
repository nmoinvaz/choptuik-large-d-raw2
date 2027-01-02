#!/bin/bash
# detached: the default-mode dd sweep behind the fast one, at most 12 procs at nice 19, compared block by block with the fast sweep
R=/home/nathan/Source/out-exmat
W=/home/nathan/Worktrees/choptuik-large-d/exmat/solver/rt
PY=/home/nathan/Source/venv-1236/bin/python
export PATH=$HOME/.local/bin:$PATH OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd $R/r6
C="--orbit $R/r1/orbit/orbit.npz --float $R/in/I1326-exist2/s2_n80_h3.npz --gdir $R/r4/groups --nc 550 --G 280 --k1 400"
GN=1e-15,1e-13,1e-12,1e-11,5.7e-11,1.5e-10,7.6e-8
OUT=$R/r6/sw_dd_def
st() { echo "$(date -u '+%Y-%m-%d %H:%M') driver3: $*" | tee -a driver.log; }
stop() { st "STOPPED: $1"; sed -i "s/^STATUS3:.*/STATUS3: stopped ($1), see driver.log/" NEXT.md; exit 1; }
ok() { sed -i "s/^STATUS3:.*/STATUS3: $1/" NEXT.md; st "$1"; }

ok "waiting for the fast sweep to end"
wait-arriba log -p "2 dd S \(ssum\)|STOPPED at step 1" driver.log || stop "wait"
tail -n 20 driver.log | grep -q "STOPPED at step 1" && stop "the fast sweep did not end (driver.sh stopped at step 1)"
mkdir -p $OUT; cp -n sw_dd/A.npy $OUT/A.npy
[ -f sw_dd_default/s253.npz ] && cp -n sw_dd_default/s253.npz $OUT/s253.npz
while true; do
  todo=$(for b in $(seq 0 279); do [ -f $OUT/$(printf 's%03d.npz' $b) ] || echo $b; done | head -24 | paste -sd, -)
  [ -z "$todo" ] && break
  ok "default-mode sweep, blocks $todo; $(ls $OUT/s???.npz 2>/dev/null | wc -l) of 280 done"
  nice -n 19 $PY $W/cone_matrix_dd.py sweep $C --cdir $R/r6/chain_dd --mode default --procs 12 --bs $todo --out $OUT >> sw_dd_def.log 2>&1 || stop "default sweep failed (sw_dd_def.log)"
  $PY $W/compare_dd_modes.py sw_dd $OUT --csv compare_modes.csv > compare_modes.log 2>&1 || stop "ALARM: the two modes differ by more than their bounds (compare_modes.log); nothing was changed, write it down"
done
ok "default sweep done, 280 blocks"
$PY $W/compare_dd_modes.py sw_dd $OUT --csv compare_modes.csv > compare_modes.log 2>&1 || stop "ALARM in the final comparison (compare_modes.log)"
nice -n 19 $PY $W/cone_matrix_dd.py ssum $C --cdir $R/r6/chain_dd --out $OUT --against $R/r6/sw_f --gn $GN > ssum_dd_def.log 2>&1 || stop "ssum_dd_def.log"
ok "DONE: default sweep, comparison and its ssum; read compare_modes.log, ssum_dd_def.log"
