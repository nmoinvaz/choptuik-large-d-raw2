import sys, csv
sys.path.insert(0, ".")
import miss_branch as B
m=B.m
S,E="/Users/nathan/Source/out-branch/states_alt/I1326-dseries-dh610/states","/Users/nathan/Source/out-branch/target/release/ladder"
q=m.known(S)
old={(r["number"],r["ln_size"]):list(r.values()) for r in csv.DictReader(open("data/miss_map.csv"))}
for way in (1,-1):
    for r,w,A,b,Y,Z,g in B.walk(q,E,0.5,[way*0.1*i for i in range(25)]):
        o=old[("0.500000",f"{r if r else 0:.6f}")]; w0,A0=float(o[2]),float(o[3]); b0=m.scale(w0)
        Y0,Z0=(B.c.fit(B.c.revar(F,b,b0,m.J),m.M,m.J) for F in (Y,Z))
        h=B.solve(E,m.M,m.J,b0,w0,Y0*(A0/abs(Y0[0,0])),Z0)[2]
        if B.row(0.5,r,w0,A0,h)!=o:
            g0=complex(float(o[4]),float(o[5])); print(r, "w off %.1e"%(w-w0), "g at stored w,A",abs(h-g0)/abs(g0), "g at root",abs(g-g0)/abs(g0), o[4:], "%.6e %.6e"%(h.real,h.imag))
