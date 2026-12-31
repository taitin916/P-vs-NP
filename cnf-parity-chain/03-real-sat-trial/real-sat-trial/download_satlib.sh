#!/bin/bash
# Download SATLIB benchmark archives (small public DIMACS sets).
cd "$(dirname "$0")"
mkdir -p downloads
B=https://www.cs.ubc.ca/~hoos/SATLIB/Benchmarks/SAT
for p in DIMACS/AIM/aim DIMACS/BF/bf DIMACS/DUBOIS/dubois DIMACS/II/inductive-inference DIMACS/JNH/jnh DIMACS/PARITY/parity DIMACS/PHOLE/pigeon-hole DIMACS/PRET/pret DIMACS/SSA/ssa PLANNING/BlocksWorld/blocksworld PLANNING/Logistics/logistics BMC/bmc GCP/flat30-60 GCP/flat50-115 GCP/flat100-239 RND3SAT/uf100-430 RND3SAT/uuf100-430 RND3SAT/uuf50-218 RND3SAT/uf50-218 AIS/ais QG/QG; do
  f="downloads/$(basename $p).tar.gz"
  curl -s -o "$f" "$B/$p.tar.gz"
  echo "$B/$p.tar.gz $(stat -c %s "$f")"
done
