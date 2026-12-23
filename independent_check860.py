# Independent check for Erdos #860 (written separately by a second Claude session). lower: rebuild m by CRT from the offsets and count, on the integers
# m+1..m+W, the multiples of the primes in S; Hall fails if fewer than |S|. upper: own CNF (pysat CardEnc with a
# k-totalizer or sorting network) solved by Glucose 4 / MapleChrono; UNSAT means every W-window has distinct multiples.
import sys, json, glob, time
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver
def primes(n): return [p for p in range(2,n+1) if all(p%d for d in range(2,int(p**.5)+1))]
def check_lower(rec):
    W=rec['lower_W']; offs={int(k):v for k,v in rec['offsets'].items()}
    m=0; M=1
    for p,o in offs.items():
        r=(-1-o)%p
        while m%p!=r: m+=M
        M*=p
    if m==0: m=M
    mult=set(a for a in range(m+1,m+W+1) for p in offs if a%p==0)
    return m, len(mult), len(offs), all(p<=rec['n'] for p in offs)
def upper(n,W,enc,solver):
    P=primes(n); top=[0]
    def v(): top[0]+=1; return top[0]
    o={p:[v() for r in range(p)] for p in P}; z={p:v() for p in P}; c=[v() for i in range(W)]
    cl=[]
    for p in P:
        cl.append(o[p]); cl+=[[-o[p][a],-o[p][b]] for a in range(p) for b in range(a+1,p)]
        for i in range(W): cl.append([-z[p],-o[p][i%p],c[i]])
    card=CardEnc.atmost(lits=c+[-z[p] for p in P],bound=len(P)-1,top_id=top[0],encoding=enc)
    t=time.time()
    with Solver(name=solver,bootstrap_with=cl+card.clauses) as s: r=s.solve()
    return r, time.time()-t
if __name__=="__main__":
    d=sys.argv[1]
    if sys.argv[2]=="lower":
        for f in sorted(glob.glob(d+'/records/*.json'), key=lambda f: json.load(open(f))['n']):
            rec=json.load(open(f)); m,k,s,ok=check_lower(rec)
            print(f.split('/')[-1].split('\\')[-1], "n",rec['n'],"W",rec['lower_W'],"m match",m==int(rec['m']),"multiples",k,"<",s,k<s and ok, flush=True)
    else:
        enc={'kmt':EncType.kmtotalizer,'sn':EncType.sortnetwrk}[sys.argv[3]]; sv=sys.argv[4]
        for spec in sys.argv[5:]:
            n,h=map(int,spec.split(':'))
            r1,t1=upper(n,h-1,enc,sv); r0,t0=upper(n,h-2,enc,sv)
            print(f"n={n} h={h}: W={h-1} {'SAT' if r1 else 'UNSAT'} ({t1:.1f}s), W={h-2} {'SAT' if r0 else 'UNSAT'} ({t0:.1f}s) -> {'OK' if (not r1 and r0) else 'MISMATCH'}", flush=True)
