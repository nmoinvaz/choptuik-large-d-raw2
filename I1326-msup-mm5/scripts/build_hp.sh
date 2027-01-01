#!/bin/bash
# Build hp's Python module from TREE into VENV: build_hp.sh TREE VENV
export PATH=$HOME/.local/bin:$HOME/.cargo/bin:/opt/homebrew/bin:$PATH
export VIRTUAL_ENV=$2 CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16 CARGO_BUILD_JOBS=2
export PATH=$2/bin:$PATH
ulimit -t 14400
cd "$1" || exit 2
date -u '+start %Y-%m-%d %H:%M:%S'
/usr/bin/time -l bash hp/build.sh
rc=$?
echo "build exit $rc"
date -u '+end %Y-%m-%d %H:%M:%S'
exit $rc
