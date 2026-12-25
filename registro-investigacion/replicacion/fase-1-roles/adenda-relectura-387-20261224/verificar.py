import csv,io,copy,json,pathlib,hashlib
P=pathlib.Path
def load(p):return json.loads(p.read_text())
def blob(x):return hashlib.sha1(f'blob {len(x)}\x00'.encode()+x).hexdigest()
g=[load(P(f'matriz-grupo{i}.json')) for i in (1,2,3)]
a=load(P('asignacion-387.json'));c=load(P('cruce-E1.json'));pref=load(P('prefijos.json'))
def validate(g,a,c):
 allrows=[]
 assert a['total']==387 and a['muse_no_incluido']==130 and len(a['grupos'])==3 and len(g)==3
 for i,m in enumerate(g):
  rows=m['filas'];allrows+=rows
  assert m['grupo']==i+1 and len(rows)==129
  assert [r['posicion'] for r in rows]==list(range(1,130))
  assert [r['identidad'] for r in rows]==a['grupos'][i]['identidades']
  assert sum(r['sustantivo'] for r in rows)==[112,124,129][i]
  assert sum(r['propuesta']=='E1' for r in rows)==[1,0,0][i]
  for r in rows:
   assert r['previa']=='P' and r['propuesta'] in ['P','E1'] and r['razon'] and r['contraste']
   assert r['raw'].endswith('.json') and r['ordinal_raw']>0 and len(r['blob'])==40 and len(r['sha256_raw'])==64
   assert r['W'] and 'abstract' not in r and 'resumen_reconstruido' not in r
   if r['identidad'] in a['grupos'][i]['retiradas_sin_examen']:assert r['propuesta']=='P' and not r['sustantivo'] and r['evidencia']=='RETIRADA_SIN_EXAMEN'
 assert len(set(r['identidad'] for r in allrows))==387 and sum(r['sustantivo'] for r in allrows)==365
 assert sum(r['propuesta']=='P' for r in allrows)==386
 e=next(r for r in allrows if r['propuesta']=='E1')
 assert e['identidad']=='SRC-S-1129' and e['W']=='W2610312603' and e['DOI']=='10.4018/ijirr.2017070104'
 assert e['ordinal_raw']==18 and e['blob']=='1620aee53da05e73d6365f5aa16fbb7cdfe26869'
 assert c['base']=='37c9d0a95c22cd087fa56863e5180444337857ea'
 assert c['checks']['exact_matches_pilot']==c['checks']['exact_matches_catalog']==0 and c['checks']['inventory_matches']==1
 assert c['candidate_row']['id']==e['identidad'] and c['candidate_row']['etapa1']=='E1' and c['candidate_row']['etapa2']==''
 assert c['projection']=={'global_definitive':562,'historical_definitive':558,'historical_pending':1788,'I':122,'formal_decisions_written':0}
 return True
validate(g,a,c)
root=P('../../../..')
for p,v in pref.items():
 b=(root/p).read_bytes();pre=b[:v['prefix_bytes']];suf=b[v['prefix_bytes']:]
 assert blob(pre)==v['base_blob'] and hashlib.sha256(suf).hexdigest()==v['suffix_sha256']
pilot=(root/'registro-investigacion/piloto.csv').read_bytes();old=pilot[:pref['registro-investigacion/piloto.csv']['prefix_bytes']]
rows=list(csv.DictReader(io.StringIO(pilot.decode(),newline='')));oldrows=list(csv.DictReader(io.StringIO(old.decode(),newline='')))
assert len(rows)==575 and len(oldrows)==574 and rows[:-1]==oldrows and rows[-1]==c['candidate_row']
negative=[]
def mut(name,change):
 x=copy.deepcopy(g);y=copy.deepcopy(a);z=copy.deepcopy(c);change(x,y,z)
 try:validate(x,y,z)
 except (AssertionError,KeyError,TypeError):negative.append({'caso':name,'rechazada':True})
 else:raise RuntimeError('Mutación aceptada: '+name)
mut('solape grupos',lambda x,y,z:x[1]['filas'][0].update(identidad=x[0]['filas'][0]['identidad']))
mut('identidad cambiada',lambda x,y,z:x[2]['filas'][0].update(identidad='W000'))
mut('E1 adicional',lambda x,y,z:x[0]['filas'][0].update(propuesta='E1'))
mut('P previa cambiada',lambda x,y,z:x[2]['filas'][0].update(previa='E1'))
mut('retirada examinada',lambda x,y,z:x[0]['filas'][121].update(sustantivo=True))
mut('alias E1 sustituye canónica',lambda x,y,z:z['candidate_row'].update(id='W2610312603'))
mut('DOI E1 sustituido',lambda x,y,z:x[0]['filas'][116].update(DOI='10.4018/ijirr.2017070105'))
mut('proyección falsa',lambda x,y,z:z['projection'].update(historical_pending=1787))
mut('Muse contado',lambda x,y,z:y.update(muse_no_incluido=0))
print(json.dumps({'valid':True,'counts':{'identidades':387,'sustantivas':365,'reservas':22,'E1':1,'P':386,'muse_no_contado':130,'piloto_prefijo':574,'piloto_propuesto':575},'negativos':negative},ensure_ascii=False,indent=2))
