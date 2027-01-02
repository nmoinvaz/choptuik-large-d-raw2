cd ~/Source/out-rt/oldtest; export RAYON_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=1; R=../q/shoot/target/quick/rtshoot; [ "$2" ] && exec 2>&1
nice -n 10 $R newton $1.rts n_$1.rts > n_$1.log 2>&1; echo "rc $?" >> n_$1.log
