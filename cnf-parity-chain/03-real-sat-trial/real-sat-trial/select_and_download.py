#!/usr/bin/env python3
"""Select and download the benchmark set: SATLIB families + Global Benchmark Database
(SAT Competition main tracks 2022-2025 and the fpga-routing family).

Writes instances/<group>/<name>.cnf and instances.csv (name, group, family, source, url, gbd_result).
Only the selected files are kept; archives are deleted afterwards.
"""
import csv, glob, html, lzma, os, random, re, shutil, subprocess, tarfile, urllib.request, urllib.parse

ROOT = os.path.dirname(os.path.abspath(__file__))
INST = os.path.join(ROOT, "instances")
DL = os.path.join(ROOT, "downloads")
SATLIB = "https://www.cs.ubc.ca/~hoos/SATLIB/Benchmarks/SAT/"
GBD = "https://benchmark-database.de"
rng = random.Random(20261231)

def fetch(url, path):
    if os.path.exists(path) and os.path.getsize(path) > 0:
        return
    subprocess.run(["curl", "-sL", "-m", "300", "-o", path, url], check=True)

def satlib_files(archive):
    d = os.path.join(DL, "x_" + archive)
    if not os.path.isdir(d):
        os.makedirs(d, exist_ok=True)
        with tarfile.open(os.path.join(DL, archive + ".tar.gz")) as t:
            t.extractall(d)
    return sorted(glob.glob(os.path.join(d, "**", "*.cnf"), recursive=True))

rows = []
def keep(src, group, family, name, source, url, gbd_result=""):
    outdir = os.path.join(INST, group)
    os.makedirs(outdir, exist_ok=True)
    dst = os.path.join(outdir, name)
    if isinstance(src, bytes):
        open(dst, "wb").write(src)
    else:
        shutil.copy(src, dst)
    rows.append(dict(name=name, group=group, family=family, source=source, url=url,
                     gbd_result=gbd_result, path=os.path.relpath(dst, ROOT)))

satlib_plan = [
    ("pigeon-hole", "satlib-hole", "pigeonhole (hole)", None),
    ("pret", "satlib-pret", "perturbed parity (pret)", None),
    ("dubois", "satlib-dubois", "dubois (Tseitin-like)", None),
    ("parity", "satlib-par", "parity learning (par)", None),
    ("aim", "satlib-aim", "AIM crafted", 8),
    ("bf", "satlib-bf", "circuit fault analysis (bf)", None),
    ("ssa", "satlib-ssa", "circuit fault analysis (ssa)", None),
    ("inductive-inference", "satlib-ii", "inductive inference (ii)", 6),
    ("jnh", "satlib-jnh", "random JNH", 6),
    ("blocksworld", "satlib-blocksworld", "planning blocks world", None),
    ("logistics", "satlib-logistics", "planning logistics", None),
    ("bmc", "satlib-bmc", "bounded model checking", 6),
    ("flat30-60", "satlib-flat", "graph colouring flat", 3),
    ("flat50-115", "satlib-flat", "graph colouring flat", 3),
    ("flat100-239", "satlib-flat", "graph colouring flat", 3),
    ("uf50-218", "satlib-random3sat", "random 3-SAT uf (sat)", 4),
    ("uf100-430", "satlib-random3sat", "random 3-SAT uf (sat)", 4),
    ("uuf50-218", "satlib-random3sat", "random 3-SAT uuf (unsat)", 4),
    ("uuf100-430", "satlib-random3sat", "random 3-SAT uuf (unsat)", 4),
    ("ais", "satlib-ais", "all-interval series", None),
    ("QG", "satlib-qg", "quasigroup", 6),
]
for archive, group, family, k in satlib_plan:
    files = satlib_files(archive)
    if k is not None and len(files) > k:
        if archive == "aim":
            yes = [f for f in files if "yes" in os.path.basename(f)]
            no = [f for f in files if "-no-" in os.path.basename(f)]
            files = rng.sample(yes, k // 2) + rng.sample(no, k // 2)
        elif archive == "QG":
            files = sorted(files, key=os.path.getsize)[:k]
        else:
            files = rng.sample(files, k)
    for f in sorted(files):
        keep(f, group, family, os.path.basename(f), "SATLIB", SATLIB + archive + ".tar.gz")

def gbd_table(query):
    url = GBD + "/?" + urllib.parse.urlencode({"query": query, "context": "cnf"})
    t = urllib.request.urlopen(url, timeout=120).read().decode()
    out = []
    for r in re.findall(r"<tr[^>]*>(.*?)</tr>", t, re.S)[1:]:
        c = [html.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<td[^>]*>(.*?)</td>", r, re.S)]
        out.append(dict(hash=c[0], family=c[2], author=c[3], result=c[4], filename=c[8], tracks=c[9]))
    return out

meta = {}
for q in ["track=main_2022", "track=main_2023", "track=main_2024", "track=main_2025", "family=fpga-routing"]:
    for m in gbd_table(q):
        meta.setdefault(m["hash"], m)

structured = {"pigeon-hole", "relativized-pigeon-hole", "binary-pigeon-hole", "tseitin-formulas",
              "ordering-principle-xor", "xor_op", "rooks", "mutilated-chessboard",
              "equivalence-chain-principle", "binary-tree-parity", "random-graph-xorsat", "or_randxor",
              "st-connectivity-principle", "clique-formulas"}
main_hashes = set()
for y in ["2022", "2023", "2024", "2025"]:
    for m in gbd_table("track=main_" + y):
        main_hashes.add(m["hash"])

selected = []
for h, m in meta.items():
    if m["family"] in structured and h in main_hashes:
        selected.append((h, "gbd-" + m["family"]))
fpga = [m for m in meta.values() if m["family"] == "fpga-routing"]
fpga_unsat = sorted([m for m in fpga if m["result"] == "unsat"], key=lambda m: m["filename"])
fpga_sat = sorted([m for m in fpga if m["result"] == "sat"], key=lambda m: m["filename"])
for m in fpga_unsat[:14] + rng.sample(fpga_sat, 4):
    selected.append((m["hash"], "gbd-fpga-routing"))

app_fams = {}
for h in sorted(main_hashes):
    m = meta[h]
    if m["family"] in structured or m["family"] == "fpga-routing":
        continue
    app_fams.setdefault(m["family"], []).append(h)
app_pick = [rng.choice(app_fams[f]) for f in sorted(app_fams)]
rng.shuffle(app_pick)
app_pick = app_pick[:45]

os.makedirs(os.path.join(DL, "gbd"), exist_ok=True)
def gbd_get(h):
    p = os.path.join(DL, "gbd", h + ".cnf.xz")
    fetch(GBD + "/file/" + h, p)
    return p

MAXAPP = 3_000_000
for h in app_pick:
    p = gbd_get(h)
    if os.path.getsize(p) > 1_500_000:
        continue
    data = lzma.open(p).read()
    if len(data) > MAXAPP:
        continue
    m = meta[h]
    name = m["filename"].split(",")[0].replace(".xz", "")
    keep(data, "gbd-main-sample", m["family"], name, "GBD SAT Competition main 2022-2025", GBD + "/file/" + h, m["result"])

for h, group in selected:
    p = gbd_get(h)
    data = lzma.open(p).read()
    m = meta[h]
    name = m["filename"].split(",")[0].replace(".xz", "")
    keep(data, group, m["family"], name, "GBD", GBD + "/file/" + h, m["result"])

with open(os.path.join(ROOT, "instances.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
print("instances:", len(rows))
from collections import Counter
print(Counter(r["group"] for r in rows))
