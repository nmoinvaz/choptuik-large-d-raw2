#!/bin/sh
# rtshoot with M 128, into this folder's target; one build job, so that it takes one of the six slots
export PATH=$HOME/.cargo/bin:$PATH CARGO_TARGET_DIR=C:/Users/nathan/Source/out-waves4/target CARGO_BUILD_JOBS=1
cd C:/Users/nathan/Worktrees/choptuik-large-d/waves4/solver/rt/shoot
[ -x $CARGO_TARGET_DIR/quick/rtshoot.exe ] || nice -n 10 cargo build --profile quick --locked --features large-sizes
