#!/usr/bin/env python3
import argparse,csv,hashlib,io,json,re,copy
from collections import Counter
from pathlib import Path
PREFIX=Path('registro-investigacion/replicacion/fase-1-roles');CAM=PREFIX/'campana-metadata-e05-pd-1969-local-20261223';DIR=PREFIX/'adenda-reasignacion-130-20261224';PP=Path('registro-investigacion/piloto.csv');SP=Path('02-bibliografia/fuentes.csv');IP=CAM/'inventario-pd-1969.csv';LP=CAM/'response-ledger.csv'; OLD={CAM/'prioridades-tecnicas-274-revision.csv':'a765c1ff3bfd21ed1b7d1798f6ee0fcf3153cb13',CAM/'revision-propuestas-e1-259.csv':'d58fbc1d23ce74804eac772400f0ce2ab9cb1005',CAM/'validacion-subconjunto-propuestas-e1.csv':'52f6f6d3cf318850cf2705a4161f428dabf6590a',CAM/'propuestas-e1-320-reconciliacion.csv':'84d74e191552216fe312ab66fac071df47496f62'}
E=set('W4254877073 W650713886 W7119381213 W7203961761 W7214333125 W7153120683 W7165378294 W7124162898 W7140118939 W7147241248'.split())
def req(x,s):
 if not x:raise AssertionError(s)
def blob(b):return hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
def rows(b):return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig'),newline='')))
def doi(s):return (s or '').casefold().removeprefix('https://doi.org/').removeprefix('http://doi.org/')
def wid(s):return (s or '').rsplit('/',1)[-1]
def verify(base,m):
 a=m['filas'];req(len(a)==len({x['id'] for x in a})==130 and [x['posicion'] for x in a]==list(range(1,131)),'130 únicas y orden')
 req(Counter(x['decision'] for x in a)=={'E1':10,'P':120} and {x['id'] for x in a if x['decision']=='E1'}==E,'10 E1/120 P')
 req(sum(x['examen_sustantivo'] for x in a)==122 and sum(x['estado']=='RESERVA_NO_EXAMEN_SUSTANTIVO_P' for x in a)==5 and sum(x['estado']=='RETIRADA_ANTERIOR_P' for x in a)==3,'niveles 122/5/3')
 lb=(base/LP).read_bytes();ib=(base/IP).read_bytes();req(blob(lb)=='6859246ecf8a50d64a3796aa9add5fcbe2d79b81' and blob(ib)=='f281d75879a8c94e7334468c3f952f7e4f6a0953','ledger inventario')
 ledger={x['identidad']:x for x in rows(lb) if x['identidad'] in {y['id'] for y in a}};inv={x['identidad'] for x in rows(ib)};req(len(ledger)==130 and {x['id'] for x in a}<=inv,'universo y ledger')
 prev={}
 for p,h in OLD.items():
  b=(base/p).read_bytes();req(blob(b)==h,'ancla previa');prev[p]=b.decode()
 # No nueva E1 contra una revisión previa específica que contenga esa clave.
 for k in E:
  req(not any(re.search(r'(?<![A-Za-z0-9])'+re.escape(k)+r'(?![A-Za-z0-9])',s) for s in prev.values()),'no revertir P previa')
 cache={};n=0
 for x in a:
  l=ledger[x['id']];req(l['estado']=='MATCHED' and l['resumen_asignable_a_edicion']=='si' and l['id_openalex_respuesta']==x['w'] and doi(l['doi_respuesta'])==doi(x.get('doi')),'ledger exacto')
  if x['estado']=='RETIRADA_ANTERIOR_P':req(x['decision']=='P' and not x['examen_sustantivo'],'retirada preservada');continue
  f=CAM/x['raw'];h=x['blob'];key=(f,h)
  if key not in cache:
   b=(base/f).read_bytes();req(blob(b)==h,'blob raw');cache[key]=json.loads(b)['results']
  rr=cache[key][x['ordinal0']];req(wid(rr['id'])==x['w'] and doi(rr.get('doi'))==doi(x.get('doi')),'W DOI ordinal raw');n+=1
  if x['decision']=='E1':req(x['examen_sustantivo'] and bool(rr.get('abstract_inverted_index')),'E1 con evidencia exacta')
 req(n==127 and len(cache)==10,'127 anclas raw/10 archivos')
 v=m['balance'];req(v['historicas_antes']==564 and v['historicas_despues']==574 and v['pendientes_antes']==1782 and v['pendientes_despues']==1772,'delta histórico')
 return a

def main(base,c):
 p0=(base/PP).read_bytes();p1=(c/PP).read_bytes();s0=(base/SP).read_bytes();s1=(c/SP).read_bytes();req(blob(p0)=='1cd2edb3651b25716472a8c68aed89e97d9da156' and blob(s0)=='e4db8b86d41960ee8110134b3fd77bdd4e07a79e' and p1.startswith(p0) and s1.startswith(s0),'prefijos exactos')
 m=json.loads((c/DIR/'matriz-130.json').read_text());verify(base,m);p=rows(p1);f=rows(s1);req(len(p)==607 and len(f)==222 and len({x['id'] for x in p})==607,'filas')
 req(Counter(x['etapa2'] or x['etapa1'] for x in p)=={'I':127,'E1':451,'E2':13,'D':3,'A':13},'globales')
 req({x['id'] for x in p[-10:]}==E and all(x['etapa1']=='E1' and x['etapa2']=='' for x in p[-10:]),'diez E1 históricas')
 req(not E.intersection({x['id'] for x in rows(p0)}),'sin solape piloto base')
 tests=[]
 for field,value in [('ordinal0',999),('decision','E1'),('blob','0'*40)]:
  n=copy.deepcopy(m);n['filas'][0][field]=value;tests.append(n)
 n=copy.deepcopy(m);n['balance']['pendientes_despues']=1771;tests.append(n)
 n=copy.deepcopy(m);n['filas'].append(copy.deepcopy(n['filas'][0]));tests.append(n)
 for q in tests:
  try:verify(base,q)
  except (AssertionError,IndexError):continue
  raise AssertionError('negativo aceptado')
 print('OK: 130 claves, 122 lecturas/5 reservas/3 retiradas, 13 propuestas/10 E1/120 P. 127 raws exactos; 607/222; 594 globales, 574 históricas/1772 P; 5 negativos rechazados.')
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--base',type=Path,required=True);a.add_argument('--candidato',type=Path,required=True);x=a.parse_args();main(x.base,x.candidato)
