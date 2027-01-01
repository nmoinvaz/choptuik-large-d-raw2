cd C:/Users/nathan/Source/out-aim4
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
mid=$(D:/choptuik-lowd28/venv/Scripts/python.exe -I -B -c "import json; print(json.load(open('f11/k5h1_J320/border.json'))['lo'])")
PYTHONPATH=C:/Users/nathan/Source/out-aim12/pylib nice -n 10 D:/choptuik-lowd28/venv/Scripts/python.exe -B -W ignore -u s3d.py 320 1 5 s3_J320 $mid > r4_s3_J320.log 2>&1
echo "exit $? $(date -u +%H:%M)"
