set -uo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Source/out-ringstay/r4 || exit 2
Y=/home/nathan/Source/venv-1326s5/bin/python; L=/home/nathan/Worktrees/choptuik-large-d/ringstay/solver/newmath/light_rays_higher.py; E=/home/nathan/Source/out-ringend; S=/home/nathan/Source/out-ringstay
for f in $E/in/D3.445.rts $E/in/D3.44970703125.rts $E/in/D3.45751953125.rts $E/in/D3.45986328125.rts $E/in/D3.46220703125.rts; do nice -n 10 $Y -u $L sample $f --out=s1_240 --Nq=240 >> samp_s1.log 2>&1; done
for f in $S/r1/w_3.4685/D3.4685.rts $S/r1/w_up/D3.483.rts $S/r1/w_up/D3.49.rts; do nice -n 10 $Y -u $L sample $f --out=s1_240 --Nq=240 >> samp_s1.log 2>&1; done
for f in $E/r4/w4/D3.731250000000008.rts $E/r4/w4/D3.73325.rts $E/r4/w4/D3.73525.rts $E/r4/w4/D3.73925.rts $E/r4/w4/D3.74525.rts $E/r4/w2_3.75/D3.75.rts; do nice -n 10 $Y -u $L sample $f --out=s2_240 --Nq=240 >> samp_s2.log 2>&1; done
echo sampled $(date -u +%H:%M) >> chain.log
