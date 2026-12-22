#!/usr/bin/env python3
"""Verifica conciliación #241/#249 y las ocho decisiones E1, sin red."""
import csv,io,json,re,subprocess,copy
from collections import Counter
from pathlib import Path
OUT=Path(__file__).resolve().parent; ROOT=Path(__file__).resolve().parents[4]
MAIN='8143925a40c3157b96a46313f1eb6dd7de0d78a2'; P249='98d86b54fd9ea936cbdb37fbde5b14e67faad0df'
P='registro-investigacion/replicacion/fase-1-roles/'; BASE=P+'salientes-30i-20261221/'; P249DIR=P+'consolidado-cierre-e05-20261222/'
def blob(rev,path):return subprocess.check_output(['git','show',f'{rev}:{path}'],cwd=ROOT)
def readcsv(path):return list(csv.DictReader(open(path,encoding='utf-8-sig',newline='')))
def rows(data):return list(csv.DictReader(io.StringIO(data.decode('utf-8-sig'),newline='')))
def alias(x):return {'W2038429440':'SRC-0001','W7250647378':'SRC-0002','W3135634956':'SRC-0003'}.get(x,x)
def key(a,b):return alias(a)+'>'+alias(b)
def reconstruct_old():
 out=[]
 for r in rows(blob(MAIN,BASE+'referencias-dirigidas.csv')):out.append((r['origen_id'],r['destino_id']))
 for fn in ['adenda-12-pares-documentales.md','adenda-seis-origenes.md','adenda-dos-origenes-finales.md']:
  for line in blob(MAIN,BASE+fn).decode('utf-8').splitlines():
   m=re.match(r'^\|\s*`?(W\d+|SRC-\d+)`?\s*\|\s*`?(W\d+|SRC-\d+)`?\s*\|',line)
   if m:out.append((m.group(1),m.group(2)))
 return out

def validate(old, new, cross, formal, keep, historical, proposed, original):
 assert len(old)==38 and len({key(*x) for x in old})==38
 assert len(new)==58 and len({key(r['origin_id'],r['destination_id']) for r in new})==58
 overlap={key(*x) for x in old}&{key(r['origin_id'],r['destination_id']) for r in new}
 assert not overlap
 assert len({key(*x) for x in old}|{key(r['origin_id'],r['destination_id']) for r in new})==96
 assert len(formal)==8 and {r['decision'] for r in formal}=={'E1'} and {r['etapa'] for r in formal}=={'etapa 2'}
 assert len(keep)==11 and Counter(r['decision_propuesta'] for r in keep)==Counter({'P':7,'I_PROPUESTA_RETENIDA':4})
 oldrows=rows(original); prows=rows(proposed)
 assert len(oldrows)==318 and len(prows)==326
 assert proposed.startswith(original)
 assert sum(r['etapa2']=='I' for r in oldrows)==73==sum(r['etapa2']=='I' for r in prows)
 assert sum(r['etapa2']=='E1' for r in oldrows)==33 and sum(r['etapa2']=='E1' for r in prows)==41
 old_ids={r['id'] for r in oldrows}
 old_dois={r['id'].strip().lower().removeprefix('https://doi.org/').removeprefix('http://doi.org/') for r in oldrows if '/' in (r['id'] or '')}
 new_ids=[r['id_piloto'] for r in formal]
 assert len(set(new_ids))==8 and not old_ids&set(new_ids)
 assert not old_dois&{r['doi'].strip().lower().removeprefix('https://doi.org/').removeprefix('http://doi.org/') for r in formal}
 added=prows[318:]
 assert [r['id'] for r in added]==new_ids
 assert all(r['etapa1']=='P' and r['etapa2']=='E1' and not r['duplicado_de'] for r in added)
 assert all('cruce fuente no/no' in r['no_duplicado_piloto'] for r in formal)
 # Exact aliases only; never collapse by a title.
 assert len(cross)==58
 assert {(r['origen_id'],r['destino_id']) for r in cross}=={(r['origin_id'],r['destination_id']) for r in new}
 assert all(r['coincide_con_38_pr241']=='no' for r in cross)
 return {'pares_241':38,'pares_nuevos':58,'interseccion':0,'union':96,'formalizadas_E1':8,'retenidas_P':7,'retenidas_I_propuesta':4,'piloto':{'318_historicas_byte_iguales':True,'326_propuesto':True,'I':73,'E1_etapa2':41}}

def negatives(old,new,cross,formal,keep,historical,proposed,original):
 results=[]
 f=copy.deepcopy(formal);f[0]['id_piloto']='W0000000000'
 try:validate(old,new,cross,f,keep,historical,proposed,original)
 except AssertionError:results.append('sustitución de ID detectada')
 else:raise AssertionError('no detectó sustitución de ID E1')
 f=copy.deepcopy(formal);f.append(copy.deepcopy(f[0]))
 try:validate(old,new,cross,f,keep,historical,proposed,original)
 except AssertionError:results.append('duplicación E1 detectada')
 else:raise AssertionError('no detectó duplicación E1')
 e=copy.deepcopy(new);e.pop()
 try:validate(old,e,cross,formal,keep,historical,proposed,original)
 except AssertionError:results.append('omisión de par saliente detectada')
 else:raise AssertionError('no detectó omisión de par')
 e=copy.deepcopy(cross);e[0]['coincide_con_38_pr241']='sí'
 try:validate(old,new,e,formal,keep,historical,proposed,original)
 except AssertionError:results.append('solapamiento falso detectado')
 else:raise AssertionError('no detectó solapamiento falso')
 e=copy.deepcopy(new);e.append(copy.deepcopy(e[0]))
 try:validate(old,e,cross,formal,keep,historical,proposed,original)
 except AssertionError:results.append('arista duplicada detectada')
 else:raise AssertionError('no detectó duplicado')
 keep2=copy.deepcopy(keep);keep2[0]['decision_propuesta']='E1'
 try:validate(old,new,cross,formal,keep2,historical,proposed,original)
 except AssertionError:results.append('reclasificación indebida de P/I detectada')
 else:raise AssertionError('no detectó reclasificación')
 assert len(proposed[0:len(original)])==len(original)
 return results

def main():
 old=reconstruct_old(); oldcsv=readcsv(OUT/'aristas-38-pr241.csv')
 assert {(r['origen_id'],r['destino_id']) for r in oldcsv}==set(old)
 new=readcsv(OUT/'pares-salientes-unicos.csv');cross=readcsv(OUT/'cruce-58-vs-38-pr241.csv');formal=readcsv(OUT/'formalizacion-8-e1.csv');keep=readcsv(OUT/'retenciones-7p-4i.csv')
 historical=blob(MAIN,'registro-investigacion/piloto.csv'); proposed=(OUT/'piloto-propuesto-326.csv').read_bytes()
 source=blob(P249,P249DIR+'adjudicacion-19.csv');assert (OUT/'adjudicacion-19-fuente.csv').read_bytes()==source
 result=validate(old,new,cross,formal,keep,historical,proposed,historical)
 result['negativos']=negatives(old,new,cross,formal,keep,historical,proposed,historical)
 print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
