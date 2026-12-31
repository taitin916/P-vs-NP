import zipfile, pathlib, json, itertools, copy, subprocess, hashlib, time
CHAIN=pathlib.Path(__file__).resolve().parents[3]
root=CHAIN
certdir=root/"05-semantic-detector/semantic-detector/certificates"
gen={p.stem for p in (root/"05-semantic-detector/semantic-detector/generated_cnfs").glob("*.cnf")}
real=[]
for c in sorted(certdir.glob("*.cert.json")):
    base=c.name[:-len(".cert.json")]; stem=base[:-4] if base.endswith(".cnf") else base
    if stem not in gen: real.append((base,c))
inst=root/"03-real-sat-trial/real-sat-trial/instances"
byname={p.name:str(p.relative_to(root)) for p in inst.rglob("*.cnf")}
out=pathlib.Path(__file__).resolve().parent/"real43-cnfs"; out.mkdir(exist_ok=True)
def parse_cnf_bytes(data):
    clauses=[]; cur=[]
    for line in data.decode(errors="replace").splitlines():
        line=line.strip()
        if not line or line[0] in 'cp%': continue
        for t in line.split():
            v=int(t)
            if v==0: clauses.append(cur); cur=[]
            else: cur.append(v)
    if cur: clauses.append(cur)
    return clauses
def check(clauses,cert):
    rows=cert["rows"]; ps=0; counts={}
    for ri,row in enumerate(rows):
        vars_=row["vars"]; par=row["parity"]; idx=row["clauses"]
        if len(set(vars_))!=len(vars_): return False,f"dup{ri}"
        if any(i<0 or i>=len(clauses) for i in idx): return False,f"oob{ri}"
        U=sorted(set(vars_)|{abs(l) for i in idx for l in clauses[i]})
        if len(U)>22: return False,f"K{ri}:{len(U)}"
        for bits in itertools.product([0,1],repeat=len(U)):
            a=dict(zip(U,bits))
            if all(any(a[abs(l)]==(l>0) for l in clauses[i]) for i in idx):
                if sum(a[v] for v in vars_)%2!=par: return False,f"impl{ri}"
        ps^=par
        for v in vars_: counts[v]=counts.get(v,0)+1
    if ps!=1: return False,"paritysum"
    if any(c%2 for c in counts.values()): return False,"oddvars"
    return True,"ok"
binp=str(root/"04-lean-parity-verifier/lean-parity-verifier/.lake/build/bin/paritycheck")
rows=[]; t0=time.time()
for base,certp in real:
    data=(root/byname[base]).read_bytes(); cnfpath=out/base; cnfpath.write_bytes(data)
    clauses=parse_cnf_bytes(data); cert=json.loads(certp.read_text())
    good,why=check(clauses,cert)
    r=subprocess.run([binp,str(cnfpath),str(certp)],capture_output=True,text=True,timeout=120)
    lean="ACCEPT" in r.stdout
    # negatives independent: flip, drop row, drop clause from row0
    neg_ok=0; neg_tot=0
    muts=[]
    c=copy.deepcopy(cert); c["rows"][0]["parity"]=1-c["rows"][0]["parity"]; muts.append(c)
    c=copy.deepcopy(cert); c["rows"].pop(); muts.append(c)
    c=copy.deepcopy(cert)
    if c["rows"][0]["clauses"]: c["rows"][0]["clauses"]=c["rows"][0]["clauses"][:-1]; muts.append(c)
    for m in muts:
        neg_tot+=1; g,w=check(clauses,m); neg_ok+= (not g)
    rows.append(dict(cnf=base,path_in_zip=byname[base],cnf_sha256=hashlib.sha256(data).hexdigest(),
        nclauses=len(clauses),rows=len(cert["rows"]),independent=good,why=why,lean=lean,
        lean_out=r.stdout.strip(),neg_rejected=f"{neg_ok}/{neg_tot}"))
    print(base, len(clauses), len(cert["rows"]), good, lean, f"neg{neg_ok}/{neg_tot}")
print("TOTAL",len(rows),"independent",sum(r['independent'] for r in rows),"lean",sum(r['lean'] for r in rows),
      "neg",sum(int(r['neg_rejected'].split('/')[0]) for r in rows),"/",sum(int(r['neg_rejected'].split('/')[1]) for r in rows),
      "sec",round(time.time()-t0,2))
(pathlib.Path(__file__).resolve().parent/"real43-results-rerun.json").write_text(json.dumps(rows,indent=1))
