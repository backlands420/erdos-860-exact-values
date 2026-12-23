import sys,json,subprocess,time,os
from verify860 import lower, upper_cnf, primes_upto
from sat860 import build
from pysat.solvers import Solver
from pysat.formula import CNF
def witness(n,W):
    cnf,P,O,z,c=build(n,W)
    with Solver(name='cadical195',bootstrap_with=cnf.clauses) as s:
        if not s.solve(): return None
        m=set(x for x in s.get_model() if x>0)
        return {p:[a for a in range(p) if O[p][a] in m][0] for p in P if z[p] in m}
def upper(n,W,d):
    f=f"{d}/upper_{n}_{W}.cnf"; upper_cnf(n,W,f)
    c=CNF(from_file=f); t=time.time()
    s=Solver(name='cadical195',bootstrap_with=c.clauses,with_proof=True); r=s.solve()
    assert not r
    pr=f"{d}/upper_{n}_{W}.drat"; open(pr,'w').write('\n'.join(s.get_proof())+'\n'); s.delete()
    out=subprocess.run(['./drat-trim',f,pr],capture_output=True,text=True).stdout
    ok='s VERIFIED' in out
    sz=os.path.getsize(pr); subprocess.run(["gzip","-f","-9",pr]); os.remove(f)
    return ok,time.time()-t,sz
d='cert'; os.makedirs(d,exist_ok=True)
for n,h in [tuple(map(int,x.split(':'))) for x in sys.argv[1:]]:
    W=h-1
    wit=witness(n,W-1); assert wit
    m,k=lower(n,W-1,list(wit),wit)
    ok,t,sz=upper(n,W,d)
    rec=dict(n=n,h=h,lower_W=W-1,S=sorted(wit),offsets={str(p):wit[p] for p in sorted(wit)},m=str(m),multiples=k,upper_W=W,drat_verified=ok,secs=round(t,1),proof_bytes=sz)
    print(json.dumps(rec),flush=True)
    open(f"{d}/rec_{n}.json","w").write(json.dumps(rec))
