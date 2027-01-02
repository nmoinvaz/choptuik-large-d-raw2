# seventh.sh: solution 2 at 128 points from the sixth walk's last six states down to D 3.001
cd ~/Source/out-rt; export PATH=$HOME/.local/bin:$PATH RAYON_NUM_THREADS=6 VECLIB_MAXIMUM_THREADS=2; F=qa/t128/quick/rtshoot
s=$(ls n128/D*.rts | sed 's/.*D/& /' | sort -k 2 -g | tr -d ' ' | head -6); echo "seventh starts:" $s
nice -n 10 $F walk n128 $s --to=3.001 --step=0.0005 --max_step=0.0005 --min_step=0.00003 --order=6; echo "f7 rc $?"
