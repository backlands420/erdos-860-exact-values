# Independent SAT check for Erdos #860: is there an offset choice + Hall-violating prime set for window W?
import sys,time
from pysat.formula import CNF, IDPool
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver
from sympy import primerange
def build(n,W):
    P=list(primerange(2,n+1)); vp=IDPool(); cnf=CNF()
    O={p:[vp.id(('o',p,r)) for r in range(p)] for p in P}
    z={p:vp.id(('z',p)) for p in P}; c=[vp.id(('c',i)) for i in range(W)]
    for p in P:
        cnf.append(O[p])
        for a in range(p):
            for b in range(a+1,p): cnf.append([-O[p][a],-O[p][b]])
        for i in range(W): cnf.append([c[i],-z[p],-O[p][i%p]])
    lits=c+[-z[p] for p in P]
    card=CardEnc.atmost(lits=lits,bound=len(P)-1,top_id=vp.top,encoding=EncType.seqcounter)
    cnf.extend(card.clauses)
    return cnf,P,O,z,c
if __name__=="__main__":
    n=int(sys.argv[1]); W=int(sys.argv[2]); proof=len(sys.argv)>3
    cnf,P,O,z,c=build(n,W)
    cnf.to_file(f"cnf_{n}_{W}.cnf")
    t=time.time()
    with Solver(name='cadical195',bootstrap_with=cnf.clauses,with_proof=proof) as s:
        r=s.solve()
        print("n",n,"W",W,"SAT" if r else "UNSAT","%.1fs"%(time.time()-t),flush=True)
        if r:
            m=set(x for x in s.get_model() if x>0)
            offs={p:[a for a in range(p) if O[p][a] in m][0] for p in P}
            S=[p for p in P if z[p] in m]; print(offs,S)
        elif proof:
            with open(f"proof_{n}_{W}.drat","w") as f: f.write("\n".join(s.get_proof())+"\n")
