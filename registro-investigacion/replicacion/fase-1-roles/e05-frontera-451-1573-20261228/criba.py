import argparse,csv,hashlib,io,json,re,unicodedata,collections
from pathlib import Path
P=Path(__file__).resolve().parent
def norm(s):
 s=unicodedata.normalize('NFKD',str(s or '').lower());return re.sub(r'[^a-z0-9]+',' ',''.join(c for c in s if not unicodedata.combining(c))).strip()
RESERVA=re.compile(r'\b(?:weapon|weapons|missile|missiles|drone|drones|military|warfare|combat|attack|attacks|targeting|surveillance|swarm|robot|robots|robotic|robotics|uav|uavs|uas|defen[cs]e|clinical|patient|patients|medical|healthcare|disease|hospital|cancer|gender|feminist|patriarchy|sexual|violence|suicide|terrorism|terrorist)\b')
G={'introduction','conclusions','conclusion','preface','editorial','abstract','multi agent systems','agent systems','overview','foreword','references'}
def triage(t,counts):
 n=norm(t)
 if not n or n in G or counts[n]>1:return 'RESERVA_IDENTIDAD','titulo nulo, generico o repetido'
 if RESERVA.search(n) or any(k in n for k in ("mid air","airborne","aerial","path planning","maze exploration","transportation control","smart factory","traffic control","target tracking","fleet coordination","target allocation")):return 'RESERVA_ALCANCE','tema que requiere delimitacion; no se abre'
 role=bool(re.search(r'\b(?:role|roles|role based|rol|roles|membership|member|members|occupancy|assignment|delegation|authority|responsibility|accountability|representation|commitment|commitments|mandate)\b',n))
 formal=bool(re.search(r'\b(?:ontology|ontologies|formal|formalization|modelling|modeling|model|framework|semantics|schema|assignment|identity|identification|contextual|organizational|organisational|organization|organisation|authorization|authorisation|delegation|governance|institutional|institution|normative)\b',n))
 org=bool(re.search(r'\b(?:organizational|organisational|organization|organisation|institutions|institutional|society|societies|coalition|coalitions|group|groups|team|teams)\b',n))
 agent=bool(re.search(r'\b(?:multi agent|multiagent|agent|agents|agentic|mas)\b',n))
 if any(k in n for k in ('institutional actions','formal composition of multi agent organization','organizational mining','decentralized identity and accountability')) or re.search(r'\b(?:role assignment|role modeling|role modelling|role ontology|role identity|role instance|role hierarchy|group membership|delegation of authority|identity of roles|organizational model|organisational model|party role)\b',n):
  return 'DIRECTA_TITULAR','senal titular explicita de rol, identidad, accion institucional u organizacion formal'
 if role or org or formal or agent or re.search(r'\b(?:identity|person|parties|party|collective|social|norms|governance|rights|obligation|obligations)\b',n):return 'POSIBLE_TITULAR','concepto candidato; mecanismo y pertinencia inciertos'
 return 'AJENA_PROVISIONAL','sin senal titular del mecanismo buscado'
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--captura-privada',type=Path,required=True);ap.add_argument('--salida',type=Path,required=True);a=ap.parse_args()
 projs=[json.loads(x) for x in (a.captura_privada/'proyecciones-metadatos.jsonl').read_text().splitlines()]
 recs=[json.loads(x) for x in (a.captura_privada/'recibos-metadatos.jsonl').read_text().splitlines()]
 rows=[];seen=set();requested=set();missing=[]
 assert len(projs)==len(recs)==16
 for p,r in zip(projs,recs):
  assert r['lote']==p['lote'] and r['estado']=='TERMINAL' and r['http']==200
  canon=(json.dumps(p,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode();assert hashlib.sha256(canon).hexdigest()==r['sha256_proyeccion']
  batch=set(r['solicitados']);assert len(batch)==len(r['solicitados']) and not requested&batch;requested|=batch
  ids={x['id'].split('/')[-1] for x in p['results']};assert len(ids)==len(p['results']) and ids<=batch and not ids&seen and set(p['no_devueltos'])==batch-ids
  seen|=ids;rows.extend(p['results']);missing.extend(p['no_devueltos'])
 assert len(requested)==1573 and len(rows)==len(seen)==1572 and len(missing)==1
 counts=collections.Counter(norm(x['title']) for x in rows)
 out=[]
 for x in sorted(rows,key=lambda y:y['id']):
  w=x['id'].split('/')[-1];t=x['title'] or '';c,reason=triage(t,counts)
  # Do not expose titles belonging to scope reserves; private projection is retained separately.
  out.append([w,x['doi'] or '' if not c.startswith('RESERVA') else '',x['publication_year'] or '',x['type'] or '',c,reason,t if c=='DIRECTA_TITULAR' else '',hashlib.sha256(t.encode()).hexdigest()])
 out.append([missing[0],'','','','NO_DEVUELTO','no devuelto en consulta exacta; no reintentar','',''])
 a.salida.mkdir(mode=0o700,parents=False,exist_ok=False)
 h=['W','doi','anio','tipo_indice','categoria_titular','motivo','titulo_solo_directa','sha256_titulo_utf8']
 with (a.salida/'criba-titular.csv').open('w',encoding='utf-8',newline='') as f:
  wr=csv.writer(f,lineterminator='\n');wr.writerow(h);wr.writerows(out)
 direct=[r for r in out if r[4]=='DIRECTA_TITULAR']
 with (a.salida/'prioridades-directas.csv').open('w',encoding='utf-8',newline='') as f:
  wr=csv.writer(f,lineterminator='\n');wr.writerow(h);wr.writerows(direct)
 print(collections.Counter(r[4] for r in out))
if __name__=='__main__':main()
