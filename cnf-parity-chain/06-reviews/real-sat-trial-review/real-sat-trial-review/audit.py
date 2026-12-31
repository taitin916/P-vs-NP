#!/usr/bin/env python3
import json, csv, os, sys, hashlib, collections, itertools
ROOT=sys.argv[1]; OUT=sys.argv[2]
def parse_cnf(path):
    nv=None; clauses=[]; cur=[]
    with open(path,'rb') as f: data=f.read()
    text=data.decode('utf-8',errors='replace')
    for line in text.splitlines():
        line=line.strip()
        if not line or line[0] in 'c%': 
            if line.startswith('%'): break
            continue
        if line.startswith('p '):
            parts=line.split(); nv=int(parts[2]); declared=int(parts[3]); continue
        for tok in line.split():
            v=int(tok)
            if v==0:
                clauses.append(tuple(cur)); cur=[]
            else: cur.append(v)
    return nv,declared,clauses,hashlib.sha256(data).hexdigest(),len(data)

def gf2_inconsistent(eqs):
    # eqs: (vars tuple, rhs) sum x_i = rhs mod2. Return True if inconsistent.
    rows=[]
    for vs,rhs in eqs:
        rows.append((set(vs),rhs&1))
    piv={}
    for s,r in rows:
        s=set(s)
        while s:
            p=min(s)
            if p not in piv:
                piv[p]=(s,r); break
            ps,pr=piv[p]; s^=ps; r^=pr
        else:
            if r: return True
    return False

rows=list(csv.DictReader(open(os.path.join(ROOT,'instances.csv'))))
res=json.load(open(os.path.join(ROOT,'results.json')))
raw=json.load(open(os.path.join(ROOT,'results_raw.json')))
truth=json.load(open(os.path.join(ROOT,'solver_truth.json')))
resmap={(r['group'],r['name']):r for r in res['results']}
audit={'problems':[],'notes':collections.Counter(),'mine_cert_checks':collections.Counter(),'theirs_cert_checks':collections.Counter(),
       'cnf_hash_dupes':[],'share_mismatches':[],'entries_mismatches':[]}
hashes={}
cnfs={}
for row in rows:
    key=(row['group'],row['name']); path=os.path.join(ROOT,row['path'])
    if not os.path.exists(path): audit['problems'].append(f'missing cnf {key}'); continue
    nv,decl,clauses,h,size=parse_cnf(path); cnfs[key]=(nv,clauses)
    hashes.setdefault(h,[]).append('/'.join(key))
    r=resmap.get(key)
    if not r: audit['problems'].append(f'missing result {key}'); continue
    if r['vars']!=nv: audit['problems'].append(f'vars mismatch {key} {r["vars"]} vs header {nv}')
    if r['clauses']!=len(clauses): audit['problems'].append(f'clauses mismatch {key} {r["clauses"]} vs parsed {len(clauses)}')
    if decl!=len(clauses): audit['notes'][f'header clause count != parsed ({key})']+=1
    if r['bytes']!=size: audit['problems'].append(f'bytes mismatch {key}')
    maxvar=max((abs(l) for c in clauses for l in c),default=0)
    if maxvar>nv: audit['problems'].append(f'literal exceeds header vars {key}')
    # truth consistency
    t=truth.get(row['group']+'/'+row['name'])
    if not t or t['truth']!=r['truth']: audit['problems'].append(f'truth mismatch {key}')
audit['cnf_hash_dupes']=[v for v in hashes.values() if len(v)>1]
audit['instances_csv']=len(rows); audit['results']=len(res['results']); audit['raw_results']=len(raw['results'])
audit['excluded_rows']=len(list(csv.DictReader(open(os.path.join(ROOT,'excluded_large.csv')))))
# raw vs results detector fields
rawmap={(r['group'],r['name']):r for r in raw['results']}
for key,r in resmap.items():
    rr=rawmap.get(key)
    for d in ('mine','theirs'):
        for f in ('status','seconds','found','types','entries','clauses_used','clause_share','verified'):
            if rr[d].get(f)!=r[d].get(f): audit['problems'].append(f'raw/results mismatch {key} {d} {f}')

def mine_certs(data):
    if not data.get('found'): return []
    dcs=data.get('detected_components',[])
    # note: run_all only uses component certs if >1; check presence
    if len(dcs)>1: return [(dc.get('family'),dc.get('certificate')) for dc in dcs]
    return [(data.get('structure'),data.get('certificate'))]

for row in rows:
    key=(row['group'],row['name']); nv,clauses=cnfs[key]; r=resmap[key]
    clause_set={frozenset(c) for c in clauses}
    index={}
    varindex={}
    for i,c in enumerate(clauses):
        index.setdefault(frozenset(c),set()).add(i)
        varindex.setdefault(frozenset(abs(l) for l in c),[]).append(i)
    # MINE
    base=os.path.join(ROOT,'certs','mine',row['group']+'__'+row['name']+'.json')
    if r['mine']['status']=='ok':
        if not os.path.exists(base): audit['problems'].append(f'missing mine cert file {key}')
        else:
            data=json.load(open(base)); certs=mine_certs(data)
            if bool(certs)!=r['mine']['found']: audit['problems'].append(f'mine found mismatch certfile {key}')
            used=set()
            for fam,cert in certs:
                if cert is None: audit['problems'].append(f'mine cert missing {key} {fam}'); continue
                t=cert.get('type'); audit['mine_cert_checks'][f'type:{t}']+=1
                if t=='parity':
                    eqs=[]
                    for eq in cert['equations']:
                        vs=eq['variables']; rhs=eq['rhs']; eqs.append((vs,rhs)); used|=set(eq['clauses'])
                        # each listed clause must be over exactly vs and forbid a wrong-parity assignment
                        for ci in eq['clauses']:
                            c=clauses[ci]
                            if {abs(l) for l in c}!=set(vs) or len(c)!=len(vs):
                                audit['problems'].append(f'mine parity clause vars mismatch {key} clause {ci}')
                            forbidden=sum(1 for l in c if l<0)%2  # assignment falsifying clause: x=1 iff lit negative; parity of ones
                            if forbidden==rhs%2:
                                audit['problems'].append(f'mine parity clause does not forbid wrong parity {key} clause {ci} rhs {rhs} forb {forbidden}')
                        # completeness: all 2^(k-1) wrong-parity clauses listed?
                        if len(eq['clauses'])!=2**(len(vs)-1):
                            audit['notes'][f'mine parity equation clause count != 2^(k-1) {key}']+=1
                    if not gf2_inconsistent(eqs): audit['problems'].append(f'mine parity system CONSISTENT {key}')
                    else: audit['mine_cert_checks']['parity_inconsistent']+=1
                elif t=='counting':
                    lower=cert['lower_clauses']; groups=cert['upper_groups']
                    used|=set(lower)
                    # binary conflicts inside each upper group
                    need=set()
                    for g in groups:
                        L=g['literals']
                        for a,b in itertools.combinations(L,2): need.add(frozenset((-a,-b)))
                    missing=[x for x in need if x not in clause_set]
                    if missing: audit['problems'].append(f'mine counting missing {len(missing)} conflict clauses {key}')
                    for i,c in enumerate(clauses):
                        if len(c)==2 and frozenset(c) in need: used.add(i)
                    # soundness check: each lower clause literals lie in distinct upper groups (or ungrouped=own),
                    # and lower_total > upper_total with weights as claimed
                    lit2g={}
                    for gi,g in enumerate(groups):
                        for l in g['literals']:
                            if l in lit2g: audit['notes'][f'mine counting literal in multiple groups {key}']+=1
                            lit2g[l]=gi
                    for ci in lower:
                        gs=[lit2g.get(l) for l in clauses[ci]]
                        if any(g is None for g in gs): audit['notes'][f'mine counting lower literal ungrouped {key}']+=1
                        if len(set(gs))!=len(gs): audit['notes'][f'mine counting lower clause repeats group {key}']+=1
                    if not (cert.get('lower_total',0)>cert.get('upper_total',0)):
                        audit['problems'].append(f'mine counting totals not contradictory {key}')
                    else: audit['mine_cert_checks']['counting_contradictory']+=1
                    # literal occurrence balance: count lower-clause appearances per group vs weight
                    occ=collections.Counter()
                    for ci in lower:
                        for l in clauses[ci]:
                            if l in lit2g: occ[lit2g[l]]+=1
                    audit['mine_cert_checks'][f"counting_group_occ_pattern:{sorted(set(occ.values()))}"]+=1
                else:
                    audit['notes'][f'mine unknown cert type {t} {key}']+=1
            if certs:
                if len(used)!=r['mine'].get('clauses_used'): audit['share_mismatches'].append(f"mine {key} used {len(used)} vs {r['mine'].get('clauses_used')}")
    # THEIRS
    base=os.path.join(ROOT,'certs','theirs',row['group']+'__'+row['name']+'.json')
    if r['theirs']['status']=='ok':
        if not os.path.exists(base): audit['problems'].append(f'missing theirs cert file {key}')
        else:
            data=json.load(open(base)); structs=data.get('structures',[])
            if bool(structs)!=r['theirs']['found']: audit['problems'].append(f'theirs found mismatch certfile {key}')
            used=set(); entries=0
            for s in structs:
                entries+=len(s['entries']); audit['theirs_cert_checks'][f"type:{s['type']}"]+=1
                if s['type']=='pigeonhole':
                    rowsets=[e['atoms'] for e in s['entries'] if e['kind']=='row']
                    holes=[e['atoms'] for e in s['entries'] if e['kind']=='hole']
                    for atoms in rowsets:
                        if frozenset(atoms) not in clause_set: audit['problems'].append(f'theirs row not a clause {key}')
                        used|=index.get(frozenset(atoms),set())
                    for atoms in holes:
                        for a,b in itertools.combinations(atoms,2):
                            if frozenset((-a,-b)) not in clause_set: audit['problems'].append(f'theirs hole missing conflict {key} {a} {b}')
                            used|=index.get(frozenset((-a,-b)),set())
                    # incidence: each row meets each hole exactly once? rows = holes+1?
                    audit['theirs_cert_checks'][f"php_rows_minus_holes:{len(rowsets)-len(holes)}"]+=1
                    bad=0
                    for atoms in rowsets:
                        for hole in holes:
                            if len(set(atoms)&set(hole))!=1: bad+=1
                    if bad: audit['notes'][f'theirs php row/hole incidence !=1 in {bad} pairs {key}']+=1
                    else: audit['theirs_cert_checks']['php_incidence_exact']+=1
                elif s['type']=='tseitin':
                    eqs=[]
                    for e in s['entries']:
                        vs=e['vars']; fp=e['forbidden_parity']
                        # clauses over exactly vs forbidding parity fp must all be present
                        present=[]
                        for i in varindex.get(frozenset(vs),[]):
                            c=clauses[i]
                            if len(c)==len(vs) and sum(1 for l in c if l<0)%2==fp:
                                present.append(i); used.add(i)
                        if len(present)!=2**(len(vs)-1):
                            audit['problems'].append(f'theirs tseitin vertex incomplete {key} vars {vs} present {len(present)} expect {2**(len(vs)-1)}')
                        eqs.append((vs,fp^1))
                    if not gf2_inconsistent(eqs): audit['problems'].append(f'theirs tseitin system CONSISTENT {key}')
                    else: audit['theirs_cert_checks']['tseitin_inconsistent']+=1
                else:
                    audit['notes'][f"theirs other type {s['type']} {key}"]+=1
            if structs:
                if len(used)!=r['theirs'].get('clauses_used'): audit['share_mismatches'].append(f"theirs {key} used {len(used)} vs {r['theirs'].get('clauses_used')}")
                if entries!=r['theirs'].get('entries'): audit['entries_mismatches'].append(f"theirs {key} entries {entries} vs {r['theirs'].get('entries')}")
    else:
        audit['notes'][f"theirs status {r['theirs']['status']} {key}"]+=1

audit['notes']=dict(audit['notes']); audit['mine_cert_checks']=dict(audit['mine_cert_checks']); audit['theirs_cert_checks']=dict(audit['theirs_cert_checks'])
json.dump(audit,open(OUT,'w'),indent=1)
print(json.dumps({k:(len(v) if isinstance(v,list) else v) for k,v in audit.items()},indent=1)[:4000])
print('PROBLEMS sample',audit['problems'][:20])
print('SHARE mismatches',audit['share_mismatches'][:20])
print('ENTRIES mismatches',audit['entries_mismatches'][:20])
