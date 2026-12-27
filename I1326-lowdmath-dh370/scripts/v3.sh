#!/bin/bash
# multidouble's Python package at the runners' commit for x86-64-v3 (AVX2 and FMA), into its own folder for PYTHONPATH
cd ~/Source/out-1326math; export PATH=$HOME/.cargo/bin:$HOME/.local/bin:$PATH RUSTFLAGS="-C target-cpu=x86-64-v3" CARGO_BUILD_JOBS=2
{ date -u +%H:%M:%S; test -e ~/Source/md-v3-site && { echo "folder exists already"; exit 1; }
nice -n 10 uv pip install --no-cache --no-deps --python ~/Source/venv-1326k --target ~/Source/md-v3-site "multidouble @ git+https://github.com/nmoinvaz/multidouble@40c4a553280afedf3249f054368c90ba1490926a#subdirectory=python"; echo "exit $?"; date -u +%H:%M:%S; } > logs/v3.log 2>&1
