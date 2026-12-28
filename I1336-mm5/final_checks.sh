#!/bin/bash
# the checks to pass before the C++ files go, on the rebased tree's build, at 2 threads
source ~/.cargo/env
export RUSTFLAGS="-C target-cpu=native"
P=/Users/nathan/Source/venv-1326k/bin/python
O=/Users/nathan/Source/out-1336
C=/Users/nathan/Worktrees/choptuik-large-d/wip-i1336-rust/solver/inner_conv/ladder
cd $O
mkdir -p final
run() {
  local name=$1; shift
  "$@" > final/$name.log 2>&1
  echo "exit=$? $name $(date -u '+%H:%M:%S') $(tail -n 2 final/$name.log | tr '\n' ' ' | cut -c1-300)"
}
run fx nice -n 10 $P fx.py s3_16 s6_inf s7_D24
run fx_control nice -n 10 $P fx.py --mutate s3_16
run hold nice -n 10 $P hold.py
run hold_control nice -n 10 $P hold.py --mutate
run overflow nice -n 10 $P overflow.py --cpp
run overflow_control nice -n 10 $P overflow.py --mutate
(cd $C && run_dir=$O/final && nice -n 10 cargo test --release --locked -j 2 --lib > $run_dir/dot.log 2>&1; echo "exit=$? dot $(grep 'test result' $run_dir/dot.log)"
 nice -n 10 cargo test --release --locked -j 2 --lib --features mutate_column > $run_dir/dot_control.log 2>&1; echo "exit=$? dot_control $(grep 'test result' $run_dir/dot_control.log)"
 nice -n 10 cargo build --release --locked -j 2 > $run_dir/build.log 2>&1; echo "exit=$? build")
./checks_fixed.sh
echo "done=1"
