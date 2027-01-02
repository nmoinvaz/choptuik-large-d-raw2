# fifth.sh: solution 2 with 128 points, from the 96-point walk's last six states, once the build and that walk are done
cd ~/Source/out-rt; export PATH=$HOME/.local/bin:$PATH RAYON_NUM_THREADS=6 VECLIB_MAXIMUM_THREADS=2; F=qa/t128/quick/rtshoot; mkdir -p n128; s=""
wait-arriba log --existing --pattern "build128 rc" --interval 10s --timeout 60m build128.log; grep -q "build128 rc 0" build128.log || { echo "f5 rc build"; exit 1; }
wait-arriba log --existing --pattern "f4 rc" --interval 10s --timeout 30m fourth.log
for f in $(ls n96/D*.rts | sed 's/.*D/& /' | sort -k 2 -g | tr -d ' ' | head -6); do b=$(basename $f)
  nice -n 10 $F regrid $f n128/r_$b --M=128 && nice -n 10 $F newton n128/r_$b n128/$b && s="$s n128/$b"; done
echo "fifth starts:$s"
nice -n 10 $F walk n128 $s --to=3.01 --step=0.005 --max_step=0.01 --min_step=0.0002 --order=6; echo "f5 rc $?"
