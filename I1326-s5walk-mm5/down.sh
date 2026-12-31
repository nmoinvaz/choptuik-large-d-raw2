#!/bin/bash
# down.sh THREADS DIR D...: starts for the walk, not counted points. At each D the start is by 1/D through the 4 to 8 nearest states of
# poolf/ (harmonics from 32 up cut), then one solve with f64 factors whose last stage factors exactly, which gives the lowest singular
# value. The state goes to DIR and, filtered, to poolf/, one line to DIR/summary.txt. Stops at the first D that does not solve.
set -u
out=/Users/nathan/Source/out-s5walk
py=/Users/nathan/Source/venv-1336dd/bin/python
exe=$out/bin/rtl10
threads=$1
dir=$out/$2
shift 2
export RAYON_NUM_THREADS=$threads VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -t $((threads * 14400))
mkdir -p "$dir"
opts=(--kc=256 --ks=320 --weak=288 --tau_c=1e-9 --curve=1e-14 --cut=1.5e-2 --sweeps=4 --fast=1 --full=1 --accept=1e-6 --iter=10
    --noise=1e-9,1e-12,1e-19,1e-22 --pass=3e-5 --tol=1e-4 --prior=1e-6)
for D in "$@"; do
    start=$dir/$D.start.rts
    "$py" "$out/next.py" "$D" "$out/poolf" "$start" --top=1e9 || { echo "DOWN STOPS at D $D: start"; exit 1; }
    log=$dir/$D.log
    {
        echo "$exe newton $start $dir/$D.rts.new ${opts[*]}"
        date -u '+begin %Y-%m-%d %H:%M:%S'
        nice -n 10 /usr/bin/time -l "$exe" newton "$start" "$dir/$D.rts.new" "${opts[@]}" 2>&1
        date -u '+end %Y-%m-%d %H:%M:%S'
    } > "$log"
    grep -q '^SOLVED' "$log" || { echo "DOWN STOPS at D $D: not solved"; exit 1; }
    mv "$dir/$D.rts.new" "$dir/$D.rts"
    bash "$out/filter.sh" "$dir/$D.rts" "$out/poolf/$D.rts" || { echo "DOWN STOPS at D $D: filter"; exit 1; }
    low=$(grep 'exact factors' "$log" | sed -E 's/.*of sigma ([0-9.e+-]+) up.*/\1/' | tr '\n' ' ')
    echo "$(date -u '+%H:%M') $(grep '^SOLVED' "$log") | lowest sigma by exact factorization: $low" >> "$dir/summary.txt"
done
echo DOWN DONE
