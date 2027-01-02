# fast.sh: both walks with the f64 Jacobian; first the same solve as the old binary's, compared digit by digit
cd ~/Source/out-rt; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=2; F=qa/shoot/target/quick/rtshoot; mkdir -p f64a f64b chk
run() { nice -n 10 "$@"; }
if [ "$1" = check ]; then
  run $F newton low/rt1_D3.05_M48.rts chk/a.rts; run $F newton low/rt1_D3.1_M64.rts chk/b.rts; run $F newton fA_D6.78125.rts chk/c.rts
  echo "want 2.48492716378791551371692286 2.77331070408220747218877216 4.31501626641156788742053256"; echo "check end"
elif [ "$1" = second ]; then
  s=""; for f in $(ls v48b/D*.rts | sort -t D -k 2 -g | head -6); do b=$(basename $f); run $F regrid $f f64b/r_$b --M=64 && run $F newton f64b/r_$b f64b/$b && s="$s f64b/$b"; done; echo "second starts:$s"
  run $F walk f64b $s --to=3.05 --step=0.1 --max_step=0.2 --min_step=0.002 --order=6; echo "f2 rc $?"
elif [ "$1" = first ]; then
  s=""; for f in $(ls low64/D*.rts 2>/dev/null | sort -t D -k 2 -g | head -3) lowsol/D3.0475_M64.rts lowsol/D3.05_M64.rts lowsol/D3.1_M64.rts lowsol/D3.15_M64.rts; do s="$s $f"; done; echo "first starts:$s"
  run $F walk f64a $s --to=3.005 --step=0.0025 --max_step=0.01 --min_step=0.00005 --order=6; echo "f1 rc $?"
fi
