# usage: bash vec1.sh  (solution 1's growing mode at D 20.043653 from the shooting solver)
cd /d/choptuik-1331control-out/step3b
export RAYON_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONIOENCODING=utf-8
X=D:/choptuik-1331control-out/rtshoot-target/quick/rtshoot.exe
P=C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe
M=D:/choptuik-1331control/solver/rt/rt_shoot_modes.py
timeout 1500 $X modes st/s1_M32.rts --beyn=0.3546,0,0.012,0.012,16,4 --out=a1.bin > a1.log 2>&1; echo "beyn rc $? $(date -u +%T)"
timeout 600 $P $M zeros st/s1_M32.rts a1.bin --im=-0.02,0.6 --out=v1.bin > z1.log 2>&1; echo "zeros rc $?"; tail -n 4 z1.log
timeout 1500 $X modes st/s1_M32.rts --vectors=v1.bin --refine=2 --out=s1.bin > r1.log 2>&1; echo "refine rc $? $(date -u +%T)"; cat r1.log
