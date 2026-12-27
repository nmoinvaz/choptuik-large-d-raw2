# usage: bash step34.sh  (the scan of E = 0, then the wide scan of E = 1e-5 at K = 512, each with its table)
cd /d/choptuik-1331control-out/tuned
bash scan_wide.sh 1024 0 -0.008 0.008 bis/s2_K1024_a_E0
bash scan_wide.sh 512 1e-5 -0.08 0.08 bis/wide_s2_K512_a_E1e-5
export PYTHONIOENCODING=utf-8 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
NB=D:/choptuik-1331control-venv/Scripts/python.exe
S=D:/choptuik-1331control/solver/matter/near_tuned.py
timeout 900 $NB $S ends bis/s2_K1024_a_E0 --out=ends_s2_E0.csv > ends_s2_E0.txt
timeout 900 $NB $S ends bis/wide_s2_K512_a_E1e-5 --out=ends_wide.csv > ends_wide.txt
echo "tables done $(date -u '+%H:%M:%S')"
