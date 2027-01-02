cd ~/Source/out-rt; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=2; R=q/shoot/target/quick/rtshoot; mkdir -p v48
nice -n 10 $R newton a7_48.rts s2_D7_48.rts; r=$?; echo "s7 rc $r"; [ $r = 0 ] || exit 1
nice -n 10 $R walk v48 s2_D8_48.rts s2_D7_48.rts --to=6.0 --step=0.2 --max_step=0.2 --min_step=0.005 --order=5; echo "v rc $?"
