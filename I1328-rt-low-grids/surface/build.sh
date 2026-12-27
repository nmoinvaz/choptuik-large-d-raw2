#!/bin/bash
# build rtshoot with 128, 192 and 256 points
set -uo pipefail
O=/c/Users/nathan/Source/out-rterr; cd $O || exit 9
tar xzf shoot.tgz && cd solver/rt/shoot || exit 9
RUSTFLAGS="-C target-cpu=native" CARGO_TARGET_DIR=C:/Users/nathan/Source/out-rterr/target cargo build --locked --profile quick --features large-sizes --bins > $O/build.log 2>&1; echo "build rc $? $(date -u +%T)" >> $O/build.rc
