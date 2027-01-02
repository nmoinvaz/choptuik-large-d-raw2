#!/bin/sh
# after3.sh LOG PATTERN THREADS ROUND W J M A2LIST A NUM FROM: carry once LOG has a line matching PATTERN
cd C:/Users/nathan/Source/out-tailfac
wait-arriba log "$1" -p "$2" --existing --timeout 6h > /dev/null || exit 1
THREADS=$3
export THREADS
shift 3
sh carry.sh "$@"
