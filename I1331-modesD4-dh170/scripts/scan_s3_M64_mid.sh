cd ~/Source/out-modesD4; export RAYON_NUM_THREADS=6
for r in 0.70,0.95,6 1.05,1.40,8; do
echo "== scan $r $(date -u +%H:%M:%S)"
nice -n 12 ./rtshoot_new modes states/s3_d4_M64.rts --scan=$r
echo "rc $?"
done
