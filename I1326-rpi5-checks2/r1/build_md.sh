#!/usr/bin/env bash
export PATH=~/Source/out-checks2/venv/bin:~/.cargo/bin:$PATH
export CARGO_BUILD_JOBS=1 OMP_NUM_THREADS=1 CARGO_TARGET_DIR=~/Source/out-checks2/r1/target
cd ~/Source/out-checks2/r1 || exit 1
date -u '+start %Y-%m-%d %H:%M'
/usr/bin/time -v nice -n 19 python -m pip install --no-build-isolation -v -r ~/Worktrees/choptuik-large-d/checks2/requirements-dd.txt
echo "build exit $?"
date -u '+end %Y-%m-%d %H:%M'
