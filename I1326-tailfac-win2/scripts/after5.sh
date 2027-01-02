#!/bin/sh
# after5.sh LOG PATTERN THREADS ROUND W J M A2LIST A NUM FROM: carry3.sh, one step in omega, once LOG has a line matching PATTERN
cd C:/Users/nathan/Source/out-tailfac
wait-arriba log "$1" -p "$2" --existing --timeout 6h > /dev/null || exit 1
export THREADS=$3 DW=0.6 WORDS=6,4
shift 3
sh carry3.sh "$@"
