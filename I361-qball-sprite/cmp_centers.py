import json,sys
import numpy as np
def load(p):
    o=json.load(open(p)); d={}
    for k,y in enumerate(o['Y']):
        for v in y: d[(k,v[0],v[1])]=complex(v[2]+v[4],v[3]+v[5])
    return o,d
for a,b in (("box1","box1p"),("box3","box3p"),("box2p","box2p")):
    oa,da=load(f"/home/sprite/outqball/centers/{a}.poly.json"); ob,db=load(f"/home/sprite/outqball/centers/{b}.poly.json")
    keys=set(da)|set(db); K=len(oa['w']); 
    diff={k:abs(da.get(k,0)-db.get(k,0)) for k in keys}
    mx=max(diff.values()); 
    perk=[sum(v for (kk,j,m),v in diff.items() if kk==k) for k in range(K)]
    w=max(abs(float(x)-float(y)) for x,y in zip(oa['w'],ob['w']))
    print(a,b,"K",K,len(oa['Y']),len(ob['Y']),"max coefficient diff %.3e"%mx,"sum over k of l1 diff %.3e"%sum(perk),"max_k l1 %.3e"%max(perk),"omega max diff %.3e"%w)
