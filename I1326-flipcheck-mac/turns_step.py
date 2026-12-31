"""turns_step.py: w = 2 pi mu and J = (n/2)(Delta/(2w) - 1) of every stored state in RT's form (header mu is the last number of the state), and the step of J from one solution to the next at one D"""
import sys,glob,os,struct,math,csv
def head(p):
    D=M=None; n=0; last=None
    with open(p) as f:
        for i,l in enumerate(f):
            if l.startswith('D '): D=float(l.split()[1])
            elif l.startswith('M '): M=int(l.split()[1])
            last=l if l.strip() else last
    v=last.split()[0]; return D,struct.unpack('>d',bytes.fromhex(v))[0]
if __name__=='__main__':
    for p in sys.argv[1:]:
        try: D,mu=head(p); print(f'{p.split("/")[-2]}/{os.path.basename(p)},{D:.9g},{mu:.12f}')
        except Exception as e: print('skip',p,e,file=sys.stderr)
