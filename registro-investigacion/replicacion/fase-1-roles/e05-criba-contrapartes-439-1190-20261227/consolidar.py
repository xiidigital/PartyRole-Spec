import csv,json,hashlib,collections
from pathlib import Path
P=Path(__file__).resolve().parent
expected=['ebbb6d1d42a822d8c27c6ea16f4b65b987f1656c94f5356c9560a1df694d2618','5377c875a29c9ddf35dde9ac0ebe44c312e4115963f68e4b4d202c062304714f','82758dfd9477fba967ab1ee988d98d9e4943f40837eb8af42c8b3fc39c5f428f','b412ee3c1b9f2ad36422211bfbf6f1f680124ca431efe9ce7595dce5a7c3b1e0']
g=json.loads((P/'codigos-bloques-1-3.json').read_text());prio={'DIRECTA':'ALTA','POSIBLE':'MEDIA','RESERVA':'RESERVA','AJENA_PROVISIONAL':'SIN_PRIORIDAD'}
reasons={'D1':'Asignación de tareas/metas explícita (solo título)','D2':'Responsabilidad/accountability explícita (solo título)','D3':'Relaciones sociales de agentes/compromisos (solo título)','D4':'Identidad en colectividades multiagente (solo título)','P1':'Agencia/social/colectivos; mecanismo sin verificar','P2':'Agentes/procesos/coordinación; relación PartyRole no explícita','P3':'Identidad/derecho/autoridad; mecanismo sin verificar','P4':'Señal temática incierta; no decide elegibilidad','R1':'Reseña, resumen o volumen; insuficiente','R2':'Fragmento o identidad/título incompleto','X1':'Evacuación o emergencias; otro objeto titular','X2':'Redes u optimización; otro objeto titular','X3':'Espacial o ambiental; otro objeto titular','X4':'Algoritmo o biología; otro objeto titular','X5':'Psicológico o cultural; otro objeto titular','X6':'Otro objetivo titular; no muestra mecanismo PartyRole'}
allrows=[]
for i,exp in enumerate(expected,1):
 raw=(P/f'criba-entrada-{i}.jsonl').read_bytes();assert hashlib.sha256(raw).hexdigest()==exp
 rows=[json.loads(l) for l in raw.decode().splitlines()];ids=[r['id'].rsplit('/',1)[-1] for r in rows];assert len(ids)==len(set(ids))==294
 m={}
 if i in (1,2):
  for c,code,ws in g[f'g{i}']:
   for w in ws.split():assert w in ids and w not in m; m[w]=(c,code,reasons.get(code,code.replace('_',' ')))
  fallback=('AJENA_PROVISIONAL','objeto_aplicado_distinto','Otro objeto titular, no E1') if i==1 else ('POSIBLE','P4',reasons['P4'])
  for w in ids:
   if w not in m:m[w]=fallback
 elif i==3:
  codes={'D1':('DIRECTA','Obligaciones de rol explícitas en título'), 'P1':('POSIBLE','Estructura/agente/relación/institución sugerida; no valida aporte'), 'P2':('POSIBLE','Tema social/colectivo afín, mecanismo no explícito'), 'A1':('AJENA_PROVISIONAL','Otro dominio por título, no E1'), 'A2':('AJENA_PROVISIONAL','Uso titular de rol distinto de PartyRole, no E1'), 'R1':('RESERVA','Título genérico o insuficiente')}
  for code,ordinals in g['g3'].items():
   for n in ordinals:
    w=ids[n-1];assert w not in m;m[w]=(codes[code][0],code,codes[code][1])
 else:
  raw4=(P/'criba-salida-4.csv').read_bytes();assert hashlib.sha256(raw4).hexdigest()=='bd70e4665df9ded8276c9ad8a71b4d010bfa2fc0889c36edc12eaf9cc4379a19'
  for x in csv.DictReader((P/'criba-salida-4.csv').open()):assert x['W'] in ids and x['W'] not in m;m[x['W']]=(x['clasificacion_titular_provisional'],x['grupo'],x['motivo_breve'])
 assert set(m)==set(ids) and len(m)==294
 counts=collections.Counter(x[0] for x in m.values());print(i,dict(counts)); assert counts==collections.Counter([{'DIRECTA':9,'POSIBLE':73,'AJENA_PROVISIONAL':206,'RESERVA':6},{'DIRECTA':8,'POSIBLE':209,'AJENA_PROVISIONAL':68,'RESERVA':9},{'DIRECTA':1,'POSIBLE':197,'AJENA_PROVISIONAL':71,'RESERVA':25},{'DIRECTA':10,'POSIBLE':166,'AJENA_PROVISIONAL':39,'RESERVA':79}][i-1])
 for n,w in enumerate(ids,1):
  c,code,reason=m[w];allrows.append([i,n,w,c,code,reason,prio[c],'PROVISIONAL_NO_E05'])
assert len(allrows)==1176 and len(set(r[2] for r in allrows))==1176
with (P/'criba-consolidada.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['bloque','ordinal','W','clase_titular_provisional','codigo','motivo','prioridad','alcance']);w.writerows(allrows)
print('total',collections.Counter(r[3] for r in allrows),'sha',hashlib.sha256((P/'criba-consolidada.csv').read_bytes()).hexdigest())
