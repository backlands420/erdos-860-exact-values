import sys,time,subprocess
from sat860 import build
from pysat.solvers import Solver
from sympy import primerange, prevprime
for n in primerange(int(sys.argv[1]),int(sys.argv[2])):
    W=2*prevprime(n) if n>2 else 1
    while True:
        cnf,P,O,z,c=build(n,W); t=time.time()
        with Solver(name='cadical195',bootstrap_with=cnf.clauses) as s:
            r=s.solve()
            if r:
                m=set(x for x in s.get_model() if x>0)
                offs={p:[a for a in range(p) if O[p][a] in m][0] for p in P}
                S=[p for p in P if z[p] in m]
                print(f"  SAT n={n} W={W} S={S} offs={ {p:offs[p] for p in S} } {time.time()-t:.1f}s",flush=True); W+=1
            else:
                print(f"n={n} h={W+1} (W={W} UNSAT {time.time()-t:.1f}s) 2q+1={2*prevprime(n)+1 if n>2 else 3}",flush=True); break
