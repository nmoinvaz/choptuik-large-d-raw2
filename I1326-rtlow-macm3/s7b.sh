cd ~/Source/out-rt; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=2; R=q/shoot/target/quick/rtshoot; mkdir -p v48b; s=""
for d in 7.5 7.2109375 6.8515625 6.78125; do nice -n 10 $R newton fA_D$d.rts v48b/D$d.rts && s="$s v48b/D$d.rts"; echo "start D$d rc $?"; done; echo "starts end"
nice -n 10 $R walk v48b s2_D8_48.rts s2_D7_48.rts $s --to=5.0 --step=0.05 --max_step=0.1 --min_step=0.01 --order=6; echo "v rc $?"
