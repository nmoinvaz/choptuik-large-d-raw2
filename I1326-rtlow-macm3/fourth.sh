# fourth.sh: solution 2 with 96 points on nodes nearer both ends (0.05 and 0.9), from the walk's last six states
cd ~/Source/out-rt; export RAYON_NUM_THREADS=5 VECLIB_MAXIMUM_THREADS=2; F=qa/shoot/target/quick/rtshoot; mkdir -p n96; s=""
for f in $(ls f96/D*.rts | sed 's/.*D/& /' | sort -k 2 -g | tr -d ' ' | head -6); do b=$(basename $f)
  nice -n 10 $F regrid $f n96/r_$b --nodes=0.05,0.15,0.3,0.45,0.6,0.7,0.8,0.9 && nice -n 10 $F newton n96/r_$b n96/$b && s="$s n96/$b"; done
echo "fourth starts:$s"
nice -n 10 $F walk n96 $s --to=3.05 --step=0.01 --max_step=0.02 --min_step=0.0005 --order=6; echo "f4 rc $?"
