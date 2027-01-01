#!/bin/bash
# build sigmams on multidouble 9.0.0 with one precision's `/` put back to 8.2.0's: build_var.sh ddold|qdold
O=/Users/nathan/Source/out-msup
D=$O/division/v-$1
export PATH=$O/venv-new/bin:$HOME/.local/bin:$HOME/.cargo/bin:/opt/homebrew/bin:$PATH
export PY=$O/venv-new/bin/python SITE=$D/site CARGO_TARGET_DIR=$O/division/target-var FAST=1 CARGO_BUILD_JOBS=2
/usr/bin/time -l nice -n 10 bash "$D/build.sh" > "$D/build.log" 2>&1
rc=$?
echo "build $1 exit $rc, largest process $(awk '/maximum resident set size/ {printf "%.2f GB", $1/1e9}' "$D/build.log")"
[ $rc = 0 ] || grep -A10 '^error' "$D/build.log" | head -30
exit $rc
