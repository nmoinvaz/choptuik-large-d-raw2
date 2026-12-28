"""xtest_spec.py WORKDIR LABEL: write WORKDIR/spec_LABEL.json for the small node (e 1/98, J 8, M 5) using WORKDIR/in/ (c90_73r_90_100.npz, f90r.pkl, f90rx12.pkl)"""
import json
import os
import sys

wd, label = sys.argv[1], sys.argv[2]
spec = dict(id="small", e="1/98", center=f"{wd}/in/c90_73r_90_100.npz", rho="1/25", J=8, M=5, M2=11, Lm=40, N1=20, J0=45, lean=1,
            fields=f"{wd}/in/f90r.pkl", fields_x=f"{wd}/in/f90rx12.pkl", threads=2)
json.dump(spec, open(f"{wd}/spec_{label}.json", "w"), indent=1)
print(f"{wd}/spec_{label}.json")
