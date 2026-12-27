import sys,numpy as np
z=np.load(sys.argv[1]); n=float(z['n']);Delta=float(z['Delta'])
B0,B1,M0,M1,P0,P1=(z[k] for k in 'B0 B1 M0 M1 P0 P1'.split())
M=len(B0); q=2**-.5; b0=n/(n-1)
tau=np.arange(M)*Delta/(2*M)
# periodic spectral derivative for B0 (period Delta/2: b depends on m^2) on M points
k=np.fft.fftfreq(M,Delta/(2*M)/(2*np.pi)*1.0)  # angular freq per unit tau
def D(f): return np.fft.ifft(1j*np.fft.fftfreq(M,Delta/(2*M))*2*np.pi*np.fft.fft(f)).real
def Da(f): # antiperiodic: use 2M extension
    g=np.r_[f,-f]; N=2*M
    return np.fft.ifft(1j*np.fft.fftfreq(N,Delta/N)*2*np.pi*np.fft.fft(g)).real[:M]
# half echo with m>0 plateau: choose index range where M0>0 else flip sign
sgn=1 if M0.max()>-M0.min() else -1
d=1-2*M0**2
db=B0-b0; 
# predicted linear relations (sign-symmetric: m->-m,p->-p)
c=4*b0*q
dm=sgn*M0-q; dp=sgn*P0+q
print('max|b-b0| on plateau region, n',n)
i0=np.argmin(d)
for i in range(M):
    if d[i]<0.15 and abs(db[i])>0:
        lam=D(db)[i]/db[i]
        # eq (4): db_tau = n db - c dm ; check residual
        r4=D(db)[i]-(n*db[i]-c*dm[i]*sgn*sgn)
        al=B1[i]/db[i]
        # eq (1): db_s = -n db - c dp
        r1=B1[i]-(-n*db[i]-c*dp[i])
        pred=n*(4-lam)/(2*lam-n)
        print(f'tau {tau[i]:.3f} d {d[i]:.4f} db {db[i]:+.3e} lam_b {lam:+.2f} alpha_b {al:+.2f} alpha_pred(lam) {pred:+.2f} | r4/db {r4/db[i]:+.2f} r1/db {r1/db[i]:+.2f}  dm {dm[i]:+.2e} dp {dp[i]:+.2e}')
