"""Delimitación offline de las W sin ejecutar. Se requiere el historial de #407."""
from pathlib import Path
import hashlib,subprocess,sys,csv,io,json,re,zipfile
D=Path(__file__).resolve().parent
A='a8f85f9adff04b87318273b4e5de240827a60533'
B='50102689219d01c02e29168be8fb0da87d2b7d28'
C='d57fe2e0e5b5430e83c5337542d9fe31787652ba'
F='registro-investigacion/replicacion/fase-1-roles/e05-metadatos-salientes-69-terminales-20261227/'
def sha(b):return hashlib.sha256(b).hexdigest()
def git(*args):
 return subprocess.check_output(['git','-C',sys.argv[1],*args])
def previo(f):
 return git('show',C+':'+F+f)
def csvprevio(f):return list(csv.DictReader(io.StringIO(previo(f).decode())))
def control():
 assert git('rev-parse','--is-shallow-repository').strip()==b'false'
 assert git('rev-parse',C+'^').decode().strip()==B
 assert git('rev-parse',B+':registro-investigacion/piloto.csv').decode().strip()=='91551534127f10ebd84d30ceae50099d67da73ae'
 assert git('rev-parse',B+':02-bibliografia/fuentes.csv').decode().strip()=='69edd94dc2f158dae885bb6c32cea162d924d03d'
 b=(D/'no-ejecutadas-71-95.txt').read_bytes()
 assert b==previo('no-ejecutadas-71-95.txt') and sha(b)=='74fc9d8b82757b4889c2baa0784b786dd3fe3f302f0e0d6f8a8033515b63a2fc'
 qs=b.decode().splitlines();q=set(qs)
 assert len(qs)==len(q)==2476
 assert len(q&set(['W50216991','W4381888725','W2108234081']))==0
 for f,n in [('reserva-70.txt',98),('no-devueltas-core.txt',36),('previos-censo-206.txt',206)]:
  other=set(previo(f).decode().splitlines());assert len(other)==n and not other&q
 prev={r['W'] for r in csvprevio('previos.csv')};assert len(prev)==22 and prev.isdisjoint(q)
 ts=list(map(json.loads,previo('recibos.jsonl').splitlines()));assert len(ts)==70
 consultadas=[k for t in ts for k in t['ids']]
 assert len(consultadas)==len(set(consultadas))==6983 and q.isdisjoint(consultadas)
 propias=[r['id'].split('/')[-1] for t in map(json.loads,previo('proyeccion.jsonl').splitlines()) for r in t['results']]
 assert len(propias)==6849 and q.isdisjoint(propias)
 r=csvprevio('cotejo.csv');assert [x['W'] for x in r if x['estado']=='NO_EJECUTADO']==qs
 plan=json.loads(previo('plan-9481.json'))
 lotes=[(l['lote'],[k for k in l['ids'] if k not in prev]) for l in plan['batches'] if 71<=l['lote']<=95]
 assert [i for i,_ in lotes]==list(range(71,96)) and sum([v for _,v in lotes],[])==qs
 assert all(1<=len(v)<=100 for _,v in lotes)
 assert {k:i for i,v in lotes for k in v}=={x['W']:int(x['lote']) for x in r if x['W'] in q}
 # Comprobar cambios sobre la exploración de #404, incluidas las dos adendas.
 permitidos={F+f for f in ['cola-salientes-destinos-9481.txt','cotejo.csv','hallazgos.csv','no-ejecutadas-71-95.txt','plan-9481.json']}
 hallados={};n=0
 def hits(data):return {x.decode().upper() for x in re.findall(rb'[wW][0-9]+',data)}&q
 for l in git('rev-list','--objects',C,'^'+A).decode().splitlines():
  h,_,path=l.partition(' ');tipo=git('cat-file','-t',h).strip()
  if tipo==b'tree':continue
  n+=1;raw=git('cat-file','-p',h);v=hits(raw)
  assert not hits(path.encode())
  if raw.startswith(b'PK') and zipfile.is_zipfile(io.BytesIO(raw)):
   with zipfile.ZipFile(io.BytesIO(raw)) as z:
    for f in z.namelist():v.update(hits(z.read(f)))
  if v:
   assert path in permitidos and v==q
   hallados[path]=h
 assert hallados.keys()==permitidos
 audit={'base':B,'historial_previo':A,'rama_documental':C,'objetos_delta_sin_arboles':n,'menciones_control':hallados,'nuevos_antecedentes':0,'lotes':[dict(lote=i,ids=v) for i,v in lotes]}
 return (json.dumps(audit,indent=2,sort_keys=True)+'\n').encode()
if __name__=='__main__':(D/'alcance.json').write_bytes(control())
