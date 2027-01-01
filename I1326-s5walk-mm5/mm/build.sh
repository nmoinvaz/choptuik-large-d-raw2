#!/bin/bash
# build.sh: rtshoot from src-fast and src-exact with one set of flags, into target-fast and target-exactsum.
export PATH=$HOME/.local/bin:$HOME/.cargo/bin:/opt/homebrew/bin:$PATH
export RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=4 CARGO_INCREMENTAL=0
M=/Users/nathan/Source/out-s5walk/mm
for p in fast:target-fast exact:target-exactsum; do
    date -u "+begin ${p%:*} %H:%M:%S"
    nice -n 10 cargo build --release --locked --features large-sizes --manifest-path $M/src-${p%:*}/Cargo.toml --target-dir $M/${p#*:}
    echo "exit $?"
    date -u "+end ${p%:*} %H:%M:%S"
done
echo BUILD DONE
