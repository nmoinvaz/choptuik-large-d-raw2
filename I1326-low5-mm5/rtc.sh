#!/bin/bash
# rtl10 for rt_low.py: newton also factors exactly at the last noise stage, both goals are steps of 1e-6 (--pass, --tol),
# and its output is copied to progress_<pid>.log while it runs
set -o pipefail
if [ "$1" = newton ]; then
  set -- "$@" --full=1 --curve=1e-14 --pass=1e-6 --tol=1e-6
  echo "  also: --full=1 --curve=1e-14 --pass=1e-6 --tol=1e-6"
  /usr/bin/time -l /Users/nathan/Source/out-low5/rtl10 "$@" | tee /Users/nathan/Source/out-low5/progress_$$.log
  exit
fi
exec /usr/bin/time -l /Users/nathan/Source/out-low5/rtl10 "$@"
