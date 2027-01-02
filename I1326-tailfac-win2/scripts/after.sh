#!/bin/sh
# after.sh LOG ROUND W J M A2LIST A NUM FROM: carry once LOG has its alpha^2 0.87 line
cd C:/Users/nathan/Source/out-tailfac
wait-arriba log "$1" -p '^alpha2 0.87:' --existing --timeout 3h > /dev/null || exit 1
shift
sh carry.sh "$@"
