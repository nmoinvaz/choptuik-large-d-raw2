#!/bin/bash
# hp's unit tests in TREE, opt-level 1: run_hp_test.sh TREE OUTDIR
export PATH=$HOME/.local/bin:$HOME/.cargo/bin:/opt/homebrew/bin:$PATH
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=2 RUST_MIN_STACK=67108864 CARGO_BUILD_JOBS=${JOBS:-4}
export RUSTFLAGS="-C target-cpu=native"
mkdir -p "$2"
cd "$1/hp" || exit 2
ulimit -t 28800
/usr/bin/time -l cargo test --locked --profile dev-o1 --no-run > "$2/build.log" 2>&1
echo "build exit $?" >> "$2/build.log"
/usr/bin/time -l cargo test --locked --profile dev-o1 -- --test-threads=2 > "$2/test.log" 2>&1
echo "test exit $?" >> "$2/test.log"
