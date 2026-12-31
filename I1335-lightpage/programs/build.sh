#!/bin/bash
# build.sh RUNS OUT.html : the page with its data inside
A=~/Source/choptuik-coordinator-kit/anim/lightwave; ~/Source/venv-i1239o/bin/python -B $A/export.py "$1" "$1/data.js" && python3 - "$1/data.js" "$2" "$A/page.html" <<'P'
import sys
d,o,p=sys.argv[1:]; t=open(p,encoding='utf-8').read(); assert t.count('/*DATA*/')==1; open(o,'w',encoding='utf-8').write(t.replace('/*DATA*/',open(d).read().strip()))
P
