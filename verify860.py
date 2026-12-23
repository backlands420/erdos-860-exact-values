#!/usr/bin/env python3
"""Independent checker for Erdos #860 table.
lower n W S offs : builds m by CRT and checks that in the W integers m+1..m+W
                   the primes of S have fewer than |S| distinct multiples (Hall fails) => h(n) >= W+2
upper n W        : writes an independent CNF (totalizer encoding) whose UNSAT means every
                   window of W consecutive integers admits distinct multiples => h(n) <= W+1.
                   Proof checked separately with drat-trim."""
import sys, json, subprocess
def primes_upto(n):
    s=[True]*(n+1); s[0]=False
    if n>=1: s[1]=False
    for i in range(2,int(n**.5)+1):
        if s[i]:
            for j in range(i*i,n+1,i): s[j]=False
    return [i for i in range(n+1) if s[i]]
def crt(res):
    x,M=0,1
    for p,r in res:
        # solve x' = x mod M, x' = r mod p
        t=((r-x)*pow(M,-1,p))%p; x+=M*t; M*=p
    return x,M
def lower(n,W,S,offs):
    P=set(primes_upto(n)); assert set(S)<=P and len(S)>0
    # want p | m+1+offs[p]  ->  m = -1-offs[p] mod p
    m,M=crt([(p,(-1-offs[p])%p) for p in S])
    if m==0: m+=M
    window=range(m+1,m+W+1)
    hit=set(a for a in window for p in S if a%p==0)
    # Hall: |N(S)| < |S|
    assert len(hit)<len(S), (len(hit),len(S))
    return m,len(hit)
def upper_cnf(n,W,path):
    P=primes_upto(n); nv=[0]
    def new(): nv[0]+=1; return nv[0]
    O={p:[new() for _ in range(p)] for p in P}
    Z={p:new() for p in P}; C=[new() for _ in range(W)]
    cl=[]
    for p in P:
        cl.append(O[p][:])
        cl+= [[-O[p][a],-O[p][b]] for a in range(p) for b in range(a+1,p)]
        for i in range(W): cl.append([-Z[p],-O[p][i%p],C[i]])
    # sum(C)+sum(not Z) <= |P|-1  via totalizer
    lits=C+[-Z[p] for p in P]; K=len(P)-1
    def tot(ls):
        if len(ls)==1: return [ls[0]]
        a=tot(ls[:len(ls)//2]); b=tot(ls[len(ls)//2:])
        out=[new() for _ in range(min(len(a)+len(b),K+1))]
        for i in range(len(a)+1):
            for j in range(len(b)+1):
                k=i+j
                if k==0 or k>len(out): continue
                c=[out[k-1]]
                if i>0: c.append(-a[i-1])
                if j>0: c.append(-b[j-1])
                cl.append(c)
        return out
    out=tot(lits)
    if len(out)>K: cl.append([-out[K]])
    with open(path,'w') as f:
        f.write(f"p cnf {nv[0]} {len(cl)}\n")
        for c in cl: f.write(" ".join(map(str,c))+" 0\n")
if __name__=="__main__":
    if sys.argv[1]=="lower":
        n,W=int(sys.argv[2]),int(sys.argv[3]); offs={int(k):v for k,v in json.loads(sys.argv[4]).items()}
        print("OK lower",n,W,lower(n,W,list(offs),offs))
    else:
        upper_cnf(int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]); print("written")
