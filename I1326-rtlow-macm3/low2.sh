cd ~/Source/out-rt; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=2; R=q/shoot/target/quick/rtshoot; mkdir -p low64
for f in D3.0475_M64 D3.15_M64 D3.2_M64; do echo "== $f $(date -u +%H:%M)"; nice -n 10 $R newton low/rt1_$f.rts lowsol/$f.rts; echo "low $f rc $?"; done; echo "low2 starts end"
nice -n 10 $R walk low64 lowsol/D3.2_M64.rts lowsol/D3.15_M64.rts lowsol/D3.1_M64.rts lowsol/D3.05_M64.rts lowsol/D3.0475_M64.rts --to=3.005 --step=0.0025 --max_step=0.01 --min_step=0.0001 --order=5; echo "w3 rc $?"
