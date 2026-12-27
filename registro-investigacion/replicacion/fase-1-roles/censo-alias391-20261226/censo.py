from pathlib import Path
import argparse, csv, collections, re, hashlib, json, io, subprocess

HERE=Path(__file__).resolve().parent
CUT='f8fe5edabc2987787e81c74a843a035237c96cc7'
R='registro-investigacion/replicacion/fase-1-roles/'
INPUTS={
    'pilot': ('registro-investigacion/piloto.csv','89d4f079643ad10b764254fae4287098f0ccfc4e6a7550f716c8a510f6c0c0e7',843),
    'catalog': ('02-bibliografia/fuentes.csv','c0751f85bbe73a987561c36c5661a1599947de366de7a5465bf16fc4525bad90',373),
    'inventory': (R+'campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv','e47017a95adc46ee23f5954470a4f54efb2a1d0e2aa43d23cd07a35e251a0ded',1969),
    'semantics': (R+'campana-metadata-e05-pd-1969-local-20261223/adjudicacion-semantica-1708.csv','3727920767489011e86ba57688f7902e01966e5bb18e0b104b7c3e124503234b',1708),
    'historical_residual': (R+'conciliacion-saldo1653-20261226/saldo-1653.csv','61cbde6a47b545bfa3aa44ed13f5501e5bc8628d405da342e5c7c05550def0cd',1653),
}
parser=argparse.ArgumentParser(description='Censo offline de alias del corte #391.')
parser.add_argument('--base',type=Path,help='Directorio raíz con los cinco archivos en sus rutas relativas exactas; de otro modo usa git show desde el repositorio.')
parser.add_argument('--output',type=Path,default=HERE,help='Directorio de generación o de comparación.')
parser.add_argument('--verify',action='store_true',help='Compara bytes con los dos archivos presentes en --output; no modifica archivos.')
args=parser.parse_args()
OUT=args.output
data={}; manifest={}
for key,(path,expected_sha,expected_rows) in INPUTS.items():
    raw=(args.base/path).read_bytes() if args.base else subprocess.check_output(['git','show',f'{CUT}:{path}'])
    actual=hashlib.sha256(raw).hexdigest()
    if actual!=expected_sha: raise ValueError(f'Huella inesperada de {path}: {actual}')
    data[key]=list(csv.DictReader(io.StringIO(raw.decode('utf-8'),newline='')))
    if len(data[key])!=expected_rows: raise ValueError(f'Cantidad inesperada de registros: {path}')
    manifest[key]={'path':path,'sha256':actual,'rows':len(data[key])}
def state(r):
    return r['etapa2'] if r and r.get('etapa2') in ('I','E1','E2','D') else r['etapa1'] if r and r.get('etapa1') in ('E1','D') else 'P'
def canon(x):
    return re.sub(r'^https?://(?:dx\.)?doi\.org/','',x.strip().lower())
p={r['id']:r for r in data['pilot']}; inv={r['identidad']:r for r in data['inventory']}; sem={r['identidad']:r for r in data['semantics']}; cat={r['id']:r for r in data['catalog']}; old={r['identidad']:r for r in data['historical_residual']}
res=[id for id in old if not any(state(p.get(x))!='P' for x in [id,inv.get(id,{}).get('id_openalex'),inv.get(id,{}).get('doi')])]
assert len(res)==1571
def keys(id):
    v=inv.get(id,{});s=sem.get(id,{});f=cat.get(id,{})
    ds={k:canon(d) for k,d in [('invDOI',v.get('doi','')),('requestDOI',s.get('doi_esperado','')),('catalogDOI',f.get('doi','')),('literalDOI',id if id.startswith('10.') else ''),('returnDOI',s.get('doi_respuesta_primario',''))] if d}
    loc={f'locationDOI{n}':canon(d) for n,d in enumerate(s.get('dois_locations_respuesta','').split('|')) if d}
    ws={k:d for k,d in [('invW',v.get('id_openalex','')),('requestW',s.get('id_openalex_solicitado','')),('returnW',s.get('id_openalex_respuesta','')),('literalW',id if re.fullmatch('W[0-9]+',id) else '')] if d}
    return ds|loc|ws
formal={id:keys(id) for id in p if state(p[id])!='P'}
# Catalog IDs mentioned explicitly in the definitive pilot record are considered additional candidates, never direct proof.
catalog_to_pilot=collections.defaultdict(set)
for tid,r in p.items():
    if tid in cat and state(r)!='P':catalog_to_pilot[tid].add(tid)
    if state(r)!='P':
        for c in re.findall(r'\bSRC-\d{4}\b',r.get('motivo','')+' '+r.get('motivo_etapa2','')):
            if c in cat:catalog_to_pilot[c].add(tid)
for c,ids in catalog_to_pilot.items():
    if cat[c].get('doi'):
        for tid in ids:formal[tid]['catalogRef-'+c]=canon(cat[c]['doi'])
rows=[]
for id in sorted(res):
    q=keys(id)
    for tid,t in formal.items():
        shared=set(q.values())&set(t.values())
        if not shared:continue
        v=inv.get(id,{});s=sem.get(id,{});u=inv.get(tid,{});z=sem.get(tid,{})
        rows.append({'P_identidad':id,'formal_identidad':tid,'estado_formal':state(p[tid]),'claves_compartidas':'|'.join(sorted(shared)),'procedencia_P':'|'.join(f'{k}:{x}' for k,x in sorted(q.items()) if x in shared),'procedencia_formal':'|'.join(f'{k}:{x}' for k,x in sorted(t.items()) if x in shared),'doi_P_solicitado':s.get('doi_esperado','') or v.get('doi',''),'doi_formal_solicitado':z.get('doi_esperado','') or u.get('doi',''),'dictamen_censo':'P'})
assert {(x['P_identidad'],x['formal_identidad']) for x in rows}=={('SRC-002','SRC-003'),('SRC-S-0021','SRC-S-0019'),('SRC-S-0872','SRC-S-0878')}
for x in rows:
    x['motivo']={'SRC-002':'Cambridge 2019 capítulo 10.1017/9781108554442.013 vs ECGI working paper 2018 10.67929/ecgi-law-387-2018 formal I SRC-003 (catalogada SRC-0222): asociación OpenAlex locations no acredita misma manifestación; dictamen I especifica no sustituir versiones. P.',
    'SRC-S-0021':'Superviviente P del D ya formalizado SRC-S-0019, DOI Sage/JSTOR; coincidencia en sentido inverso, no nueva D.',
    'SRC-S-0872':'Superviviente P del D ya formalizado SRC-S-0878, DOI Emerald; coincidencia en sentido inverso, no nueva D.'}[x['P_identidad']]
csv_buffer=io.StringIO(newline='')
w=csv.DictWriter(csv_buffer,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
summary={'corte':'#391','commit':CUT,'universo_historico':2346,'residual_original':len(old),'residual_actual':len(res),'definitivas_historicas_inferidas':2346-len(res),'filas_piloto':len(p),'formal_indexadas':len(formal),'pares_compartidos_incluyendo_locations_y_D':len(rows),'nuevas_D':0,'metodo':'Normalizar DOI solo mayúsculas y prefijo URL; igualdad exacta de clave. Usar W literales/solicitados/devueltos, no inferir equivalencia por W compartido. No analizar resúmenes. Se conservan sólo dictámenes definitivos E1/E2/I/D en piloto, no D históricas sin fila formal. Catálogo por enlace ID explícito al piloto. Se incluyen coincidencias de location como señuelos para adjudicar y no como prueba. Saldo actualizado a partir de residual previo con precedencia literal/W/DOI de inventario, sin sumar duplicados.',
'inputs':manifest}
outputs={'pares-exactos.csv':csv_buffer.getvalue().encode('utf-8'),'resumen-censo.json':(json.dumps(summary,indent=2,ensure_ascii=False)+'\n').encode('utf-8')}
if args.verify:
    for name,raw in outputs.items():
        if (OUT/name).read_bytes()!=raw:raise ValueError(f'Diferencia en {name}')
    print('Verificación OK: ambos artefactos coinciden byte a byte.')
else:
    OUT.mkdir(parents=True,exist_ok=True)
    for name,raw in outputs.items(): (OUT/name).write_bytes(raw)
print(json.dumps({k:summary[k] for k in ('residual_actual','definitivas_historicas_inferidas','filas_piloto','formal_indexadas','pares_compartidos_incluyendo_locations_y_D','nuevas_D')}))
