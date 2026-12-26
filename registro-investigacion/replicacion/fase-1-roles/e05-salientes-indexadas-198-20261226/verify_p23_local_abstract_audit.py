#!/usr/bin/env python3
"""Read-only checks for the 14 archived exact abstract records."""
import argparse,csv,pathlib,hashlib,tempfile,subprocess,sys
ROOT=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from p23_local_abstract_audit import PHRASES
EXPECTED=set('W1498444112 W2108234081 W2083177526 W4213418540 W4234309508 W7124158316 W118380698 W1491753525 W1758946657 W2116046643 W2799899844 W4213097648 W4292963424 W4392988614'.split())
def read(p):return list(csv.DictReader(open(p,encoding='utf8',newline='')))
def validate(rows):
 if len(rows)!=14 or {r['work_id'] for r in rows}!=EXPECTED: raise ValueError('14 ID coverage/uniqueness failed')
 if len({r['response_json_sha256'] for r in rows})<1:raise ValueError('missing response hashes')
 for r in rows:
  if not r['response_record_json_pointer'].endswith('.abstract_inverted_index'):raise ValueError('abstract field pointer missing')
  if not r['abstract_sha256'] or int(r['abstract_chars'])<100:raise ValueError('abstract/hash missing')
  if r['short_exact_abstract_phrase']!=PHRASES[r['work_id']]:raise ValueError('short phrase mismatch')
def main(snapshot):
 target=ROOT/'p23-local-abstract-audit.csv';rows=read(target);validate(rows)
 # Two deterministic regenerations in isolated output directories; source script writes at its own directory, so compare a copy.
 import shutil
 with tempfile.TemporaryDirectory() as td:
  t=pathlib.Path(td);shutil.copy2(ROOT/'p23_local_abstract_audit.py',t/'p23_local_abstract_audit.py')
  for i in (1,2):
   subprocess.run([sys.executable,str(t/'p23_local_abstract_audit.py'),'--snapshot-dir',str(pathlib.Path(snapshot).resolve())],check=True,capture_output=True,text=True)
   out=(t/'p23-local-abstract-audit.csv').read_bytes()
   if i==1:first=out
   elif out!=first:raise ValueError('two local reconstructions differ')
  if first!=target.read_bytes():raise ValueError('reconstruction differs from delivered matrix')
 # In-memory negatives: row omission, duplicate, and altered identity/field must fail.
 tests=0
 for mut in ('omit','duplicate','identity','field'):
  bad=[dict(r) for r in rows]
  if mut=='omit':bad.pop()
  elif mut=='duplicate':bad.append(dict(bad[0]))
  elif mut=='identity':bad[0]['work_id']='W0000000000'
  else:bad[0]['response_record_json_pointer']='$.title'
  try:validate(bad)
  except ValueError:tests+=1
 if tests!=4:raise ValueError('negative controls failed')
 print('PASS 14 unique exact abstract records; deterministic double regeneration; 4 negative controls; no full-text assertions')
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--snapshot-dir',required=True);main(ap.parse_args().snapshot_dir)
