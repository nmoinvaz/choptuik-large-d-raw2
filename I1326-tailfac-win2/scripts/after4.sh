#!/bin/sh
# after4.sh LOG PATTERN THREADS ROUND W J M A2LIST A NUM FROM: carry2.sh once LOG has a line matching PATTERN
cd C:/Users/nathan/Source/out-tailfac
wait-arriba log "$1" -p "$2" --existing --timeout 6h > /dev/null || exit 1
export THREADS=$3
shift 3
sh carry2.sh "$@"
