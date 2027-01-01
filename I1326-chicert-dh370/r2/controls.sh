#!/bin/bash
# controls of the 1/chi profile: every line: command, exit code, decisive line
cd ~/Worktrees/choptuik-large-d/chicert/solver/rt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-exb/bin/python
R1=/home/nathan/Source/out-chicert/r1
FL=/home/nathan/Source/out-lcert/ichi_float.npy
O=/home/nathan/Source/out-chicert/r2
F=$R1/ichi_a1.npz,$R1/ichi_a2.npz,$R1/ichi_b.npz,$R1/ichi_c.npz,$R1/ichi_d.npz,$R1/ichi_e.npz
c() { tag=$1; shift; nice -n 10 "$@" > $O/c_$tag.log 2>&1; echo "$tag | exit $? | $(tail -1 $O/c_$tag.log | cut -c1-230)"; }
c ichicert $PY l_cert.py ichicert $F --exist2 $R1 --ichi $FL --out $O/c_ichi_cert.npy
c ichicert_ichi99 $PY l_cert.py ichicert $F --exist2 $R1 --ichi $FL --out $O/c_ichi_mut.npy --mutate=ichi99
c ichicert_ics101 $PY l_cert.py ichicert $F --exist2 $R1 --ichi $FL --out $O/c_ichi_mut.npy --ics 1.01
c ichicert_gap $PY l_cert.py ichicert $R1/ichi_a1.npz,$R1/ichi_b.npz --exist2 $R1 --ichi $FL --out $O/c_ichi_mut.npy
c inputs $PY l_cert.py inputs --exist2 $R1 --exb /home/nathan/Source/out-u2rev/in/exb/I1326-exb-dh370 --parts all
c selftest $PY l_cert.py selftest --exist2 $R1
c run_ok $PY l_cert.py run --exist2 $R1 --ichi $R1/ichi_cert.npy --ics 1 --group 274,20,100 --per 10 --out $O/c_run_ok.jsonl
for s in 1 2.5 3 5; do c ics_$s $PY l_cert.py run --exist2 $R1 --ichi $R1/ichi_cert.npy --group 274,261 --per 10 --ics $s --out $O/c_ics_$s.jsonl; done
c profdiff $PY l_cert.py profdiff --exist2 $R1 --exb /home/nathan/Source/out-u2rev/in/I1326-exist2
c profdiff_pd $PY l_cert.py profdiff --exist2 $R1 --exb /home/nathan/Source/out-u2rev/in/I1326-exist2 --mutate=pd
