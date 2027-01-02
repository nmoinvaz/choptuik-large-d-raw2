import pickle,glob,sys
for f in sorted(glob.glob('st/%s_*.pkl'%sys.argv[1])):
    q=pickle.load(open(f,'rb'))
    if abs(q[5][2]-float(sys.argv[2]))<0.15: print(f,q[5][2],q[6])
