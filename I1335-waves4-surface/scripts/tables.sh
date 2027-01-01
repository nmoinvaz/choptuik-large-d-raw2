#!/bin/sh
# usage: tables.sh   every table of solution 4 (and solution 3 at l = 8 and 64) from the runs in hand, into the worktree
O=C:/Users/nathan/Source/out-waves4
export PYTHONUTF8=1
cd C:/Users/nathan/Worktrees/choptuik-large-d/waves4/solver/newmath || exit 1
w() { C:/Users/nathan/Source/venv-i1326u/Scripts/python.exe waves_higher.py "$@" > /dev/null || echo "exit $? from $1"; }
w collect $O/rw/*.csv --bygrid --ranks=4 --out=waves_higher_rates4.csv
w collect $O/rw/*.csv --bygrid --off-cone --out=waves_higher_lead4.csv
w gather waves_higher_spectrum4.csv $O/spec/*.csv
[ -f waves_higher_agree4.csv ] && mv waves_higher_agree4.csv $O/ctl/agree4_old.csv.$(date +%s)
s=$O/spec
agree() { C:/Users/nathan/Source/venv-i1326u/Scripts/python.exe waves_higher.py agree --spectra=$1 --rings=waves_higher_lead4.csv --smooth --diss=1000 --out=waves_higher_agree4.csv | tail -4; }
if [ -f $s/D4.2_l16_N192_nt6400_k8.csv ] && [ -f $s/D4.2_l16_N256_nt3200_k8.csv ]; then
  agree $s/D4.2_l16_N192_nt3200_k8.csv,$s/D4.2_l16_N256_nt3200_k8.csv,$s/D4.2_l16_N192_nt6400_k8.csv
fi
if [ -f $s/speed_s3_D4.1_l16_N160_nt6400.csv ]; then agree $s/speed_s3_D4.1_l16_N160_nt3200.csv,$s/speed_s3_D4.1_l16_N192_nt3200.csv,$s/speed_s3_D4.1_l16_N160_nt6400.csv; fi
if [ -f $s/D4.4_l16_N192_nt6400_k8.csv ]; then agree $s/D4.4_l16_N192_nt3200_k8.csv,$s/D4.4_l16_N256_nt3200_k8.csv,$s/D4.4_l16_N192_nt6400_k8.csv; fi
if [ -f $s/D4.1_l32_N384_nt3200_k8.csv ] && [ -f $s/D4.1_l32_N320_nt6400_k8.csv ]; then
  agree $s/D4.1_l32_N320_nt3200_k8.csv,$s/D4.1_l32_N384_nt3200_k8.csv,$s/D4.1_l32_N320_nt6400_k8.csv
fi
w onsets waves_higher_agree4.csv waves_higher_lead4.csv --out=waves_higher_onsets4.csv
w ends4 waves_higher_onsets4.csv --out=waves_higher_ends4.csv
w limit4 waves_higher_ends.csv waves_higher_ends4.csv --out=waves_higher_limit4.csv
w score waves_higher_ends4.csv waves_higher_lead4.csv --forecast=waves_higher_forecast4.csv --out=waves_higher_score4.csv
cat waves_higher_ends4.csv waves_higher_limit4.csv waves_higher_score4.csv
