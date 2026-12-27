cd ~/Source/out-modesD4; X=./rtshoot_new; export RAYON_NUM_THREADS=2
m() { echo "== $* $(date -u +%H:%M:%S)"; nice -n 12 $X modes "$@"; echo "rc $?"; }
m states/s3_d4_M64.rts --beyn=3.65,0.0,0.9,0.12,28,8 --out=bey/s3_M64_e8.bin
echo "beyn done $(date -u)"
