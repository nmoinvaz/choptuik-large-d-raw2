#!/bin/bash
# after.sh PID: when the direct solve PID ends, read its NPZ and push it
O="$HOME/Source/out-lowk"
export PATH="$HOME/.local/bin:$HOME/.cargo/bin:/opt/homebrew/bin:$PATH"
wait-arriba pid "$1"
if [ -f "$O/new/w11.44_e/held_w11.44_l6.7_J800_M33.npz" ]; then
    "$HOME/Source/venv-1274/bin/python" -c 'import sys; sys.path.insert(0, sys.argv[1]); import auto
auto.finish(next(j for j in auto.JOBS if j[0] == "w11.44_e"))' "$O"
else
    echo "w11.44_e: the 6-word solve wrote nothing, see new/w11.44_e/direct.log"
fi
