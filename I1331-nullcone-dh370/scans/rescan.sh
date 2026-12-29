#!/bin/sh
# rescan.sh SPEC N OUT.jsonl SRC.jsonl...: the strengths that were dispersed under 0.1 in SRC, rerun at disp 0.001
D=$HOME/Source/out-nullcone/test/dispcheck
spec=$1; N=$2; out=$3; shift 3
ps=$(for f in "$@"; do jq -r 'select(.verdict=="dispersed")|.p' $f; done | sort -g -u | tr '\n' ' ')
exec nice -n 10 $HOME/Source/venv-1326k/bin/python -m near_null dispcheck $D/$out $spec $N 0.001 $ps
