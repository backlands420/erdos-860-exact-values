#!/usr/bin/env python3
"""Re-check everything: python3 check_all.py [max_n]
 - every lower witness (records/rec_n.json and records/lower_n.json) by direct integer arithmetic;
 - every upper bound: regenerate the CNF with verify860.upper_cnf and check the DRAT proof with ./drat-trim.
   (proof for n=89 is split: cat proofs/upper_89_183.drat.gz.part* > proofs/upper_89_183.drat.gz)"""
import json,glob,subprocess,sys,os,gzip,shutil,hashlib
from verify860 import lower, upper_cnf
maxn=int(sys.argv[1]) if len(sys.argv)>1 else 10**9
for f in sorted(glob.glob('records/*.json')):
    r=json.load(open(f)); n=r['n']
    if n>maxn: continue
    offs={int(k):v for k,v in r['offsets'].items()}
    m,k=lower(n,r['lower_W'],list(offs),offs); assert str(m)==r['m']
    line=f"n={n}: lower OK (window {r['lower_W']}, {k} multiples for {len(offs)} primes)"
    if 'upper_W' in r:
        W=r['upper_W']; cnf=f"/tmp/u_{n}_{W}.cnf"; upper_cnf(n,W,cnf)
        pz=f"proofs/upper_{n}_{W}.drat.gz"
        if not os.path.exists(pz):
            parts=sorted(glob.glob(pz+'.part*'))
            with open(pz,'wb') as o:
                for p in parts: o.write(open(p,'rb').read())
        pr=f"/tmp/u_{n}_{W}.drat"
        with gzip.open(pz,'rb') as i, open(pr,'wb') as o: shutil.copyfileobj(i,o)
        out=subprocess.run(['./drat-trim',cnf,pr],capture_output=True,text=True).stdout
        assert 's VERIFIED' in out, out[-500:]
        line+=f"; upper OK (window {W} UNSAT, DRAT verified) => h({n}) = {r['h']}"
        os.remove(pr)
    print(line,flush=True)
