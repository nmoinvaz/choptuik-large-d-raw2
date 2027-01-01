exec(open("p1.py").read().split("# a stored map point")[0])
import miss_map as mm
rows={(r["number"],r["ln_size"]):r for r in csv.DictReader(open("/Users/nathan/Worktrees/choptuik-large-d/branch/solver/inner_conv/data/miss_map.csv"))}
for rs in ("0.000000","1.200000","-1.200000"):
    row=rows[("0.500000",rs)]; w,A=float(row["omega"]),float(row["A"]); b=mm.scale(w)
    _,_,a0,w0,Y0,Z0=c.read(f"{S}/n1.txt")
    Yf,Zf=(c.fit(c.revar(c.extend(F,J),a0,b,J),M,J) for F in (Y0,Z0))
    r,g=ladder_held(Yf*(A/abs(Yf[0,0])),Zf,b,w)
    print(rs,"at stored omega, A:",["%.6e"%v for v in g],"stored",[row["g_re"],row["g_im"]])
