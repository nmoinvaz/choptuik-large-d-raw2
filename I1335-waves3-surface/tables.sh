# the tracked tables of the second program and of the grids, rebuilt from the run outputs
P=C:/Users/nathan/Source/venv-i1326u/Scripts/python.exe
R=C:/Users/nathan/Source/out-waves3
export PYTHONUTF8=1 OPENBLAS_NUM_THREADS=1
cd C:/Users/nathan/Worktrees/choptuik-large-d/waves3/solver/newmath || exit 1
$P waves_higher.py collect $R/rw/*.csv --bygrid --out=waves_higher_rates_grids.csv || exit 1
$P waves_higher.py gather waves_higher_spectrum.csv $R/s1/spectrum*.csv $R/s1/[0-2]*.csv || exit 1
$P waves_higher.py gather waves_higher_resolve.csv $R/s1/resolve.csv || exit 1
$P waves_higher.py gather waves_higher_residual.csv $R/s1/residual*.csv || exit 1
$P waves_higher.py gather waves_higher_agree.csv $R/s1/agree_r2*.csv || exit 1
$P waves_higher.py onsets waves_higher_agree.csv waves_higher_rates.csv waves_higher_rates_grids.csv --solution=3 --out=waves_higher_onsets.csv || exit 1
$P waves_higher.py ends waves_higher_rates.csv --swap=waves_higher_rates_grids.csv --out=waves_higher_ends_diss100.csv --limit=waves_higher_limit_diss100.csv || exit 1
