#!/usr/bin/env python3
"""Cotejo documental por llave, versión y exactitud de adendas, sin red."""
import argparse,csv,hashlib,io,json,re,subprocess
from collections import Counter
from pathlib import Path
H=Path(__file__).resolve().parent
m=json.loads((H/'manifest.json').read_text())
ap=argparse.ArgumentParser();ap.add_argument('--materialized',type=Path,help='árbol con subcarpetas por commit y rutas exactas');ap.add_argument('--generate',action='store_true');a=ap.parse_args()
sha=lambda b:hashlib.sha256(b).hexdigest()
def table(b):return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig'),newline='')))
files={}
for i in m['insumos']:
 ref,p=i['ref'],i['path']
 b=(a.materialized/ref/p).read_bytes() if a.materialized else subprocess.check_output(['git','show',ref+':'+p])
 assert len(b)==i['bytes'] and sha(b)==i['sha256'] and hashlib.sha1(('blob %d\0'%len(b)).encode()+b).hexdigest()==i['git_blob'],p
 files[ref,p]=b
base,curr=m['base400'],m['corte422']
oldp,newp=[table(files[ref,'registro-investigacion/piloto.csv']) for ref in (base,curr)]
oldc,newc=[table(files[ref,'02-bibliografia/fuentes.csv']) for ref in (base,curr)]
assert newp[:len(oldp)]==oldp and newc[:len(oldc)]==oldc
assert len(newp)==875 and len(newc)==398
oldI={r['id'] for r in oldp if r['etapa2']=='I'}
newI={r['id'] for r in newp if r['etapa2']=='I'}
path='registro-investigacion/replicacion/fase-1-roles/e05-indice-rq-adenda60-20261226/'
historic=json.loads(files[base,path+'conjuntos218.json'])
h=[x for group in historic.values() for x in group]
prior60=table(files[base,path+'indice-rq-adenda60.csv'])
assert len(h)==len(set(h))==218 and len(prior60)==60
prior=[r['identidad'] for r in prior60]
assert len(set(h+prior))==278 and set(h+prior)==oldI
assert len(newI)==292 and oldI<=newI and len(newI-oldI)==14
assert json.loads(files[base,path+'resultado.json'])['I_globales_piloto']==278
pc={r['id']:(i+2,r) for i,r in enumerate(newp)};cc={r['id']:(i+2,r) for i,r in enumerate(newc)}
assert len(pc)==len(newp) and len(cc)==len(newc)
# Estas notas breves son límites de lectura, no dictámenes ni citas del original.
limits={
'W3135312249':('§3 PDF7–9 tablas5–7; tabla10 PDF14','Mismo mecanismo Tantra que SRC-0385/W3096623759; obra distinta, no independencia; no identidad universal/mandato/acto.'),
'W2972375652':(None,'Comparador contextual de caso, actividad y participante; no consejo clínico, autoridad, mandato ni ejercicio acreditado.'),
'W4320492242':(None,'Roles funcionales y pertenencia contextual; no extrapolar a identidad jurídica, autoridad, operación o ejercicio.'),
'W7239510002':(None,'Relación reificada y contexto frente a cadena; no criterio general Parte–Rol, asignación ni mandato.'),
'W4386508424':(None,'Comparador de posiciones y relaciones jurídicas; no independencia de UFO, validez jurídica nacional ni acto probado.'),
'W2171156193':(None,'Ocupación frente a activación/suspensión; no identidad persistente ni independencia del linaje de roles.'),
'W2106390965':(None,'Permiso bilateral, obligación y conducta diferenciados; no rol asignado, mandato ni ejercicio real.'),
'W2032470582':(None,'Afiliación temporal y representación incompleta; linaje DOLCE no independiente, sin autoridad jurídica.'),
'W2148223342':(None,'Actor/foro, rendición de cuentas; foro no necesariamente principal; no mandato ni acto real.'),
'W3040098638':(None,'Rol contractual frente a parte asignada y modalidades; no independencia de marco ontológico, mandato o ejecución.'),
'W326827024':(None,'Compromiso social distinto de meta individual; no facultad institucional, identidad de rol ni ejecución.'),
'W2042468128':(None,'Instancia contextual y condiciones de adopción; FAML/Odell, no independencia; resumen índice no equivalente al PDF. RQ01 es mapeo, no identidad.'),
'W2128189640':(None,'Posición por capacidades y variable de rol elegible; antecedente propio SMC07 no recuperado, no transferencia ni independencia.'),
'W3006834538':('§4.2.1.1 pp57–59/PDF67–69 fig4.1; §4.2.1.2 pp60–61/PDF70–71; §4.2.2.1 pp62–63/PDF72–73; §4.2.2.2 pp64–65/PDF74–75 fig4.4/tabla4.1','OREA extiende AGR; W1666452064 capítulo relacionado sigue P; sin transferencia, identidad universal, mandato o acto.')}
out=[]
allrq=[f'RQ-{i:02d}' for i in range(1,10)]
for g in m['grupos']:
 path=g['path'];E=path+'/'+g['evidencia'];raw=files[curr,E]
 evid=json.loads(raw)['originales'] if E.endswith('.json') else table(raw)
 P=path+'/pilot-addendum.csv';C=path+'/catalog-addendum.csv'
 p,c=table(files[curr,P]),table(files[curr,C])
 assert len(evid)==len(p)==len(c)==g['filas']
 for j,(e,x,y) in enumerate(zip(evid,p,c)):
  W=x['id'];SRC=y['id'];assert x==pc[W][1] and y==cc[SRC][1]
  assert W in newI-oldI and x['etapa1']=='P' and x['etapa2']=='I'
  assert y['status']=='I parcial etapa 2'
  w=e.get('W') or e.get('w') or e.get('identidad') or e.get('id')
  sr=e.get('SRC_propuesto') or e.get('SRC_condicional') or e.get('src')
  assert w==W and sr==SRC
  rq=e.get('rq') or ';'.join(re.findall(r'RQ-\d\d',e['aporte']))
  assert rq==y['related_rq'] and set(rq.split(';'))<=set(allrq)
  anchor=f'$.originales[{j}]' if E.endswith('.json') else f'registro {j+2}'
  local=limits[W][0] or e['localizador']
  orig=e.get('sha256') or e.get('sha')
  assert re.fullmatch('[0-9a-f]{64}',orig),W
  if 'delta_fijo' in e:assert int(e['delta_fijo'])==(g['capa']=='FIJA')
  out.append(dict(W=W,SRC=SRC,PR_origen=g['PR'],merge_origen=g['merge'],capa=g['capa'],registro_piloto422=pc[W][0],registro_catalogo422=cc[SRC][0],etapa1=x['etapa1'],etapa2=x['etapa2'],DOI=y['doi'],RQ_explicita=rq,RQ_no_imputada=';'.join(q for q in allrq if q not in rq.split(';')),fuente_RQ='LEDGER_O_EVIDENCIAS_EXPLICITO_Y_CATALOGO_EXACTO',ancla_evidencia=E+' · '+anchor,ancla_piloto=P+f' · registro {j+2}',ancla_catalogo=C+f' · registro {j+2}',localizador=local,sha256_original_declarada=orig,limite_linaje=limits[W][1],delta_fijo_previamente_integrado=int(g['capa']=='FIJA')))
assert len(out)==len({r['W'] for r in out})==14 and {r['W'] for r in out}==newI-oldI
assert sum(r['delta_fijo_previamente_integrado'] for r in out)==5
comp={r['id'] for r in newc if r['id'] not in {x['id'] for x in oldc} and r['status'].startswith('Documental complementaria')}
assert comp==set(m['actual']['fuentes_complementarias_nuevas_fuera_E05'])
assert not comp&{r['SRC'] for r in out}
counts=Counter(q for r in out for q in r['RQ_explicita'].split(';'))
assert all(counts[q]==m['delta'][q] for q in allrq)
assert Counter(r['capa'] for r in out)=={'FIJA':5,'EXTERNA':9}
buf=io.StringIO(newline='');w=csv.DictWriter(buf,fieldnames=list(out[0]),lineterminator='\n');w.writeheader();w.writerows(out);b=buf.getvalue().encode()
if a.generate:(H/'delta-14.csv').write_bytes(b)
else:assert (H/'delta-14.csv').read_bytes()==b
print(json.dumps({'previo':278,'actual':292,'delta':14,'por_capa':dict(Counter(r['capa'] for r in out)),'RQ_delta':{q:counts[q] for q in allrq},'fuentes_complementarias_no_imputadas':sorted(comp),'verificacion':'OK','delta_esta_adenda':0},ensure_ascii=False,indent=2))
