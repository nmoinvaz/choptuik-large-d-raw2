#!/bin/bash
cd ~/Source/out-1326math; export PATH=$HOME/.cargo/bin:$HOME/.local/bin:$PATH RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=2
{ uv venv -q --python 3.14 venv-native && nice -n 10 uv pip install -q --no-cache --reinstall --python venv-native numpy==2.5.4 scipy==1.18.1 mpmath==1.3.0 -r recipe/lowd/requirements-dd.txt; echo "exit $?"; } > logs/nat.log 2>&1
