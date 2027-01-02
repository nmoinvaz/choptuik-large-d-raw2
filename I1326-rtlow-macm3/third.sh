# third.sh: solution 2 with 96 points, from the 64-point walk's good states (not D 3.43125, a false root)
cd ~/Source/out-rt; export RAYON_NUM_THREADS=5 VECLIB_MAXIMUM_THREADS=2; F=qa/shoot/target/quick/rtshoot; mkdir -p f96
cp v96/D3.73.rts f96/D3.731250000000008.rts; cp v96/D3.93.rts f96/D3.9312500000000083.rts; s="f96/D3.9312500000000083.rts f96/D3.731250000000008.rts"
for d in 3.531250000000008 3.381250000000008 3.356250000000008 3.337500000000008; do
  nice -n 10 $F regrid f64b/D$d.rts f96/r_$d.rts --M=96 && nice -n 10 $F newton f96/r_$d.rts f96/D$d.rts && s="$s f96/D$d.rts"; done
echo "third starts:$s"
nice -n 10 $F walk f96 $s --to=3.05 --step=0.02 --max_step=0.05 --min_step=0.001 --order=6; echo "f3 rc $?"
