#!/bin/bash
# check_ladder_dd.py on solution 3 at D 16 with the fixed-point solve under test: clean and every mutation
source ~/.cargo/env
export CARGO_BUILD_JOBS=2
P=/Users/nathan/Source/venv-1326k/bin/python
O=/Users/nathan/Source/out-1336
I=/Users/nathan/Worktrees/choptuik-large-d/wip-i1336-rust/solver/inner_conv
cd $O
mkdir -p checks_fixed
run() {
  local name=$1; shift
  gtimeout 1800 nice -n 10 $P "$@" > checks_fixed/$name.log 2>&1
  echo "exit=$? $name $(date -u '+%H:%M:%S') $(tail -n 3 checks_fixed/$name.log | tr '\n' ' ' | cut -c1-600)"
}
S=$O/states/s3_16.txt
run fixed $I/check_ladder_dd.py $S 16 --threads=2 --num=fixed
for m in product elimination equation sum nan; do run fixed_$m $I/check_ladder_dd.py $S 16 --threads=2 --num=fixed --mutate=$m; done
run big_equation $I/check_ladder_dd.py $S 16 --threads=2 --num=big --mutate=equation
echo "done=1"
