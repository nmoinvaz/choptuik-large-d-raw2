set -uo pipefail
export RAYON_NUM_THREADS=2 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd ~/Source/out-ringend || exit 2
R="nice -n 10 target/release/rtshoot walk"
cp r1/walk_fine/D3.4675.rts r1/walk_fine/D3.46689453125.rts in/ 
$R r1/walk_a in/D3.46689453125.rts in/D3.4675.rts --to=3.475 --step=0.0075 --max_step=0.0075 --min_step=0.001 --kc=80 --ks=80 > r1/walk_a.log 2>&1
$R r1/walk_b r1/walk_a/D3.475.rts in/D3.4675.rts --to=3.5 --step=0.025 --max_step=0.025 --min_step=0.003 --kc=80 --ks=80 > r1/walk_b.log 2>&1
$R r1/walk_c r1/walk_b/D3.5.rts r1/walk_a/D3.475.rts --to=3.55 --step=0.05 --max_step=0.05 --min_step=0.006 --kc=80 --ks=80 > r1/walk_c.log 2>&1
$R r1/walk_d r1/walk_c/D3.55.rts r1/walk_b/D3.5.rts --to=3.6 --step=0.05 --max_step=0.05 --min_step=0.006 --kc=80 --ks=80 > r1/walk_d.log 2>&1
echo walks done; date -u
