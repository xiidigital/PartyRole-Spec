#!/usr/bin/env python3
import pathlib,csv,json,hashlib,collections,argparse,zipfile,io
H=pathlib.Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--source',type=pathlib.Path,help='archivo rutas-126.csv o ZIP exacto de auditoría');a=p.parse_args()
sha=lambda b:hashlib.sha256(b).hexdigest()
def rows(b):return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig'),newline='')))
m=json.loads((H/'manifest.json').read_text())
for line in (H/'SHA256SUMS').read_text().splitlines():
 h,n=line.split('  ',1);assert sha((H/n).read_bytes())==h,n
r=rows((H/'ledger-43.csv').read_bytes());q=rows((H/'cola-estricta.csv').read_bytes())
assert len(r)==m['n_rutas']==43 and len({x['clave'] for x in r})==m['identidades']==42 and len({x['ordinal'] for x in r})==43
assert not q and m['cola']==m['originales']==0 and all(x['estado']=='P' for x in r)
assert collections.Counter(x['disposicion'] for x in r)==m['cuentas']=={'P_INSUFICIENCIA_MECANISMO':8,'P_ANTECEDENTE_EDICION':1,'P_ANTECEDENTE_NO_REPETIR':4,'P_ORIGINAL_PREVIO':1,'P_RESERVA_ALCANCE':27,'P_RESERVA_PREVIA_ALCANCE':1,'P_SIN_NUEVA_RUTA':1}
assert [x['W'] for x in r if x['disposicion']=='P_SIN_NUEVA_RUTA']==['W7163008641']
assert collections.Counter(x['clave'] for x in r)['W2155481155']==2
if a.source:
 b=a.source.read_bytes()
 if a.source.suffix=='.zip':
  assert sha(b)==m['fuente_zip_sha256']
  with zipfile.ZipFile(io.BytesIO(b)) as z:b=z.read('rutas-126.csv')
 assert sha(b)==m['fuente_126_sha256']
 src=[x for x in rows(b) if x['estado_final_documental']=='RESERVA_LICENCIA']
 assert len(src)==43
 for x,y in zip(r,src):
  assert all(x[k]==y[k] for k in ['ordinal','clave','W','doi','raw','raw_sha','puntero','sha_url'])
  assert x['estado_previo']==y['estado_auditoria_previa'] and y['estado_cientifico_maestro']=='P_NO_MODIFICADA'
print('PASS 43 rutas/42 claves, 0 cola, 0 originales, todas P; revisión documental sin nueva adjudicación.')
