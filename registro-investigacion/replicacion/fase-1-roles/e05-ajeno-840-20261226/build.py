#!/usr/bin/env python3
"""Offline exact bibliographic tuple bridges; never changes E-05 or selection."""
import csv, pathlib, re, unicodedata, os, hashlib
ROOT = pathlib.Path(__file__).resolve().parent
SNAP = pathlib.Path(os.environ['PARTYROLE_SNAPSHOT']).resolve()
BASE = 'registro-investigacion/replicacion/fase-1-roles/'
MATRIX = pathlib.Path(os.environ['PARTYROLE_CRUCE_1915']).resolve()
MATRIX_SHA = '19cc83a3941a6d926a40221d3b60a87ece0db06cb6955f4906016ae8f073ed15'
E05 = SNAP / (BASE + 'e05-relaciones-pendientes-20261219/cruce-filas-validas-22.csv')
SEM = SNAP / (BASE + 'campana-metadata-e05-pd-1969-local-20261223/adjudicacion-semantica-1708.csv')
INV = SNAP / (BASE + 'campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv')
DISP = SNAP / (BASE + 'disposicion-saldo-historico-1791-20261224/disposicion-1791.csv')
PILOT = SNAP / 'registro-investigacion/piloto.csv'
HIST = SNAP / (BASE + 'cruce-historicos-364-20261222/cruce-364.csv')
FORMAL = SNAP / (BASE + 'formalizacion-e05-247-20261222/adjudicacion-formal-210.csv')
SOURCES = SNAP / '02-bibliografia/fuentes.csv'

def read(path):
    with path.open(encoding='utf-8-sig', newline='') as f: return list(csv.DictReader(f))
def norm(s):
    s = unicodedata.normalize('NFKD', (s or '').casefold())
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return ' '.join(re.sub(r'[^a-z0-9]+', ' ', s).split())
def year(s):
    m = re.search(r'\b(?:19|20)\d{2}\b', s or '')
    return m.group(0) if m else ''
def first_author(s):
    s = (s or '').split(';')[0].split('|')[0].strip()
    s = re.sub(r'\s+et\s+al\.?$', '', s, flags=re.I)
    return norm(s)
def doi(s):
    s=(s or '').strip().lower()
    s=re.sub(r'^https?://(?:dx\.)?doi\.org/', '', s)
    s=re.sub(r'^doi\s*:\s*', '', s)
    return s.strip(' .;,')

def norm_id(s):
    s=(s or '').strip()
    s=re.sub(r'^https?://openalex.org/', '', s, flags=re.I)
    return s.upper() if re.fullmatch(r'W\d+', s, flags=re.I) else ''

def direct_indexes():
    ids=set(); dois=set()
    specs=[(INV,['id_openalex'],['doi']),(DISP,['clave'],[]),(PILOT,['id','duplicado_de'],[]),
           (SEM,['id_openalex_solicitado','id_openalex_respuesta'],['doi_esperado','doi_respuesta_primario']),
           (HIST,['openalex_id'],['doi']),(FORMAL,['id_proveedor'],['doi']),(SOURCES,['id'],['doi'])]
    for path, ifields, dfields in specs:
        for r in read(path):
            for f in ifields:
                value=norm_id(r.get(f,''))
                if value: ids.add(value)
            for f in dfields:
                value=doi(r.get(f,''))
                if value.startswith('10.') and '/' in value: dois.add(value)
            # One explicit, archived alias: the W4200230695 pilot rationale names DOI 10.3233/ao-210256.
            if norm_id(r.get('id')) == 'W4200230695':
                if '10.3233/ao-210256' in (r.get('motivo','').lower() + ' ' + r.get('motivo_etapa2','').lower()):
                    dois.add('10.3233/ao-210256')
    return ids, dois

def main():
    e05, sem = read(E05), read(SEM)
    known_ids, known_dois = direct_indexes()
    groups = {}
    for row in e05: groups.setdefault(row['clave_cruce'], []).append(row)
    assert hashlib.sha256(MATRIX.read_bytes()).hexdigest()==MATRIX_SHA
    matriz=read(MATRIX)
    assert len(matriz)==1915 and len({x['clave_recuperacion'] for x in matriz})==1915
    assert sum(bool(x['clave_universo_candidata']) for x in matriz)==920
    exact={x['clave_recuperacion'] for x in matriz if x['etiquetas_titulo_historicas']=='AJENO_TITULO' and not x['clave_universo_candidata']}
    assert len(exact)==840 and exact <= set(groups)
    semidx = {}
    for s in sem:
        title = s.get('titulo_respuesta') or s.get('titulo_capturado') or ''
        y = year(s.get('fecha_publicacion_respuesta') or '') or year(s.get('fecha_publicacion_respuesta') or '')
        # Some adjudication rows retain the year only in response date; the fixed title metadata may have it in source fields.
        if not y: y = year(s.get('titulo_capturado') or '')
        author = first_author(s.get('autores_respuesta') or '')
        key=(norm(title), y, author)
        if all(key): semidx.setdefault(key, []).append(s)
    out=[]
    for key, appearances in sorted(groups.items()):
        row=appearances[0]
        if key not in exact: continue
        query=(norm(row.get('titulo')), year(row.get('anio')), first_author(row.get('autor_inicial')))
        if not all(query): continue
        for s in semidx.get(query, []):
            e_doi=doi(row.get('doi')); s_doi=doi(s.get('doi_respuesta_primario') or s.get('doi_esperado'))
            if e_doi and s_doi and e_doi != s_doi:
                relation='CONFLICTO_DOI_MISMO_TITULO_ANIO_AUTOR; no fusionar'
            elif e_doi and s_doi and e_doi == s_doi:
                relation='DOI_RESPUESTA_Y_TUPLA_COINCIDENTES; DOI esperado puede discrepar; no fusionar'
            else:
                relation='PUENTE_CANDIDATO_TRIPLE_EXACTA; DOI ausente en un lado'
            out.append({
                'clave_e05':key,'clasificacion_e05':row['clasificacion'],'proveedor':row['proveedor'],
                'consulta_literal':row['consulta_literal'],'pagina':row['pagina'],'ordinal':row['ordinal'],
                'id_proveedor':row['id_proveedor'],'doi_e05':row['doi'],'titulo_e05':row['titulo'],
                'anio_e05':row['anio'],'autor_inicial_e05':row['autor_inicial'],
                'identidad_archivada':s.get('identidad',''),'id_openalex_archivado':s.get('id_openalex_respuesta') or s.get('id_openalex_solicitado',''),
                'doi_archivado':s.get('doi_respuesta_primario') or s.get('doi_esperado',''),'doi_esperado_archivado':s.get('doi_esperado',''),
                'titulo_archivado':s.get('titulo_respuesta') or s.get('titulo_capturado',''),
                'anio_archivado':year(s.get('fecha_publicacion_respuesta') or ''),
                'autores_archivados':s.get('autores_respuesta',''),'decision_piloto_archivada':s.get('decision_actual',''),
                'decision_semantica_archivada':s.get('decision_semantica',''),
                'locator_archivado':s.get('localizador_previo',''),'relacion':relation,
                'limite':'Puente de metadatos; no modifica etiqueta E-05, decisión oficial ni demuestra elegibilidad.'
            })
    path=ROOT/'puentes-tuple-exacta.csv'
    fields=list(out[0]) if out else []
    with path.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(out)
    dup_groups={}
    for key, appearances in groups.items():
        row=appearances[0]
        if key not in exact: continue
        triple=(norm(row.get('titulo')), year(row.get('anio')), first_author(row.get('autor_inicial')))
        if all(triple): dup_groups.setdefault(triple, []).append(row)
    dup_rows=[]
    for triple, rows in sorted(dup_groups.items()):
        keys=sorted({r['clave_cruce'] for r in rows})
        if len(keys)<2: continue
        for r in rows:
            dup_rows.append({'titulo_normalizado':triple[0], 'anio':triple[1], 'autor_inicial_normalizado':triple[2],
              'clave_e05':r['clave_cruce'],'proveedor':r['proveedor'],'consulta_literal':r['consulta_literal'],
              'pagina':r['pagina'],'ordinal':r['ordinal'],'id_proveedor':r['id_proveedor'],'doi':r['doi'],
              'titulo':r['titulo'],'advertencia':'Colisión de tupla exacta, no demuestra equivalencia de DOI/edición; conservar claves separadas hasta cotejo.'})
    dpath=ROOT/'agrupaciones-duplicado-candidatas.csv'
    dfields=list(dup_rows[0]) if dup_rows else []
    with dpath.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=dfields);w.writeheader();w.writerows(dup_rows)
    unmatched=sum(1 for v in groups.values() if v[0]['clasificacion']=='AJENO_TITULO' and norm_id(v[0].get('id_proveedor')) not in known_ids and doi(v[0].get('doi')) not in known_dois)
    matched_ajeno=sum(1 for v in groups.values() if v[0]['clasificacion']=='AJENO_TITULO' and (norm_id(v[0].get('id_proveedor')) in known_ids or doi(v[0].get('doi')) in known_dois))
    old={k for k,v in groups.items() if v[0]['clasificacion']=='AJENO_TITULO' and norm_id(v[0]['id_proveedor']) not in known_ids and doi(v[0]['doi']) not in known_dois}
    assert len(old)==840 and len(exact-old)==len(old-exact)==4
    por_clave={r['clave_recuperacion']:r for r in matriz}
    diferencias=[]
    for k in sorted(old ^ exact):
        m=por_clave[k]
        d=doi(m.get('DOI_registrados','')); cruces=[]
        if k in exact:
            for src,fields in [(SEM,['doi_esperado','doi_respuesta_primario']),(HIST,['doi'])]:
                for i,r in enumerate(read(src),2):
                    if d and any(doi(r.get(f,''))==d for f in fields):
                        cruces.append(f"{src.name}:fila CSV {i}; "+(r.get('identidad') or r.get('openalex_id') or '')+"; DOI esperado "+r.get('doi_esperado','')+"; DOI respuesta "+(r.get('doi_respuesta_primario') or r.get('doi',''))+"; estado "+r.get('decision_actual',''))
        diferencias.append(dict(clave=k,pertenece_ajeno_fijo=k in exact,pertenece_paso_archivo=k in old,etiquetas_matriz=m['etiquetas_titulo_historicas'],clave_universo=m['clave_universo_candidata'],evidencia_archivada=' | '.join(cruces),limite='Diferencia de alcance, no decisión; no transferir identidad, DOI ni edición.'))
    with (ROOT/'diferencias-alcance.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(diferencias[0]));w.writeheader();w.writerows(diferencias)
    print(f'claves={len(groups)} ajeno_puro=937 ajeno_puro_con_match=97 ajeno_puro_sin_match={len(exact)} archivo_primera_aparicion={matched_ajeno+unmatched} archivo_con_puente={matched_ajeno} archivo_sin_puente={unmatched} puentes_candidatos={len(out)} grupos_duplicado={len([1 for k,v in dup_groups.items() if len({r['clave_cruce'] for r in v})>1])} claves_duplicado={len(dup_rows)}')
if __name__=='__main__': main()
