# usage: bash mend.sh  (p = 0.000186112518 next to p*: the reference from r = 1.15, its floor, and the ends from r = 1.00:
# as it was (control), A speed 1.10 and 1.25, B margin 32, C the margin filled)
export PYTHONIOENCODING=utf-8 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd /d/choptuik-1331control-out/tuned
NB=D:/choptuik-1331control-venv/Scripts/python.exe
S=D:/choptuik-1331control/solver/matter/near_tuned.py
P=0.00018611251768261333
AT=0.55,0.59,0.597,0.602,0.606,2.0
run() {  # out K extra...
  o=$1; K=$2; shift 2
  timeout 3600 $NB $S run --data=st/s2_K$K.npz --E=1e-5 --p=$P --zeros=40 "$@" --out=mend/$o.npz > mend/$o.log 2>&1 &
}
run ref   1024 --at=$AT
run floor 1024 --at=$AT --chunk=8
run old   1024 --x0=1.00 --at=$AT
run A110  1024 --x0=1.00 --speed=1.10 --at=$AT
run A125  1024 --x0=1.00 --speed=1.25 --at=$AT
run B     1024 --x0=1.00 --margin=32 --at=$AT
run C     1024 --x0=1.00 --fill --at=$AT
run A110_512 512 --x0=1.00 --speed=1.10
run A125_512 512 --x0=1.00 --speed=1.25
run B_512    512 --x0=1.00 --margin=32
run C_512    512 --x0=1.00 --fill
wait
run A110_t 1024 --x0=1.00 --speed=1.10
run A125_t 1024 --x0=1.00 --speed=1.25
run B_t    1024 --x0=1.00 --margin=32
run C_t    1024 --x0=1.00 --fill
wait
echo "done $(date -u '+%H:%M:%S')"
for o in ref floor old A110 A125 B C A110_512 A125_512 B_512 C_512 A110_t A125_t B_t C_t; do
  echo "$o $(grep -o '"outcome": "[^"]*"\|"why": "[^"]*"' mend/$o.log | tr '\n' ' ') $(grep -o '"t_end": [^,]*\|"end": [^,]*' mend/$o.log | tr '\n' ' ')"
done
