import csv,io,copy,json,pathlib,hashlib,argparse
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
def validate_antecedentes(groups,source_root):
 cache={};total=0
 base=source_root.resolve()
 for i,group in enumerate(groups,1):
  for row in group['filas']:
   for anchor in row['antecedentes']:
    total+=1
    rel=P(anchor['path'])
    assert not rel.is_absolute() and '..' not in rel.parts
    path=(base/rel).resolve()
    assert path.is_relative_to(base) and path.is_file(), f"Antecedente ausente: {rel}"
    if rel not in cache:
     data=path.read_bytes();actual=blob(data)
     assert actual==anchor['blob'], f"Blob antecedente distinto: {rel}"
     reader=csv.reader(io.StringIO(data.decode('utf-8-sig'),newline=''))
     header=next(reader);records=[];start=reader.line_num+1
     for rec in reader:
      records.append((start,dict(zip(header,rec))))
      start=reader.line_num+1
     cache[rel]=(actual,records)
    actual,records=cache[rel]
    assert actual==anchor['blob']
    matches=[(n,line,r) for n,(line,r) in enumerate(records,1) if row['identidad'] in (r.get('identidad'),r.get('identidad_campana'),r.get('identidad_candidata'),r.get('id'))]
    assert len(matches)==1, f"Identidad antecedente no única: {rel} {row['identidad']}"
    n,line,r=matches[0]
    if 'ordinal' in anchor:
     assert anchor['ordinal']==(line if i==2 else n), f"Localizador antecedente distinto: {rel} {row['identidad']}"
    else:
     assert anchor.get('identidad')==row['identidad']
    keys={'prioridades-tecnicas-274-revision.csv':'decision_actual','revision-propuestas-e1-259.csv':'decision_revisada','validacion-subconjunto-propuestas-e1.csv':'decision_revisada','propuestas-e1-320-reconciliacion.csv':'decision_semantica_actual','adjudicacion-semantica-1708.csv':'decision_semantica','matriz-171.csv':'estado_propuesto'}
    key=keys.get(rel.name,'propuesta')
    assert r.get(key)==anchor['decision'] and anchor['decision'] in ('P','P_CONSERVADA'), f"Decisión antecedente distinta: {rel}"
 assert len(cache)==12 and total==405
 return {'archivos':len(cache),'localizadores':total}
validate(g,a,c)
root=P('../../../..')
parser=argparse.ArgumentParser()
parser.add_argument('--raiz-antecedentes',type=P,default=root,help='Réplica exacta de archivos fuente para QA local; por defecto, raíz del checkout.')
args=parser.parse_args()
ante=validate_antecedentes(g,args.raiz_antecedentes)
for p,v in pref.items():
 b=(root/p).read_bytes();pre=b[:v['prefix_bytes']];suf=b[v['prefix_bytes']:]
 assert blob(pre)==v['base_blob'] and hashlib.sha256(suf).hexdigest()==v['suffix_sha256']
pilot=(root/'registro-investigacion/piloto.csv').read_bytes();old=pilot[:pref['registro-investigacion/piloto.csv']['prefix_bytes']]
rows=list(csv.DictReader(io.StringIO(pilot.decode(),newline='')));oldrows=list(csv.DictReader(io.StringIO(old.decode(),newline='')))
assert len(rows)==575 and len(oldrows)==574 and rows[:-1]==oldrows and rows[-1]==c['candidate_row']
negative=[]
def mut(name,change):
 x=copy.deepcopy(g);y=copy.deepcopy(a);z=copy.deepcopy(c);change(x,y,z)
 try:validate(x,y,z);validate_antecedentes(x,args.raiz_antecedentes)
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
mut('antecedente inexistente',lambda x,y,z:x[1]['filas'][0]['antecedentes'][0].update(path='registro-investigacion/antecedente-ausente.csv'))
mut('blob antecedente falso',lambda x,y,z:x[1]['filas'][0]['antecedentes'][0].update(blob='0'*40))
mut('ordinal antecedente falso',lambda x,y,z:x[1]['filas'][0]['antecedentes'][0].update(ordinal=999999))
mut('decisión antecedente falsa',lambda x,y,z:x[1]['filas'][0]['antecedentes'][0].update(decision='E1'))
print(json.dumps({'valid':True,'antecedentes_verificados':ante,'counts':{'identidades':387,'sustantivas':365,'reservas':22,'E1':1,'P':386,'muse_no_contado':130,'piloto_prefijo':574,'piloto_propuesto':575},'negativos':negative},ensure_ascii=False,indent=2))
