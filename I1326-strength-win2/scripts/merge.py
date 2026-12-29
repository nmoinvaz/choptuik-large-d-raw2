import csv, glob
O='D:/choptuik-strength-out'; dst='D:/choptuik-strength/solver/newmath/pull_strength_terms.csv'
rows={}; head=None
for f in [dst]+sorted(glob.glob(O+'/terms_*.csv')):
    r=list(csv.reader(open(f))); head=r[0]
    for row in r[1:]:
        rows[(int(row[0]),int(row[2]),int(row[1]),row[7])]=row
with open(dst,'w',newline='') as h:
    w=csv.writer(h,lineterminator='\n'); w.writerow(head); w.writerows(rows[k] for k in sorted(rows))
print(len(rows)//6, 'blocks')
