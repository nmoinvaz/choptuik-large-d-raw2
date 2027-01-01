import numpy as np,sys
def events(r):
    s,t,h,c=r[:,0],r[:,2],r[:,3],r[:,5]; zc=[];ex=[]
    for j in range(len(h)-1):
        if h[j]*h[j+1]<0: zc.append((t[j]-h[j]*(t[j+1]-t[j])/(h[j+1]-h[j]),s[j],c[j]))
    for j in range(1,len(h)-1):
        if (h[j]-h[j-1])*(h[j+1]-h[j])<0:
            a=np.polyfit(t[j-1:j+2]-t[j],h[j-1:j+2],2); tx=-a[1]/(2*a[0])+t[j]; ex.append((tx,np.polyval(a,tx-t[j]),s[j],c[j]))
    return np.array(zc),np.array(ex)
if __name__=='__main__':
    z=np.load(sys.argv[1],allow_pickle=True); r=z['rec']; print(z['out'],r[-1].round(5))
    zc,ex=events(r); np.set_printoptions(linewidth=200,suppress=True)
    print('zero crossings tau,s,core'); print(zc.round(7)); print('extrema tau,H0,s,core'); print(ex.round(7))
