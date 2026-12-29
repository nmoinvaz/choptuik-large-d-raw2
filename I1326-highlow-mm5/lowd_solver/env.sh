# env.sh THREADS: the low-D tools of this folder on THREADS threads
cd /Users/nathan/Source/out-highlow
export PY=/Users/nathan/Source/venv-1326k/bin/python PYTHONPATH=/Users/nathan/Source/md-107a-site PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
export RAYON_NUM_THREADS=$1 OMP_NUM_THREADS=$1 OPENBLAS_NUM_THREADS=$1 VECLIB_MAXIMUM_THREADS=$1
export CHAIN="$PY tool/log_chain.py" TEST="$PY tool/log_inputs.py"
