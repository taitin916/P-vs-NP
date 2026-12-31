#!/usr/bin/env python3
"""Ground truth with MiniSat (subprocess, 60 s timeout). Uses the GBD label when the solver times out."""
import csv, json, os, subprocess, time
ROOT=os.path.dirname(os.path.abspath(__file__))
rows=list(csv.DictReader(open(os.path.join(ROOT,'instances.csv'))))
def one(r):
    p=os.path.join(ROOT,r['path'])
    t0=time.perf_counter()
    try:
        cp=subprocess.run(['minisat',p,'/tmp/ms_out_%d.txt'%os.getpid()],capture_output=True,text=True,timeout=20)
        st={10:'sat',20:'unsat'}.get(cp.returncode,'unknown')
    except subprocess.TimeoutExpired:
        st='unknown'
    dt=round(time.perf_counter()-t0,3)
    lab=r['gbd_result'] if r['gbd_result'] in ('sat','unsat') else ''
    final=st if st!='unknown' else (lab or 'unknown')
    src='minisat' if st!='unknown' else ('GBD label' if lab else 'none')
    return r['group']+'/'+r['name'], dict(solver=st,seconds=dt,label=r['gbd_result'],truth=final,truth_source=src,agree=(not lab or st=='unknown' or lab==st))
from multiprocessing import Pool
with Pool(6) as pool:
    out=dict(pool.map(one, rows))
for r in []:
    p=os.path.join(ROOT,r['path'])
    t0=time.perf_counter()
    try:
        cp=subprocess.run(['minisat',p,'/tmp/ms_out.txt'],capture_output=True,text=True,timeout=20)
        st={10:'sat',20:'unsat'}.get(cp.returncode,'unknown')
    except subprocess.TimeoutExpired:
        st='unknown'
    dt=round(time.perf_counter()-t0,3)
    lab=r['gbd_result'] if r['gbd_result'] in ('sat','unsat') else ''
    final=st if st!='unknown' else (lab or 'unknown')
    src='minisat' if st!='unknown' else ('GBD label' if lab else 'none')
    out[r['group']+'/'+r['name']]=dict(solver=st,seconds=dt,label=r['gbd_result'],truth=final,truth_source=src,agree=(not lab or st=='unknown' or lab==st))
json.dump(out,open(os.path.join(ROOT,'solver_truth.json'),'w'),indent=1)
from collections import Counter
print(Counter(v['truth'] for v in out.values()), Counter(v['truth_source'] for v in out.values()), 'disagree', [k for k,v in out.items() if not v['agree']])
