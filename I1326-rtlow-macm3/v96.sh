# v96.sh D...: the walk's states at D again with 96 points
cd ~/Source/out-rt; export RAYON_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=2; F=qa/shoot/target/quick/rtshoot; mkdir -p v96
for d in "$@"; do f=$(ls f64b/D$d*.rts | grep -v r_ | head -1); nice -n 10 $F regrid $f v96/r_$d.rts --M=96 && nice -n 10 $F newton v96/r_$d.rts v96/D$d.rts; done; echo "v96 end"
