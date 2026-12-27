cd ~/Source/out-modesD4; export RAYON_NUM_THREADS=6
echo "== scan $(date -u +%H:%M:%S)"
nice -n 12 ./rtshoot_new modes states/s3_d4_M64.rts --scan=0.25,0.60,8
echo "rc $?"
