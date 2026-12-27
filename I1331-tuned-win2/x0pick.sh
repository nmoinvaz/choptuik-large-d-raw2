# usage: bash x0pick.sh  (the five starts of the end at the two runs next to p*)
export PYTHONIOENCODING=utf-8 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd /d/choptuik-1331control-out/tuned
NB=D:/choptuik-1331control-venv/Scripts/python.exe
for x in 1.10 1.05 1.02 1.00 0.95; do
  timeout 3600 $NB x0pick.py $x 0.00018611251768261333 x0pick/x${x}_bh.json > x0pick/x${x}_bh.log 2>&1 &
  timeout 3600 $NB x0pick.py $x 0.0001861125246596545 x0pick/x${x}_no.json > x0pick/x${x}_no.log 2>&1 &
done
wait
for x in 1.10 1.05 1.02 1.00 0.95; do
  for s in bh no; do
    jq -r '"x0 \(.x0) p \(.p): passes \(.passes), \(.outcome) \(.why), t \(.t_end), end \(.end), first any-cell 0.5 at \(.any_cell), deep at \(.deep_cell), M under 0.1 at \(.M_low), largest all \(.largest_all) deep \(.largest_deep), M/max \(.m_left) least \(.least_m_left), s \(.smin_deep)"' x0pick/x${x}_$s.json
  done
done
