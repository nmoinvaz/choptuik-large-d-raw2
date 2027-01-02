cd ~/Source/out-rt; mkdir -p py; base64 -d -i py.b64 | tar xzf - -C py; R=q/shoot/target/quick/rtshoot; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=2
for d in 4 6 10; do nice -n 10 $R newton a$d.rts s$d.rts; echo "D $d rc $?"; done > n1.txt 2>&1
P=~/Source/venv-1274/bin/python
nice -n 10 $P py/rt_shoot.py from_gg py/p8_64_Ng64.npz g8.rts --M=48 > g8.txt 2>&1
nice -n 10 $R resid g8.rts > g8r.txt 2>&1
nice -n 10 $R newton g8.rts t8.rts > g8n.txt 2>&1; echo "g8 rc $?" >> g8n.txt
echo "n1 end" >> g8n.txt
