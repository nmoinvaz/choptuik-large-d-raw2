"""(E7), (E8) and the joining of Step 4; control: a wrong phi_2"""
import sys,time; sys.path.insert(0,sys.path[0]); from core_hi import *
import math
A=lambda x: float(abs(x).mid()); t0=time.time(); J=8
# control: phi_2 off by one part in 1000
q=acb(1); v=acb(0,8); ph=solve_ser(v,q,J)
for R in (60,120,240):
    e=acb(1)/R; f=solve(v,e,q); s=sum(e**i*ph[i]*(acb(arb('1.001')) if i==2 else 1) for i in range(5)); print('control, phi_2 times 1.001: |f-S_5||eps|^-5|v|^-3 at 1/eps',R,'= %.2f'%(A(f-s)*R**5*8.0**-3))
def series(eta,q):
    v=acb(0,eta); ph=solve_ser(v,q,J,X=110); ctx.cap=J
    d=acb_series([ph[i].conjugate()*(-1)**i-ph[i] for i in range(J)],J); l=d.log(); return ph,[l[i].imag for i in range(J)]
def om(z,L,q): return L*((1+z).log()+1/(1+z)-1) if A(q-1)==0 else L*((1+q*z).log()-q*(1+z).log())/(1-q)
for q in (acb(1),acb(arb('0.5'))):
    print('q',float(q.real.mid()))
    for eta in (8,10,12):
        ph,al=series(eta,q); print(' eta',eta,'arg delta = (%.6f pi) + even coefficients'%(float(al[0].mid())/math.pi),['%.0e'%abs(float(al[i].mid())) for i in (2,4,6)],' alpha_1,3,5 =',[al[i].str(8,radius=False) for i in (1,3,5)])
        for R in (60,120,240):
            e=acb(1)/R; f1=solve(acb(0,eta),e,q,X=110); fc=solve(acb(0,eta),-e,q,X=110).conjugate(); a=(fc-f1).log().imag; a=a+2*arb.pi()*round(float(((sum((al[k]*(arb(1)/R)**k for k in range(J)),arb(0))-a)/(2*arb.pi())).mid()))
            rem=[]; s=al[0]
            for JJ in (1,3,5,7):
                rem.append(abs(float((a-s).mid()))*R**JJ/float(eta)**(JJ+2)); s=s+al[JJ]*(arb(1)/R)**JJ
            print('    r',R,' |arg delta - terms below J| r^J eta^-(J+2), J=1,3,5,7:',' '.join('%.2e'%x for x in rem))
# joining: alpha_i+b_i -> gamma_i
def b(i,eta,K,q):
    """coefficient of r^-i in B = -Im om(zeta0)+arg(zeta0)/2-Im sum_{l=2}^K lambda^(1-l) T_l(i eta/r)"""
    ctx.cap=i+4; N=i+3; z=acb_series([0,acb(0,eta)],N+1); 
    # om/lambda as a series in z: om_z = z/(2(1+z)(1+q z))
    w=(acb_series([0,1],N+1)/(2*(1+acb_series([0,1],N+1))*(1+q*acb_series([0,1],N+1)))); co=[acb(0)]+[w[k]/(k+1) for k in range(N)]
    tot=arb(0); k=i+2; tot-= (co[k]*acb(0,eta)**k).imag
    tot+= ((acb(0,eta))**i*(-1)**(i+1)/i).imag/2      # arg zeta_0 = Im ln(1+z)
    for l in range(2,K+1):
        for m,cs in G[l].items():                      # G_l z^(1-2l): power p=m+1-2l, integral z^(p+1)/(p+1)
            p=m+2-2*l
            if p!=0 and 2*l-2+p==i: tot-=(ev(cs,q)*acb(0,eta)**p/p).imag
    return tot
g3=lambda q: 0.28996560-2.160352*q-0.794944*q*q-0.165170*q**3
for q in (acb(1),acb(arb('0.5'))):
    qq=float(q.real.mid()); g1=-math.pi/2*0.9102721693395*(1+qq); print('q',qq,'gamma_1 from the printed g_1: %.10f, gamma_3 from g_3: %.5f'%(g1,-math.pi/2*g3(qq)))
    tab={}
    for eta in (8,10,12,14,16):
        ph,al=series(eta,q); ctx.cap=J
        for i in (1,3): 
            for K in (2,3,4): tab[eta,i,K]=float((al[i]+b(i,arb(eta),K,q)).mid())
        print('  eta',eta,' (alpha_1+b_1-gamma_1) eta^(2K-1), K=2,3,4:',' '.join('%.3f'%((tab[eta,1,K]-g1)*eta**(2*K-1)) for K in (2,3,4)),'  (alpha_3+b_3-gamma_3) eta^(2K-3), K=2,3,4:',' '.join('%.2f'%((tab[eta,3,K]+math.pi/2*g3(qq))*eta**(2*K-3)) for K in (2,3,4)))
print('time',round(time.time()-t0,1))
