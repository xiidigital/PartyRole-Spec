from pathlib import Path
import csv,json,collections,hashlib,argparse
from motivos import CODES,code,reason_sha
D=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--privado',required=True,type=Path);p.add_argument('--previo',required=True,type=Path);a=p.parse_args()
def rows(p):return list(csv.DictReader(p.open()))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
m=json.loads((a.previo/'resumen.json').read_text())
q=rows(a.previo/'criba-consolidada.csv')
base=rows(a.privado/'filtro-base-minimo.csv');assert len(base)==len(q)
base_by={x['W']:x for x in base}
paths=['primer-bloque-armonizado.csv','1001-2000/ledger-1000.csv','2001-3000/ledger.csv','3001-4000/ledger-1000.csv','4001-5000/ledger.csv','5001-5548/ledger-548.csv']
result=[]
for path,b in zip(paths,m['bloques']):
 origin=a.privado/path;assert sha(origin)==b['sha_insumo'];n1,n2=map(int,b['bloque'].split('-'))
 rr=rows(origin);assert len(rr)==n2-n1+1
 for x,r in zip(rr,q[n1-1:n2]):
  assert x['W']==r['W'] and x['categoria']==r['categoria_logistica']
  c=code(x,r);assert CODES[c][0]==r['categoria_logistica']
  j=base_by[r['W']];assert j['ordinal']==r['ordinal']
  alerta_vacia=int(not j['alertas']);assert not (alerta_vacia and r['alerta_corte']=='1')
  elig=int(r['categoria_logistica']=='DIRECTA' and alerta_vacia)
  result.append(dict(**r,motivo_categoria=c,sha_motivo_origen=reason_sha(x),alerta_vacia=alerta_vacia,cola_logistica='PRIMER_25' if elig and int(r['ordinal'])<=1000 else 'PREVIA_63' if elig else 'NO'))
assert len(result)==len(q)==5548
assert sum(x['cola_logistica']=='PRIMER_25' for x in result)==25 and sum(x['cola_logistica']=='PREVIA_63' for x in result)==63
with (D/'criba-consolidada.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(result[0]),lineterminator='\n');w.writeheader();w.writerows(result)
with (D/'codigos-motivo.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=['codigo','categoria','definicion'],lineterminator='\n');w.writeheader();w.writerows({'codigo':k,'categoria':v[0],'definicion':v[1]} for k,v in CODES.items())
m['motivos_categoria']=dict(collections.Counter(x['motivo_categoria'] for x in result))
m['ledger_previo_sha256']=sha(a.previo/'criba-consolidada.csv')
m['motivos_origen_sha256']='SHA-256 de JSON canónico de campos de razón de ledger original, orden de claves y UTF-8; se coteja contra respaldo privado sin publicar razón.'
(D/'resumen.json').write_text(json.dumps(m,indent=2,ensure_ascii=False)+'\n')
print(m['motivos_categoria'])
