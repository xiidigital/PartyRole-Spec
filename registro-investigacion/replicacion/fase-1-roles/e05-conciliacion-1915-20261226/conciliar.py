#!/usr/bin/env python3
"""Conciliación de claves de recuperación E-05 y universo congelado; sin red."""
import argparse,csv,collections,hashlib,io,json,re,subprocess
from pathlib import Path
BASE_356="aadcb631775b8c3091480d59611680565d700d2e"
BASE_FROZEN="439471fc7d18948c01f004eefa222f3550482d67"
BASE_INV="b85e3464dcf8b084d1c6816d213c6329a5c0f578"
FILES={
 "cruce":(BASE_356,"registro-investigacion/replicacion/fase-1-roles/e05-relaciones-pendientes-20261219/cruce-filas-validas-22.csv","cruce-filas-validas-22.csv","7c150b0712e1d260026d0f05198146ee9c70b64b"),
 "inventario":(BASE_INV,"registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv","inventario1969.csv","f281d75879a8c94e7334468c3f952f7e4f6a0953"),
 "piloto_congelado":(BASE_FROZEN,"registro-investigacion/piloto.csv","piloto-congelado.csv","a7a5369a95c78b47ab14dc11ddc3f26adcfc6010"),
 "piloto_vigente":(BASE_356,"registro-investigacion/piloto.csv","piloto-main.csv","fcf08df6d47865211f65d94bc2644201bc71790a")
}
OUTSIDE={"W4415532933","W3154360074","W7152552949","W7225742120"}
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def parse(b):return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig'),newline='')))
def doi(s):return re.sub(r'^https?://(?:dx\.)?doi\.org/', '', s or '', flags=re.I).strip().lower()
def wid(s):
    w=re.sub(r'^https?://openalex\.org/','',s or '',flags=re.I).strip()
    return w if re.fullmatch(r'W[0-9]+',w) else ''
def load(args):
    out={}
    for k,(base,path,local,expected) in FILES.items():
        b=(args.insumos/local).read_bytes() if args.insumos else subprocess.check_output(['git','-C',str(args.raiz),'show',f'{base}:{path}'])
        if blob(b)!=expected:raise ValueError('ancla de blob '+k)
        out[k]=parse(b)
    return out
def build(data):
    old={x['id']:x for x in data['piloto_congelado']}
    inv={x['identidad']:x for x in data['inventario']}
    cur={x['id']:x for x in data['piloto_vigente']}
    universe=(set(old)-OUTSIDE)|set(inv)
    assert len(old)==572 and OUTSIDE<=set(old) and len(inv)==1969 and len(universe)==2346 and len(cur)==727
    wmap=collections.defaultdict(set);dmap=collections.defaultdict(set)
    for k in universe:
        if wid(k):wmap[wid(k)].add(k)
        if re.match(r'^10\.',k):dmap[doi(k)].add(k)
    for k,x in inv.items():
        if wid(x['id_openalex']):wmap[wid(x['id_openalex'])].add(k)
        if doi(x['doi']):dmap[doi(x['doi'])].add(k)
    groups=collections.defaultdict(list)
    for n,x in enumerate(data['cruce'],start=2):groups[x['clave_cruce']].append((n,x))
    assert len(data['cruce'])==2241 and len(groups)==1915
    # Explicit, independently verified alias in motive; do not indiscriminately parse mentions in narrative.
    alias_doi='10.3233/ao-210256';alias_id='W4200230695'
    assert alias_id in universe and alias_id in cur
    assert 'UFO: Unified Foundational Ontology' in cur[alias_id]['motivo'] and alias_doi.lower() in cur[alias_id]['motivo'].lower()
    out=[]
    for key,items in groups.items():
        rs=[x for _,x in items];ws=sorted({w for x in rs if (w:=wid(x['id_proveedor']))})
        ds=sorted({d for x in rs if (d:=doi(x['doi']))})
        labels=';'.join(sorted({x['clasificacion'] for x in rs}))
        candidates=set()
        for w in ws:candidates.update(wmap[w])
        for d in ds:candidates.update(dmap[d])
        basis='W_DOI_EXACTO_INVENTARIO_O_CLAVE' if candidates else 'NO_CONCILIADO_PASO_DIRECTO'
        if not candidates and alias_doi in ds:
            candidates.add(alias_id);basis='MOTIVO_PILOTO_DOI_EXACTO_EXPLICITO'
        state=''
        if len(candidates)==1:
            k=next(iter(candidates));f=cur.get(k);state=(f['etapa2'] or f['etapa1']) if f else 'SIN_FILA'
        elif len(candidates)>1:state='AMBIGUA_NO_FUSIONAR'
        x=rs[0]
        out.append({'clave_recuperacion':key,'apariciones':len(rs),'filas_logicas_cruce':';'.join(str(n) for n,_ in items),'titulo_registrado':x['titulo'],
                    'autor_inicial_registro':x['autor_inicial'],'anio_registro':x['anio'],'W_registradas':';'.join(ws),'DOI_registrados':';'.join(ds),
                    'etiquetas_titulo_historicas':labels,'clave_universo_candidata':';'.join(sorted(candidates)),'base_del_cruce':basis,
                    'estado_actual_de_clave_conciliada':state,
                    'limite':'Coincidencia de identidad por identificadores; no implica equivalencia de manifestaciones.' if candidates else 'Sin match en el paso directo ni el alias revisado; no demuestra ausencia o novedad; cotejar otras anclas.'})
    out.sort(key=lambda x:x['clave_recuperacion'])
    return out,universe
def validate(rows,u):
    assert len(rows)==1915 and len({x['clave_recuperacion'] for x in rows})==1915
    assert sum(x['apariciones'] for x in rows)==2241 and len(u)==2346
    assert len({f for x in rows for f in x['filas_logicas_cruce'].split(';')})==2241
    counts=collections.Counter(x['base_del_cruce'] for x in rows)
    assert counts=={'W_DOI_EXACTO_INVENTARIO_O_CLAVE':917,'MOTIVO_PILOTO_DOI_EXACTO_EXPLICITO':1,'NO_CONCILIADO_PASO_DIRECTO':997}
    for x in rows:
        candidates=set(x['clave_universo_candidata'].split(';'))-{''}
        assert candidates<=u
        assert bool(candidates)==bool(x['estado_actual_de_clave_conciliada'])
        # No new scientific decision is assigned; the state is only a lookup of an existing row.
    conflicts=[x for x in rows if x['etiquetas_titulo_historicas']=='AJENO_TITULO' and x['estado_actual_de_clave_conciliada']=='I']
    assert len(conflicts)==6
    missing=collections.Counter(x['etiquetas_titulo_historicas'] for x in rows if not x['clave_universo_candidata'])
    assert missing=={'AJENO_TITULO':840,'PERTINENTE_TITULO':83,'DUDOSO_TITULO':72,'AJENO_TITULO;DUDOSO_TITULO':2},missing
    return {'apariciones':2241,'claves_recuperacion':1915,'universo_congelado':2346,'cruces_directos':917,'alias_explicito_piloto':1,'sin_conciliar_en_este_paso':997,
            'sin_conciliar_por_etiqueta':dict(missing),'ajeno_historico_I_actual':[x['clave_universo_candidata'] for x in conflicts],
            'clasificacion_y_estado':dict(collections.Counter(x['etiquetas_titulo_historicas']+' | '+(x['estado_actual_de_clave_conciliada'] or 'SIN_CRUCE') for x in rows)),
            'decisiones_nuevas':0,'consultas_nuevas':0}
def main():
    ap=argparse.ArgumentParser()
    gr=ap.add_mutually_exclusive_group(required=True);gr.add_argument('--raiz',type=Path);gr.add_argument('--insumos',type=Path)
    ap.add_argument('--salida',type=Path,required=True);a=ap.parse_args()
    rows,u=build(load(a));summary=validate(rows,u)
    # Negative tests: duplicates, count, automatic exclusion, lost crosswalk.
    for test in ('duplicado','conteo','nuevo_dictamen','perdida_alias'):
        r=[dict(x) for x in rows]
        if test=='duplicado':r[1]['clave_recuperacion']=r[0]['clave_recuperacion']
        elif test=='conteo':r[0]['apariciones']+=1
        elif test=='nuevo_dictamen':next(x for x in r if not x['clave_universo_candidata'])['estado_actual_de_clave_conciliada']='E1'
        else:next(x for x in r if x['base_del_cruce']=='MOTIVO_PILOTO_DOI_EXACTO_EXPLICITO')['clave_universo_candidata']=''
        try:validate(r,u)
        except AssertionError:pass
        else:raise AssertionError('negativo no detectado: '+test)
    a.salida.mkdir(parents=True,exist_ok=True)
    with (a.salida/'cruce-1915-claves.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
    (a.salida/'resumen.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(summary,ensure_ascii=False))
if __name__=='__main__':main()
