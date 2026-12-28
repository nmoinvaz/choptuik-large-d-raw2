#!/bin/bash
# the two ladder checks on solution 3 at D 16: against the C++ builds, Rust alone, and every control
source ~/.cargo/env
export CARGO_BUILD_JOBS=4
P=/Users/nathan/Source/venv-1326k/bin/python
O=/Users/nathan/Source/out-1336
I=/Users/nathan/Worktrees/choptuik-large-d/wip-i1336-checks/solver/inner_conv
cd $O
mkdir -p checks108
run() {
  local name=$1; shift
  echo "== $name: $(basename $1) ${@:2}"
  gtimeout 1800 nice -n 10 $P "$@" > checks108/$name.log 2>&1
  echo "exit=$? $name $(date -u '+%H:%M:%S') $(tail -n 3 checks108/$name.log | tr '\n' ' ' | cut -c1-600)"
}
S=$O/states/s3_16.txt
run cpp_dd $I/check_ladder_dd.py $S 16 --threads=4 --ref=$O/bin/cpp_dd --num=dd
run cpp_od $I/check_ladder_dd.py $S 16 --threads=4 --ref=$O/bin/cpp_fx --num=od
run dd $I/check_ladder_dd.py $S 16 --threads=4
for m in product elimination equation sum nan; do run dd_$m $I/check_ladder_dd.py $S 16 --threads=4 --mutate=$m; done
run cpp_f64 $I/check_ladder_f64.py $S 16 --threads=4 --ref=$O/bin/cpp_dd
run f64 $I/check_ladder_f64.py $S 16 --threads=4
for m in accept product; do run f64_$m $I/check_ladder_f64.py $S 16 --threads=4 --mutate=$m; done
echo "done=1"
