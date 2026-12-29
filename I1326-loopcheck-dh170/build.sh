#!/bin/bash
# native release build of the loopchk worktree into a new venv, low-memory recipe, 6 jobs
W=/home/nathan/Worktrees/choptuik-large-d/loopchk; V=/home/nathan/Source/venv-loopchk; L=/home/nathan/Source/out-loopchk/build
export PATH=$HOME/.local/bin:$HOME/.cargo/bin:$PATH
cd $W || exit 1
echo "venv start $(date -u '+%F %T') UTC" > $L.log
uv venv --python 3.14 $V >> $L.log 2>&1 && VIRTUAL_ENV=$V uv pip install -r requirements.txt >> $L.log 2>&1 || { echo "venv failed" >> $L.log; exit 2; }
export VIRTUAL_ENV=$V PATH=$V/bin:$PATH OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
echo "build start $(date -u '+%F %T') UTC" >> $L.log
CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16 CARGO_BUILD_JOBS=6 nice -n 10 /usr/bin/time -v bash hp/build.sh >> $L.log 2>&1
RC=$?
echo "build end $(date -u '+%F %T') UTC rc $RC" >> $L.log
exit $RC
