#!/bin/bash
# walk.sh THREADS D...: each D in turn on the pool's number of harmonics: the start from pool/, the two solves of point.sh in
# the fast setting with the last stage exact, the record into walk/ and the state into pool/. Stops at the first D that fails.
set -u
out=/Users/nathan/Source/out-s5walk
py=/Users/nathan/Source/venv-1336dd/bin/python
threads=$1
shift
mkdir -p "$out/walk" "$out/fast"
for D in "$@"; do
    "$py" "$out/next.py" "$D" "$out/pool" "$out/fast/$D.start.rts" || { echo "WALK STOPS at D $D: start"; exit 1; }
    bash "$out/point.sh" "$out/fast" "$D" "$out/fast/$D.start.rts" fast "$threads" || { echo "WALK STOPS at D $D: solve"; exit 1; }
    "$py" "$out/record.py" "$D" "$out/fast" "$D" || { echo "WALK STOPS at D $D: record"; exit 1; }
    cp "$out/fast/$D.rts" "$out/pool/$D.rts"
    echo "POINT $D $(date -u '+%H:%M')"
done
echo WALK DONE
