set -uo pipefail
export RAYON_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd ~/Source/out-ringend || exit 2
R="nice -n 10 target/release/rtshoot walk"
$R r1/walk_n1 in/D3.45986328125.rts in/D3.46220703125.rts --to=3.46300703125 --step=0.0008 --max_step=0.0008 --min_step=0.0002 --kc=80 --ks=80 > r1/walk_n1.log 2>&1
$R r1/walk_n2 r1/walk_n1/D3.46300703125.rts in/D3.46220703125.rts --to=3.46400703125 --step=0.001 --max_step=0.001 --min_step=0.0002 --kc=80 --ks=80 > r1/walk_n2.log 2>&1
echo near done; date -u
