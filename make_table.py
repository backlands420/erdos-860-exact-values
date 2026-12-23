import json,glob,os,sys
from sympy import prevprime
recs=sorted([json.load(open(f)) for f in glob.glob('records/rec_*.json')],key=lambda r:r['n'])
low=sorted([json.load(open(f)) for f in glob.glob('records/lower_*.json')],key=lambda r:r['n'])
rows=[];csv=["n,h,lower_W,upper_W,two_q_plus_1,S"]
for r in recs:
    n=r['n']; q=prevprime(n) if n>2 else None; b=2*q+1 if q else 3
    S=r['S']; mark="" if r['h']==b else " **(>)**"
    rows.append(f"| {n} | {r['h']} | {b}{mark} | {r['h']/n:.3f} | {{{', '.join(map(str,S))}}} |")
    csv.append(f"{n},{r['h']},{r['lower_W']},{r['upper_W']},{b},{' '.join(map(str,S))}")
exact={r['n'] for r in recs}
lw=[f"| {l['n']} | ≥ {l['h_at_least']} | {l['h_at_least']/l['n']:.3f} | {{{', '.join(l['offsets'])}}} |" for l in low if l['n'] not in exact]
open('table.csv','w').write("\n".join(csv)+"\n")
s=open('README.md').read().replace("TABLE","\n".join(rows))
if lw: s=s.replace("LOWER","\n**Certified lower bounds beyond the exact range** (explicit Hall witnesses in `records/lower_n.json`):\n\n| n | h(n) | ratio | Hall set |\n|---|---|---|---|\n"+"\n".join(lw)+"\n")
else: s=s.replace("LOWER","")
s=s.replace("NMAX",str(max(exact)))
open('README.md','w').write(s); print("ok",max(exact))
