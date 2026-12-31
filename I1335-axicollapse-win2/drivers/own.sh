# family analysis with the extrema of the dispersing run alone: own.sh NAME...
cd /d/choptuik-axicollapse-out/r21 || exit 1
M=D:/choptuik-axicollapse/solver/matter
for n in "$@"; do
    mkdir -p $n
    [ -f $n/fits.csv ] && mv $n/fits.csv $n/fits_shared.csv
    [ -f $n/envelope.csv ] && mv $n/envelope.csv $n/envelope_shared.csv
    nice -n 10 /c/Users/nathan/Source/venv-i1274/Scripts/python.exe $M/axi_families.py D:/choptuik-axicollapse-out/bin/axi_v5.exe \
        $n.csv $n $n/fits.csv $n/envelope.csv --procs 1 --min 4 --own > $n/own.log 2>&1
    echo "$n exit $? $(grep -E '^p\*|FAIL' $n/own.log)"
done
date -u +%H:%M
