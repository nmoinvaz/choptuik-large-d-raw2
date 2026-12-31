#!/bin/bash
# walk3.sh THREADS DIR D...: the walk from cleaned states only. At each D the start is by 1/D through the 3 to 8 nearest states of
# poolc/, cleaned again (clean.py, fit 8:18), then a solve down to noise 1e-22 with exact factors in the last stage. A D that has
# DIR/D.from.rts is started from that file. The state goes to DIR and, cleaned, to poolc/, one line to DIR/summary.txt. Stops at
# the first D that does not solve.
set -u
out=/Users/nathan/Source/out-s5walk
py=/Users/nathan/Source/venv-1336dd/bin/python
exe=$out/bin/rtl10
threads=$1
dir=$out/$2
shift 2
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 RAYON_NUM_THREADS=$threads
mkdir -p "$dir"
opts=(--kc=256 --ks=320 --weak=288 --tau_c=1e-9 --curve=1e-14 --cut=1.5e-2 --sweeps=4 --fast=1 --full=1 --accept=1e-6 --iter=8
    --noise=1e-12,1e-19,1e-22 --pass=3e-5 --tol=1e-6 --prior=1e-6)
for D in "$@"; do
    start=$dir/$D.start.rts
    log=$dir/$D.log
    if [ -f "$dir/$D.from.rts" ]; then
        cp "$dir/$D.from.rts" "$start"
    else
        "$py" "$out/next.py" "$D" "$out/poolc" "$dir/$D.pred.rts" --orders=3:8 --top=1e9 || { echo "DOWN STOPS at D $D: no start"; exit 1; }
        "$py" "$out/clean.py" "$dir/$D.pred.rts" "$start" --fit=8:18 || { echo "DOWN STOPS at D $D: clean"; exit 1; }
    fi
    {
        echo "$exe newton $start $dir/$D.rts.new ${opts[*]}"
        date -u '+begin %Y-%m-%d %H:%M:%S'
        nice -n 10 gtimeout 5400 /usr/bin/time -l "$exe" newton "$start" "$dir/$D.rts.new" "${opts[@]}" 2>&1
        date -u '+end %Y-%m-%d %H:%M:%S'
    } > "$log"
    grep -q '^SOLVED' "$log" || { echo "DOWN STOPS at D $D: not solved"; exit 1; }
    mv "$dir/$D.rts.new" "$dir/$D.rts"
    "$py" "$out/clean.py" "$dir/$D.rts" "$out/poolc/$D.rts" --fit=8:18 || { echo "DOWN STOPS at D $D: clean"; exit 1; }
    echo "$(date -u '+%H:%M') $(grep '^SOLVED' "$log")" >> "$dir/summary.txt"
done
echo DOWN DONE
