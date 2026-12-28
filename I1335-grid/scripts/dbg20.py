import sys; path=sys.argv[1]; Nx=int(sys.argv[2]); M=int(sys.argv[3]); K=sys.argv[4]; beta=sys.argv[5]; sys.argv=['x','--herm='+K,'--beta='+beta]
sys.path.insert(0,'~/wgridmodes/solver/inner_conv')
import numpy as np, mode_scalar_grid as g
B,S=g.case(path,1,Nx,M,'even'); A=g.pencil(S); o0,o1=S.cols['chi'][:2]
M1=A[0]+A[1]; M1[:,o0:o1]+=A[2]
rs=np.abs(M1).max(1); M1=M1/rs[:,None]; cs=np.abs(M1).max(0); M1=M1/cs[None,:]
u,sv,vh=np.linalg.svd(M1); print('sv smallest 6:',np.array2string(sv[-6:],precision=1),'cond',sv[0]/sv[-1])
for q in range(1,4):
    v=vh[-q].conj()/cs   # back to unknown scaling? keep balanced coords
    v=vh[-q].conj()
    print('null vec',q)
    for f in g.FIELDS:
        a0,a1=S.cols[f][:2]; vv=v[a0:a1].reshape(len(S.mset[f]),Nx); w=np.linalg.norm(vv)
        im=np.unravel_index(np.argmax(np.abs(vv)),vv.shape); print('   ',f,'norm %.2f'%w,'peak at harmonic',S.mset[f][im[0]],'node',im[1],'(x=%.3f)'%S.nd.x[im[1]])
    # left vector: which rows
    lu=u[:,-q]; nA=len(S.mset['A'])*Nx
    for e,(r0,r1,ms_) in enumerate([(0,nA,S.mset['A']),(nA,2*nA,S.mset['A']),(2*nA,3*nA,S.mset['A']),(3*nA,S.N,S.mset['B'])]):
        vv=lu[r0:r1].reshape(len(ms_),Nx); w=np.linalg.norm(vv); im=np.unravel_index(np.argmax(np.abs(vv)),vv.shape); print('    row-eq',['rth','tth','tr','W'][e],'norm %.2f'%w,'peak harmonic',ms_[im[0]],'node',im[1])
