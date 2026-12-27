#!/bin/sh
# alternating C++ and Rust kernel runs: kernel.sh g j
B=/Users/nathan/Source/out-1336/bench
R=/Users/nathan/Worktrees/choptuik-large-d/wip-i1336-rust/solver/inner_conv/ladder/target/release/examples/conv_bench
date -u '+%Y-%m-%d %H:%M:%S'
uptime
for r in 1 2 3; do
    nice -n 10 "$B/conv_bench" "$1" "$2" 1
    nice -n 10 "$R" "$1" "$2" 1
done
uptime
echo "exit=$?"
