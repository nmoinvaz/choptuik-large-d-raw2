# pilot: one high point, time and J convergence
import sys, time, os
argv=list(sys.argv); sys.argv=[sys.argv[0]]
sys.path.insert(0,".")
import miss_branch as B
m=B.m
S,E="/Users/nathan/Source/out-branch/law/states","/Users/nathan/Source/out-branch/ladder.bin"
x=float(argv[1])
m.TOP=21
t=time.time(); q=m.known(S); print("known",time.time()-t, flush=True)
for J in map(int,argv[2:]):
    m.J=J; t=time.time(); n=0; last=None
    for out in B.walk(q,E,x,B.ladder_to(1.8)):
        last=out; n+=1
        if n<3 or n%6==0: print("  step",n-1,"%.1f"%(time.time()-t), flush=True)
    r,w,A,b,Y,Z,g=last
    print(x,J,n,"r",r,"w",w,"A",A,"a",b,"g",g,abs(g),"%.1fs"%(time.time()-t), flush=True)
