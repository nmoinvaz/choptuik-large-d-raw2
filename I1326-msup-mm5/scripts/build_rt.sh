#!/bin/bash
# rtshoot's release binary and tests in TREE: build_rt.sh TREE OUTDIR
export PATH=$HOME/.local/bin:$HOME/.cargo/bin:/opt/homebrew/bin:$PATH
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=2 CARGO_BUILD_JOBS=2
mkdir -p "$2"
cd "$1/solver/rt/shoot" || exit 2
ulimit -t 14400
/usr/bin/time -l cargo build --locked --release > "$2/build.log" 2>&1
echo "build exit $?" >> "$2/build.log"
/usr/bin/time -l cargo test --locked --features few-sizes -- --test-threads=1 > "$2/test.log" 2>&1
echo "test exit $?" >> "$2/test.log"
echo done > "$2/done"
