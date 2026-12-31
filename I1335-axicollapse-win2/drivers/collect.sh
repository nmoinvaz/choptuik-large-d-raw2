# gather every analyzed family into the three tracked tables and draw the picture
cd /d/choptuik-axicollapse/solver/matter || exit 1
PY=/c/Users/nathan/Source/venv-i1274/Scripts/python.exe
R=D:/choptuik-axicollapse-out
dirs=""
for f in $R/r2*/*/fits.csv; do dirs="$dirs ${f%/fits.csv}"; done
$PY axi_growth.py collect data/axi_growth.csv data/axi_growth_runs.csv data/axi_growth_bisect.csv $dirs || exit 1
$PY axi_growth.py plot data/axi_growth.csv data/axi_growth.svg
