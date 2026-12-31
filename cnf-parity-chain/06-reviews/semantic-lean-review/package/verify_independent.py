import json, pathlib, itertools, hashlib, copy
CHAIN=pathlib.Path(__file__).resolve().parents[3]
root=CHAIN
def parse_cnf(p):
    clauses=[]; cur=[]
    for line in pathlib.Path(p).read_text().splitlines():
        line=line.strip()
        if not line or line[0] in 'cp%': continue
        for t in line.split():
            v=int(t)
            if v==0: clauses.append(cur); cur=[]
            else: cur.append(v)
    return clauses
def check(clauses,cert):
    if cert.get("type")!="parity": return False,"type"
    rows=cert["rows"]; parity_sum=0; counts={}
    for ri,row in enumerate(rows):
        vars_=row["vars"]; par=row["parity"]; idx=row["clauses"]
        if len(set(vars_))!=len(vars_): return False,f"dup row{ri}"
        if par not in (0,1): return False,"parity"
        if any(i<0 or i>=len(clauses) for i in idx): return False,f"oob row{ri}"
        U=sorted(set(vars_) | {abs(l) for i in idx for l in clauses[i]})
        if len(U)>22: return False,f"K row{ri} {len(U)}"
        # exhaustive
        for bits in itertools.product([0,1],repeat=len(U)):
            a=dict(zip(U,bits))
            if all(any(a[abs(l)]==(1 if l>0 else 0) for l in clauses[i]) for i in idx):
                if sum(a[v] for v in vars_)%2 != par: return False,f"implication row{ri}"
        parity_sum ^= par
        for v in vars_: counts[v]=counts.get(v,0)+1
    if parity_sum!=1: return False,"parity sum"
    odd=[v for v,c in counts.items() if c%2]
    if odd: return False,f"odd vars {odd[:5]}"
    return True,"ok"

# semantic generated pairs
gen=root/"05-semantic-detector/semantic-detector/generated_cnfs"; certs=root/"05-semantic-detector/semantic-detector/certificates"
pairs=[]; results=[]
for cnf in sorted(gen.glob("*.cnf")):
    if cnf.stem.endswith("_sat"): continue
    cert=certs/(cnf.stem+".cert.json")
    if cert.exists(): pairs.append((cnf,cert))
print("semantic generated pairs",len(pairs))
ok=0
for cnf,certp in pairs:
    cert=json.loads(certp.read_text()); clauses=parse_cnf(cnf)
    good,why=check(clauses,cert); ok+=good
    if not good: print("FAIL",cnf.name,why)
    # negatives: flip, drop row
    for name,mut in [("flip",lambda c:(c["rows"][0].__setitem__("parity",1-c["rows"][0]["parity"]))),
                     ("droprow",lambda c:c["rows"].pop())]:
        c2=copy.deepcopy(cert); mut(c2); g,w=check(clauses,c2)
        results.append((cnf.name,name,g))
print("independent PASS",ok,"/",len(pairs))
print("negatives wrongly accepted",sum(1 for _,_,g in results if g),"/",len(results))
# SAT twins: apply cert to sat cnf if exists -> must reject (or implication fails)
sat_rej=sat_tot=0
for cnf,certp in pairs:
    sat=gen/(cnf.stem+"_sat.cnf")
    if sat.exists():
        sat_tot+=1; g,w=check(parse_cnf(sat),json.loads(certp.read_text())); sat_rej+= (not g)
print("SAT twin rejected",sat_rej,"/",sat_tot)
# lean artifacts with cnf
ta=root/"04-lean-parity-verifier/lean-parity-verifier/test_artifacts"; lok=ltot=0
for cnf in sorted(ta.glob("*.cnf")):
    certp=ta/(cnf.stem+".cert.json")
    if certp.exists() and not cnf.stem.startswith("neg") and "sat" not in cnf.stem and cnf.stem!="exceed_k":
        ltot+=1; g,w=check(parse_cnf(cnf),json.loads(certp.read_text())); lok+=g
        print(" lean-artifact",cnf.name,g,w)
print("lean artifacts PASS",lok,"/",ltot)
# results.json consistency
for p in [root/"05-semantic-detector/semantic-detector/results.json", root/"04-lean-parity-verifier/lean-parity-verifier/results.json"]:
    d=json.loads(p.read_text()); print(p.name, type(d), list(d)[:10] if isinstance(d,dict) else len(d))
    print(str(d)[:600])
# cert overlap hashes
def hashes(d):
    return {hashlib.sha256(p.read_bytes()).hexdigest():p.name for p in pathlib.Path(d).glob("*.json")}
a=hashes(certs); b=hashes(ta)
print("cert hash overlap semantic vs lean artifacts",len(set(a)&set(b)), [a[h] for h in set(a)&set(b)][:20])
print("semantic cert count",len(list(certs.glob('*.json'))),"lean cert count",len(list(ta.glob('*.json'))))
