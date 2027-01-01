#!/bin/bash
# controls of l_cert.py; every line: command, exit code, decisive line
cd ~/Worktrees/choptuik-large-d/lcert/solver/rt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-exb/bin/python
E2=/home/nathan/Source/out-u2rev/in/I1326-exist2
XB=/home/nathan/Source/out-u2rev/in/exb/I1326-exb-dh370
O=/home/nathan/Source/out-lcert/r4
c() { tag=$1; shift; nice -n 10 "$@" > $O/c_$tag.log 2>&1; echo "$tag | exit $? | $(tail -1 $O/c_$tag.log | cut -c1-230)"; }
c inputs $PY l_cert.py inputs --exist2 $E2 --exb $XB --parts all
c inputs_prof99 $PY l_cert.py inputs --exist2 $E2 --exb $XB --parts all --mutate=prof99
c inputs_prof99_Z $PY l_cert.py inputs --exist2 $E2 --exb $XB --parts all --mutate=prof99:Z
c inputs_prof99_bh $PY l_cert.py inputs --exist2 $E2 --exb $XB --parts all --mutate=prof99:bh
c inputs_volsign $PY l_cert.py inputs --exist2 $E2 --exb $XB --parts all --mutate=volsign
for m in smallell volsign once; do rm -f $O/c_run_$m.jsonl; c run_$m $PY l_cert.py run --exist2 $E2 --ichi $O/ichi_float.npy --group 274,20,100 --per 10 --out $O/c_run_$m.jsonl --mutate=$m; done
rm -f $O/c_run_ok.jsonl; c run_ok $PY l_cert.py run --exist2 $E2 --ichi $O/ichi_float.npy --group 274,20,100 --per 10 --out $O/c_run_ok.jsonl
for s in 0 1 2.5 3 5 10; do rm -f $O/c_ics_$s.jsonl; c ics_$s $PY l_cert.py run --exist2 $E2 --ichi $O/ichi_float.npy --group 274,261 --per 10 --ics $s --out $O/c_ics_$s.jsonl; done
c selftest $PY l_cert.py selftest --exist2 $E2
c selftest_swap $PY l_cert.py selftest --exist2 $E2 --mutate=swap
