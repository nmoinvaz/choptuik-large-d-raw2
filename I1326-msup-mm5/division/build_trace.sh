#!/bin/bash
# build the traced sigmams of multidouble VERSION (8.2.0 or 9.0.0), with its peak memory: build_trace.sh VERSION
O=/Users/nathan/Source/out-msup
D=$O/division/trace-$1
case $1 in 8.2.0) T=$O/bis/8.1.0-md8.2.0/target ;; 9.0.0) T=$O/bis/9.0.0/target ;; *) exit 2 ;; esac
export PATH=$O/venv-new/bin:$HOME/.local/bin:$HOME/.cargo/bin:/opt/homebrew/bin:$PATH
export PY=$O/venv-new/bin/python SITE=$D/site CARGO_TARGET_DIR=$T FAST=1 CARGO_BUILD_JOBS=4
/usr/bin/time -l nice -n 10 bash "$D/build.sh" > "$D/build.log" 2>&1
rc=$?
echo "build $1 exit $rc, largest process $(awk '/maximum resident set size/ {printf "%.2f GB", $1/1e9}' "$D/build.log")"
[ $rc = 0 ] || grep -A10 '^error' "$D/build.log" | head -30
exit $rc
