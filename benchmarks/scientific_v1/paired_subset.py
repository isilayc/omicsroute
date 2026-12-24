#!/usr/bin/env python3
"""Deterministic uniform paired-end FASTQ subset; selection by pair index, not sequence."""
import argparse, gzip, hashlib, json, random, re, pathlib
from itertools import zip_longest
def op(path,mode):
 return gzip.open(path,mode,encoding="ascii") if str(path).endswith(".gz") else open(path,mode,encoding="ascii")
def records(f):
 while True:
  h=f.readline()
  if not h:return
  s=f.readline();p=f.readline();q=f.readline()
  if not (h.startswith('@') and p.startswith('+') and len(s.rstrip())==len(q.rstrip()) and s and q):raise ValueError("Invalid FASTQ record")
  yield h,s,p,q
def key(header):
 tok=header[1:].split()[0]
 return re.sub(r'/[12]$','',tok)
def pairs(a,b):
 with op(a,'rt') as f,op(b,'rt') as g:
  for i,(r,s) in enumerate(zip_longest(records(f),records(g))):
   if r is None or s is None or key(r[0])!=key(s[0]):raise ValueError(f"Unpaired records at {i+1}")
   yield i,r,s
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  while b:=f.read(1024*1024):h.update(b)
 return h.hexdigest()
p=argparse.ArgumentParser()
p.add_argument('r1');p.add_argument('r2')
p.add_argument('--pairs',type=int,required=True);p.add_argument('--seed',type=int,default=20261224);p.add_argument('--out',required=True)
a=p.parse_args()
if a.pairs<=0:p.error('--pairs must be positive')
n=sum(1 for _ in pairs(a.r1,a.r2))
target=min(a.pairs,n)
if target==0:raise ValueError("No pairs")
idx=set(random.Random(a.seed).sample(range(n),target)) if target<n else None
prefix=pathlib.Path(a.out);prefix.parent.mkdir(parents=True,exist_ok=True)
r1=pathlib.Path(str(prefix)+'_R1.fastq.gz');r2=pathlib.Path(str(prefix)+'_R2.fastq.gz')
count=0;indices_hash=hashlib.sha256()
with gzip.open(r1,'wt',encoding='ascii') as f,gzip.open(r2,'wt',encoding='ascii') as g:
 for i,r,s in pairs(a.r1,a.r2):
  if idx is None or i in idx:
   f.writelines(r);g.writelines(s);count+=1;indices_hash.update(f'{i}\n'.encode())
assert count==target
m={'method':'uniform random paired-read indices without replacement; output in source order','seed':a.seed,'total_pairs':n,'retained_pairs':count,'fraction':count/n,'validation_scope':'FULL_DATA' if count==n else 'SUBSET_SMOKE_TEST','input_sha256':[sha(a.r1),sha(a.r2)],'output_sha256':[sha(r1),sha(r2)],'zero_based_selected_indices_sha256':indices_hash.hexdigest()}
pathlib.Path(str(prefix)+'_manifest.json').write_text(json.dumps(m,indent=2)+'\n');print(json.dumps(m))
