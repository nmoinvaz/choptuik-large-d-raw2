import json,glob,sys,math
D='/home/nathan/Source/out-nulledge/'
edge={320:-4.04867242e-5,640:-9.90946e-6,1280:-2.6354e-6}
files={320:glob.glob(D+'r1/s1c1_N320_*.jsonl'),640:glob.glob(D+'r1/s1c1_N640_*.jsonl'),1280:glob.glob(D+'r2/s1c1_N1280_tune.jsonl')}
bins=[(-11,-9.5),(-9.5,-8),(-8,-6),(-6,-4),(-4,-2),(-2,-0.5),(-0.5,0.5)]
for N,fs in files.items():
    rs={}
    for f in fs:
        for l in open(f):
            r=json.loads(l)
            if r.get('spec')!='s1:c:1' or r['N']!=N: continue
            rs[r['p']]=r
    print(N,len(rs),'runs; sides',{s:sum(1 for r in rs.values() if r.get('side')==s) for s in ('collapse','fade',None)})
    for lo,hi in bins:
        js=[r['j'] for p,r in rs.items() if r.get('j') and p!=edge[N] and lo<=math.log10(abs(p-edge[N])/abs(edge[N])+1e-300)<hi]
        print('  log10 rel dist [%g,%g): n=%d mean j=%s'%(lo,hi,len(js),'%.2f'%(sum(js)/len(js)) if js else '-'))
