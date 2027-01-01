export PYTHONUTF8=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd C:/Users/nathan/Worktrees/choptuik-large-d/waves56/solver/newmath
one(){
  case $1 in s6_4|s6_4.1) o="--nf=2048 --floor=3e-10 --X=0.3 --Nq=240";; s6_4.2) o="--nf=2048 --floor=3e-11";; s6_4.35) o="--floor=3e-11";; *) o="";; esac
  nice -n 10 C:/Users/nathan/Source/venv-i1326u/Scripts/python.exe flow_polar.py rt C:/Users/nathan/Source/out-waves56/tab/$1.npz --out=C:/Users/nathan/Source/out-waves56/winf $o > C:/Users/nathan/Source/out-waves56/logs/winf_$1.log 2>&1; echo "$1 exit $? $(date -u +%H:%M)"
}
export -f one
printf '%s\n' s4_4 s4_4.5 s5_4 s5_4.2 s5_4.3 s5_4.4 s5_4.5 s5_4.6 s5_4.8 s5_4.9 s5_5 s5_5.35 s6_4 s6_4.1 s6_4.2 s6_4.3 s6_4.35 s6_4.4 s6_4.5 s6_4.65 s6_4.7 s6_5 s6_5.2 s6_5.25 | xargs -P 4 -I{} bash -c 'one {}'
echo alldone
