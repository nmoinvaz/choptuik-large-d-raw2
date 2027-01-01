#!/bin/bash
# solution 5 on win2: D 7 and 7.5 with the cone's weak directions in quad-double, each from its neighbors without its own stored state
cd /d/choptuik-lowd28; export RAYON_NUM_THREADS=8 OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=8 PYTHONUNBUFFERED=1 PYTHONIOENCODING=utf-8 PYTHONPATH=tool
O=C:/Users/nathan/Source/out-s5x; mkdir -p $O; PY="timeout 14400 venv/Scripts/python.exe"; C=1.2:auto:n1; echo "start $(date -u +%H:%M)"
P=$(ls st/g5_D6.4_M189_N13x28*.npz st/p5_D6.6_M149_*.npz st/g5_D6.8_M157_N10x29+58_*.npz st/p5_D7.5_*.npz st/p5_D8_*.npz st/p5_D8.5_*.npz | paste -sd, -); echo "from $P"
$PY keepchain.py 1e-36 solve $P 7 125:9x26+50:$C 133:9x26+50:$C 133:9x28+56:$C --exact --show --it=20 --out=$O/x5; echo "solve 7 rc $? $(date -u +%H:%M)"
P=$(ls st/p5_D6.6_M149_*.npz st/g5_D6.8_M157_N10x29+58_*.npz $O/x5_D7_M133_N9x28*.npz st/p5_D8_*.npz st/p5_D8.5_*.npz st/p5_D9_*.npz | paste -sd, -); echo "from $P"
$PY keepchain.py 1e-36 solve $P 7.5 109:7x25+46:$C 117:7x25+46:$C 117:7x27+52:$C --exact --show --it=20 --out=$O/x5; echo "solve 7.5 rc $? $(date -u +%H:%M)"
echo "end $(date -u +%H:%M)"
