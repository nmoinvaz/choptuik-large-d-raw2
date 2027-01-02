# sixth.sh: solution 2 at 128 points from the fifth walk's last six states down to D 3.003
cd ~/Source/out-rt; export PATH=$HOME/.local/bin:$PATH RAYON_NUM_THREADS=6 VECLIB_MAXIMUM_THREADS=2; F=qa/t128/quick/rtshoot
wait-arriba log --existing --pattern "f5 rc" --interval 10s --timeout 60m fifth.log
s=$(ls n128/D*.rts | sed 's/.*D/& /' | sort -k 2 -g | tr -d ' ' | head -6); echo "sixth starts:" $s
nice -n 10 $F walk n128 $s --to=3.003 --step=0.0025 --max_step=0.0025 --min_step=0.0001 --order=6; echo "f6 rc $?"
