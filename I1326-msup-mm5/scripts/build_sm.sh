#!/bin/bash
# Build sigmams from TREE with VENV: build_sm.sh TREE VENV TAG
export PATH=$2/bin:$HOME/.local/bin:$HOME/.cargo/bin:/opt/homebrew/bin:$PATH
export PY=$2/bin/python SITE=/Users/nathan/Source/out-msup/site_sm_$3 CARGO_TARGET_DIR=/Users/nathan/Source/out-msup/target_sm_$3
export FAST=1 CARGO_BUILD_JOBS=2
ulimit -t 14400
/usr/bin/time -l bash "$1/matter/sigma_ms/build.sh"
echo "build exit $?"
