cd /home/nathan/Worktrees/choptuik-large-d/existrev
for m in none coef sign window mass; do
  echo "== mutate=$m"
  nice -n 10 /home/nathan/Source/venv-1326k/bin/python solver/rt/exrev_defect.py /home/nathan/Source/out-existrev/r1/w1.json --windows 1 --us 0.5 --angles 3 --steps 20 $( [ $m = none ] || echo --mutate=$m ) | grep -E "window 1:|PASS|FAIL"
  echo "exit ${PIPESTATUS[0]}"
done
