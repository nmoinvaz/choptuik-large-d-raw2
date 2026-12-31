#!/bin/bash
# walk4.sh THREADS DIR D...: walk3.sh with the noise 1e-12 alone and f64 factors (--full=0), for starts. At each D the start is by
# 1/D through the 3 to 8 nearest states of poolc/, cleaned (clean.py, fit 8:18). The state goes to DIR and, cleaned, to poolc/,
# one line with the fall-off rate d to DIR/summary.txt. Stops at the first D that does not solve.
set -u
out=/Users/nathan/Source/out-s5walk
py=/Users/nathan/Source/venv-1336dd/bin/python
exe=$out/bin/rtl10
threads=$1
dir=$out/$2
shift 2
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 RAYON_NUM_THREADS=$threads
mkdir -p "$dir"
opts=(--kc=256 --ks=320 --weak=288 --tau_c=1e-9 --curve=1e-14 --cut=1.5e-2 --sweeps=4 --fast=1 --full=0 --accept=1e-6 --iter=8
    --noise=1e-12 --pass=3e-5 --tol=3e-6 --prior=1e-6)
for D in "$@"; do
    start=$dir/$D.start.rts
    log=$dir/$D.log
    "$py" "$out/next.py" "$D" "$out/poolc" "$dir/$D.pred.rts" --orders=3:8 --top=1e9 > "$dir/$D.next.txt" || { echo "DOWN STOPS at D $D: no start"; exit 1; }
    "$py" "$out/clean.py" "$dir/$D.pred.rts" "$start" --fit=8:18 > "$dir/$D.clean.txt" || { echo "DOWN STOPS at D $D: clean"; exit 1; }
    {
        echo "$exe newton $start $dir/$D.rts.new ${opts[*]}"
        date -u '+begin %Y-%m-%d %H:%M:%S'
        nice -n 10 gtimeout 3600 /usr/bin/time -l "$exe" newton "$start" "$dir/$D.rts.new" "${opts[@]}" 2>&1
        date -u '+end %Y-%m-%d %H:%M:%S'
    } > "$log"
    grep -q '^SOLVED' "$log" || { echo "DOWN STOPS at D $D: not solved"; exit 1; }
    mv "$dir/$D.rts.new" "$dir/$D.rts"
    "$py" "$out/clean.py" "$dir/$D.rts" "$out/poolc/$D.rts" --fit=8:18 > "$dir/$D.poolc.txt" || { echo "DOWN STOPS at D $D: clean"; exit 1; }
    echo "$(date -u '+%H:%M') $(grep '^SOLVED' "$log")" >> "$dir/summary.txt"
    echo "      start $(tail -n 1 "$dir/$D.next.txt")" >> "$dir/summary.txt"
    echo "      state $(cat "$dir/$D.poolc.txt")" >> "$dir/summary.txt"
done
echo DOWN DONE
