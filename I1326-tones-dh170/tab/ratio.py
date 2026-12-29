import csv
R=list(csv.DictReader(open('merged.csv')))
print('sol  ratio miss_cor/miss_avg at dot 1, 2, middle, last | miss_cor 1, 2, middle, last | 1/w2 hint')
for k in (3,4,5,6,7,8,9,10,11,12,15):
    r=[x for x in R if int(x['solution'])==k]; n=len(r)
    ix=[0,1,n//2,n-1]
    print(k,' '.join('%.3f'%(float(r[i]['miss_corrected'])/float(r[i]['miss_averaged'])) for i in ix),'|',' '.join('%.4f'%float(r[i]['miss_corrected']) for i in ix))
