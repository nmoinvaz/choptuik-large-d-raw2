import csv,collections,sys
fn=sys.argv[1] if len(sys.argv)>1 else 'eig_all.csv'
d=collections.defaultdict(list)
for r in csv.reader(open(fn)):
    t,D,l,M,g,Nx,beta,re,im,off=r; d[(t,float(D),int(l),int(M))].append((float(re),float(im),int(g),int(Nx),float(beta),float(off)))
print("| type | D | l | M | grids | max Re | at (Nx, beta, off-grid) | grids with Re > -0.5 | with Re > 0 |"); print("|---|---|---|---|---|---|---|---|---|")
for k in sorted(d,key=lambda k:(k[0],-k[1],k[2],k[3])):
    v=d[k]; m=max(v); gs=len({x[2] for x in v}); a=len({x[2] for x in v if x[0]>-0.5}); b=len({x[2] for x in v if x[0]>0})
    print(f"| {k[0]} | {k[1]:g} | {k[2]} | {k[3]} | {gs} | {m[0]:+.3f} | ({m[3]}, {m[4]}, {m[5]:.0e}) | {a} | {b} |")
