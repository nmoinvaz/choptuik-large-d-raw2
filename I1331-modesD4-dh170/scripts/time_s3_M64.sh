cd ~/Source/out-modesD4; X=./rtshoot_new; export RAYON_NUM_THREADS=3
m() { echo "== $* $(date -u +%H:%M:%S)"; nice -n 12 $X modes "$@"; echo "rc $?"; }
m states/s3_d4_M64.rts --scan=0.5,0.6,2
echo "time done $(date -u)"
