"""Censo de menciones W en objetos Git de #404. Uso sin red."""
from pathlib import Path
import re,csv,json,subprocess,sys,hashlib,io,zipfile,collections
D=Path(__file__).resolve().parent
A='a8f85f9adff04b87318273b4e5de240827a60533'
def git(*args,**kw):
 return subprocess.check_output(['git','-C',sys.argv[1],*args],**kw)
def sha(b):return hashlib.sha256(b).hexdigest()
def comprobar():
 assert git('rev-parse','--is-shallow-repository').strip()==b'false'
 txt=(D/'cola-salientes-destinos-9481.txt').read_bytes()
 assert sha(txt)=='82c32222bba70353fca4d8cfddd1468cf038819ec485fe1ebdafe415671333ed'
 plan=(D/'plan-9481.json').read_bytes()
 assert sha(plan)=='63c89edb72c617c006300b9feed61e6402d37b72ee70acdd27968adf9a8c69df'
 target=set(txt.decode().splitlines())
 assert len(target)==9481 and sum([b['ids'] for b in json.loads(plan)['batches']],[])==txt.decode().splitlines()
 data=git('show',A+':registro-investigacion/replicacion/fase-1-roles/e05-salientes-231w-20261227/destinos.csv')
 assert sha(data)=='7bedffc0142ee7ecd9514168412945b23cd9f9998444aef86c3d37c9a9b37568'
 rows={r['destino']:r for r in csv.DictReader(io.StringIO(data.decode())) if not r['cohorte'] and not r['piloto']}
 assert len(rows)==9687 and target<=rows.keys() and len(rows.keys()-target)==206
 assert not target.intersection(['W50216991','W4381888725','W2108234081'])
 return target,rows
def scan():
 target,rows=comprobar()
 objects=git('cat-file','--batch-check=%(objecttype) %(objectname) %(objectsize) %(rest)',input=git('rev-list','--objects',A)).decode().splitlines()
 p=subprocess.Popen(['git','-C',sys.argv[1],'cat-file','--batch'],stdin=-1,stdout=-1)
 rx=re.compile(rb'[wW][0-9]+')
 def hits(b):return {x.decode().upper() for x in rx.findall(b)}&target
 found={};counts=collections.Counter()
 for row in objects:
  typ,h,n,path=row.split(' ',3);counts[typ]+=1
  assert not hits(path.encode())
  if typ=='tree':continue
  p.stdin.write((h+'\n').encode());p.stdin.flush();assert p.stdout.readline().split()[1].decode()==typ
  raw=p.stdout.read(int(n));assert p.stdout.read(1)==b'\n'
  ids=hits(raw)
  if raw.startswith(b'PK') and zipfile.is_zipfile(io.BytesIO(raw)):
   with zipfile.ZipFile(io.BytesIO(raw)) as z:
    for f in z.infolist():ids.update(hits(z.read(f)))
  if ids:found[h]=[path,len(ids),'|'.join(sorted(ids))]
 p.stdin.close();assert p.wait()==0
 print(counts,len(found))
 return found
def report(out):
 w=csv.writer(out,lineterminator='\n');w.writerow(['blob','ruta','n','destinos'])
 for h,r in sorted(scan().items()):w.writerow([h,*r])
if __name__=='__main__':
 with open(D/'hallazgos.csv','w') as out:report(out)
