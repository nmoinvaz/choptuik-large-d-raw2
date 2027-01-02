#!/bin/bash
# S assembled twice (float64 sweep): the groups 8, 9, 83, 252 all with 14 nodes (A) and all with 8 nodes (B), the other groups as in r4/groups
R=/home/nathan/Source/out-exmat
W=/home/nathan/Worktrees/choptuik-large-d/exmat/solver/rt
PY=/home/nathan/Source/venv-1236/bin/python
export PATH=$HOME/.local/bin:$PATH OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd $R/r6
wait-arriba log -p "S float64 done" pipeline.log || exit 1
for v in A B; do
  d=$R/r6/g_$v; mkdir -p $d
  for f in $R/r4/groups/g???.npz $R/r4/groups/g???.json; do ln -sf $f $d/; done
done
# 14 nodes (A) and 8 nodes (B) of each of the four groups
ln -sf $R/r4/groups/g008.npz g_A/g008.npz; ln -sf $R/r4/groups/g008.json g_A/g008.json
ln -sf $R/r4/groups/g009.npz g_A/g009.npz; ln -sf $R/r4/groups/g009.json g_A/g009.json
ln -sf $R/r5/n14_c83/g083.npz g_A/g083.npz; ln -sf $R/r5/n14_c83/g083.json g_A/g083.json
ln -sf $R/r5/n14_c252/g252.npz g_A/g252.npz; ln -sf $R/r5/n14_c252/g252.json g_A/g252.json
ln -sf $R/r5/n8_c8/g008.npz g_B/g008.npz; ln -sf $R/r5/n8_c8/g008.json g_B/g008.json
ln -sf $R/r5/n8_c9/g009.npz g_B/g009.npz; ln -sf $R/r5/n8_c9/g009.json g_B/g009.json
ln -sf $R/r5/n8_c83/g083.npz g_B/g083.npz; ln -sf $R/r5/n8_c83/g083.json g_B/g083.json
ln -sf $R/r5/n8_c252/g252.npz g_B/g252.npz; ln -sf $R/r5/n8_c252/g252.json g_B/g252.json
for v in A B; do
  C="--orbit $R/r1/orbit/orbit.npz --float $R/in/I1326-exist2/s2_n80_h3.npz --gdir $R/r6/g_$v --nc 550 --G 280 --k1 400"
  nice -n 10 $PY $W/cone_matrix.py chain --gdir $R/r6/g_$v --cdir $R/r6/chain_$v --G 280 > chain_$v.log 2>&1 || exit 1
  nice -n 10 $PY $W/cone_matrix.py sweep $C --cdir $R/r6/chain_$v --procs ${FPROCS:-4} --out $R/r6/sw_$v > sw_$v.log 2>&1 || exit 1
  nice -n 10 $PY $W/cone_matrix.py ssum $C --cdir $R/r6/chain_$v --out $R/r6/sw_$v > ssum_$v.log 2>&1 || exit 1
  echo "$(date -u +%H:%M) S $v done"
done
$PY - <<'PYEOF'
import json
a=json.load(open('sw_A/S.json')); b=json.load(open('sw_B/S.json'))
print('S float, 14 nodes', a['S_float'], '8 nodes', b['S_float'], 'relative difference', abs(a['S_float']/b['S_float']-1))
PYEOF
