#!/bin/sh
# after2.sh LOG ROUND W J M A2LIST A NUM FROM [THREADS]: carry once LOG has its alpha^2 0.87 line
cd C:/Users/nathan/Source/out-tailfac
wait-arriba log "$1" -p '^alpha2 0.87:' --existing --timeout 5h > /dev/null || exit 1
shift
THREADS=${9:-1} sh carry.sh "$1" "$2" "$3" "$4" "$5" "$6" "$7" "$8"
