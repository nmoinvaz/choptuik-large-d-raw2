cd ~/Source/out-split || exit 2
export RAYON_NUM_THREADS=4 PATH=/opt/homebrew/bin:$PATH
R="~/Source/out-low4/rtl10"
nohup nice -n 10 $R walk down in/3.2.rts in/3.3.rts --to=3.06 --step=0.02 --max_step=0.02 --min_step=0.002 --kc=100 --ks=140 > down.log 2>&1 < /dev/null &
nohup nice -n 10 $R walk up in/3.0475.rts in/3.028.rts --to=3.13 --step=0.01 --max_step=0.015 --min_step=0.001 --kc=100 --ks=140 > up.log 2>&1 < /dev/null &
sleep 30; tail -n 4 down.log | cut -c1-220; echo; tail -n 4 up.log | cut -c1-220
