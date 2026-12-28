import csv,sys
rows=list(csv.DictReader(open('~/whorizwave/solver/cauchy/data/cauchy_horizon.csv')))
cone={}
for r in csv.DictReader(open('~/whorizwave/solver/cauchy/data/cone_data.csv')): cone.setdefault((r['solution'],r['D']),set()).add(int(r['M']))
want=[l.split() for l in open(sys.argv[1]) if l.strip() and not l.startswith('#')]
for sol,D,M,*extra in want:
    c=[r for r in rows if r['solution']==sol and r['D']==D and int(r['M'])==int(M) and not r['harmonics']]
    assert c,(sol,D,M)
    r=c[0]; cm=sorted(cone[(sol,D)])
    base=[m for m in cm if m<=int(M)]
    CM=max(base) if base else None
    pts = '' if int(M) in cm else f'--points={M}'
    CM = int(M) if int(M) in cm else max(base)
    print(f"s{sol}_D{D} {D}:{CM}:{sol} {r['bits']} {r['J']} {r['Jc']} {r['s0']} {r['send']} {r['tol']} {pts} --mb={M} --p1={r['p1']} {' '.join(extra)}".strip())
