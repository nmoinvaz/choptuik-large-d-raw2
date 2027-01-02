#!/bin/sh
# waits for the 41-harmonic solve (process id given), compares it with 33 harmonics, and pushes
cd "$(dirname "$0")" || exit 1
PY=$HOME/Source/venv-1274/bin/python
export PATH=$HOME/.local/bin:$HOME/.cargo/bin:/opt/homebrew/bin:$PATH
wait-arriba pid "$1"
A=new/w10.00_b/held_w10.00_l6.5_J480_M33.npz
B=new/w10.00_m41/held_w10.00_l6.5_J480_M41.npz
{
    echo "# 41 against 33 harmonics, omega 9.9960 l 6.5 J 480 ($(date -u +%H:%M) UTC)"
    if [ -f "$B" ]; then
        $PY compare.py "$A" "$B"; echo "exit $? (0: they agree to 1e-3)"
    else
        echo "no $B: see new/m41.log"
    fi
} >> readings.txt 2>&1
bash push.sh "I1326-lowk-m3: compare 41 harmonics with 33 at omega 9.996"
