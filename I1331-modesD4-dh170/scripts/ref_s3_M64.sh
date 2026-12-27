cd ~/Source/out-modesD4; X=./rtshoot_new; export RAYON_NUM_THREADS=2
t=$1; S=states/s3_d4_M64.rts
echo "== refine $t $(date -u +%H:%M:%S)"
nice -n 12 $X modes $S --vectors=bey/v_s3_M64_$t.bin --refine=2 --out=bey/r_s3_M64_$t.bin
echo "rc $?"
echo "refine done $(date -u)"
