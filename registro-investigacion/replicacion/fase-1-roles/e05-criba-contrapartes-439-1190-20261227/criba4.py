import csv, hashlib, json, re, unicodedata, collections
from pathlib import Path
P=Path(__file__).resolve().parent;src=P/'criba-entrada-4.jsonl';dst=P/'criba-salida-4.csv'
expected='b412ee3c1b9f2ad36422211bfbf6f1f680124ca431efe9ce7595dce5a7c3b1e0'
raw=src.read_bytes();assert hashlib.sha256(raw).hexdigest()==expected;rows=[json.loads(l) for l in raw.decode().splitlines()];assert len(rows)==294
def norm(s):
 s=unicodedata.normalize('NFKD',s.lower());s=''.join(c for c in s if not unicodedata.combining(c));return re.sub(r'[^a-z0-9]+',' ',s).strip()
title_counts=collections.Counter(norm(r.get('title','')) for r in rows)
generic={'introduction','conclusions','concluding remarks','preface','ontology','social ontology','normativity','institutions','artifacts','artefacts','basic selfhood','the question of primacy','empathy','social reasons','replika 131 134'}
ajeno=['music','cinema','geography of taste','danish syntax','sætningskløv','scientific writing','stable isotope','pfas contamination','traffic simulation','wheelchair range','quantum ontology','gospels','world cup','art east and west','hermeneutica analogica','seven steps to language','speech acting specifies methods','literature']
def triage(title):
 n=norm(title)
 if n in generic:return ('RESERVA','metadata_identidad','Título genérico; sin mecanismo','P4')
 if title_counts[n]>1:return ('RESERVA','metadata_identidad','Título repetido; verificar identidad','P4')
 if any(k in n for k in ajeno):return ('AJENA_PROVISIONAL','dominio_ajeno','El título apunta a otro objeto','P4')
 direct=['apportioning members burdens','potential holders of claim rights','right holding','task allocation','task exchanges','fleet participation constraints','process of joining existing groups','global allocator','accountability and responsibility in business processes']
 if any(k in n for k in direct):
  if any(k in n for k in ['task allocation','task exchanges','fleet participation']):return ('DIRECTA','asignacion_responsabilidad','Asignación o participación explícita','P1')
  if any(k in n for k in ['joining existing groups','apportioning members burdens']):return ('DIRECTA','membresia_derechos','Membresía o distribución explícita','P1')
  if any(k in n for k in ['claim rights','right holding']):return ('DIRECTA','membresia_derechos','Titularidad de derechos explícita','P1')
  return ('DIRECTA','asignacion_responsabilidad','Responsabilidad o atribución explícita','P1')
 if any(k in n for k in ['role','roles','membership','member','holder','job','work dimensions']):return ('POSIBLE','roles_membresia','Concepto explícito; sin regla operativa','P2')
 if any(k in n for k in ['multi agent','multiagent','agent team','robot','agent technology']):return ('POSIBLE','agentes_sistemas','Agentes o coordinación; vínculo PartyRole incierto','P2')
 if any(k in n for k in ['organization','organisational','organizational','institution','governance','business process','legal','law','right','rights','responsibility','accountability','commitment','normativity','norms','regulation','corporate','city agency','political','public reason','social choice','fiduciary','relationship','relations','work','job']):return ('POSIBLE','organizacion_normas','Organización o normas; sin regla PartyRole explícita','P2')
 if any(k in n for k in ['collective','group','groups','solidarity','we mode','we experiences','joint','coalitional','community','communities','collectivity','plural','agency','collective action','social','person','identity','interpersonal','mutual aid','epistemic','belief','knowledge']):
  if any(k in n for k in ['epistemic','belief','knowledge','epistemology']):return ('POSIBLE','epistemologia_colectiva','Conocimiento grupal; sin asignación','P3')
  if any(k in n for k in ['agent','process','team','coordination','participation','responsibility','member','institution']):return ('POSIBLE','agentes_sistemas','Contexto operativo; vínculo no explícito','P3')
  return ('POSIBLE','agencia_colectiva','Marco colectivo; sin mecanismo explícito','P3')
 if any(k in n for k in ['healthcare','care pathway','telemedicine','health emergency','rescue','disaster response','dataflow','process management','process engineering','geospatial','knowledge graph','simulation','education','teacher','school','language','linguistic','speech','art','aesthetic','game theory','ethical','moral','psychology','science','poetry','philosophy']):return ('AJENA_PROVISIONAL','dominio_ajeno','El título no muestra mecanismo PartyRole','P4')
 return ('RESERVA','metadata_identidad','Título amplio; insuficiente para priorizar','P4')
out=[]
for i,r in enumerate(rows,1):out.append([i,r['id'].rsplit('/',1)[-1],*triage(r.get('title',''))])
assert len({r[1] for r in out})==294
with dst.open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['orden','W','clasificacion_titular_provisional','grupo','motivo_breve','prioridad']);w.writerows(out)
print(hashlib.sha256(dst.read_bytes()).hexdigest(),collections.Counter(r[2] for r in out))
