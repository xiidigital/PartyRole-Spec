"""Reproducción sin red, desde capturas versionadas. No modifica datos salvo --build."""
import csv, json, hashlib, io, pathlib, collections, sys
ROOT=pathlib.Path(__file__).resolve().parents[4]
P=pathlib.Path(__file__).resolve().parent
D=P.parent
C=D/'campana-metadata-e05-pd-1969-local-20261223'
R=D/'salientes-43-nuevas-20261222'
BASE_SHA='dfec404795b3f5042a2c0544e9e0a910a56a4e62f2d6c28b5b3ae22c3d39bc69'
BASE='85da858aa6b230a8967a14ed66f3b49d49360d0b'
REASON={
'W2048559431':'El objeto explícito es un sistema médico para ejecutar y supervisar guías clínicas mediante BPM/SOC e interfaces táctil y vocal; su contribución es soporte operativo y evaluación de usabilidad, no un modelo formal de parte/rol.',
'W2147460340':'La tesis estudia consciencia mediada tecnológicamente y diseño HCI basado en experiencia/etnografía; sus dos prototipos Panorama y CAM apoyan interacción informal y consciencia colaborativa, no especifican un mecanismo formal de parte/rol.',
'W2587846895':'El capítulo trata capacidad estatal de implementación, trampas de capacidad y adaptación iterativa impulsada por problemas; su contribución es metodología de desarrollo institucional, no representación formal de partes o roles.',
'W2883959853':'La identidad corresponde a las actas conjuntas CNIA/RJCIA 2018, cuyo resumen describe el programa y selección de trabajos; no es una contribución individual que formalice parte/rol. No se excluyen por inferencia los artículos de las actas.',
'W4307177175':'El artículo propone asistencia incremental para modelar dominios desde descripciones a diagramas de clases mediante aprendizaje de decisiones de los practicantes; su aporte medido es la precisión de sugerencias y la reducción de modificaciones, no un formalismo específico de parte/rol.'}
AMOD='W7223121227'
CATS={'P_APLICACION_TECNICA_SIN_ASIGNACION_EXPLICITA','modelo_de_dominio_mecanismo_no_determinado','aplicacion-de-dominio','campo-politico-electoral'}
SIX=['W7124158316','W7124211771','W7166687330',AMOD,'W7233776154','W853950495']
TEXT_MOTIVE='En §2, p. física 2, AMOD representa la organización mediante agentes participantes y responsabilidades especificadas y asignadas; §3, pp. físicas 2–3, examina variantes de reasignación y reorganización con trazas. El mecanismo separa responsabilidades y agentes, permite contrastar asignación contextual. No equivale toda responsabilidad a un rol, no acredita mandato jurídico ni evaluación editorial. arXiv 2610.27531v1; SRC-0189; cotejo anterior #131, comentarios 8019663622 y 8020637738.'
sha=lambda b:hashlib.sha256(b).hexdigest()
def read(p):
    with p.open(encoding='utf-8',newline='') as f:
        r=csv.DictReader(f)
        rows=[]
        while True:
            line=r.line_num+1 if r.fieldnames is not None else 2
            try: x=next(r)
            except StopIteration: break
            rows.append((line,x))
        return rows
def csv_bytes(rows, fields=None):
    s=io.StringIO(newline=''); w=csv.DictWriter(s,fieldnames=fields or list(rows[0]),lineterminator='\n'); w.writeheader();w.writerows(rows);return s.getvalue().encode()
def json_bytes(x):return (json.dumps(x,ensure_ascii=False,indent=2,sort_keys=True)+'\n').encode()
def norm(x):return x.lower().removeprefix('https://doi.org/').strip()
def wid(x):return x.rstrip('/').rsplit('/',1)[-1]
def build(base_bytes):
    assert sha(base_bytes)==BASE_SHA
    base_rows=list(csv.DictReader(io.StringIO(base_bytes.decode())))
    cols=list(base_rows[0]); ids={x['id'] for x in base_rows}; assert len(ids)==len(base_rows)==511
    old=[x for _,x in read(C/'propuestas-e1-320-reconciliacion.csv')]
    old_ids={x['identidad'] for x in old};old_doi={norm(x['doi_esperado']) for x in old if x['doi_esperado']}
    rows=read(C/'adjudicacion-semantica-1708.csv'); index={x['identidad']:(n,x) for n,x in rows}
    pilot_doi={norm(x['id']) for x in base_rows if x['id'].startswith('10.')}
    pilot_doi|={norm(x['doi_respuesta_primario']) for _,x in rows if x['identidad'] in ids and x['doi_respuesta_primario']}
    picked=[(n,x) for n,x in rows if x['decision_semantica']=='P' and x['resumen_asignable_a_edicion']=='si' and x['identidad'] not in old_ids|ids and x['categoria_motivo_semantica'] in CATS]
    assert len(picked)==192 and len({x['archivo_json'] for _,x in picked})==13
    assert not ({norm(x['doi_respuesta_primario']) for _,x in picked if x['doi_respuesta_primario']} & (old_doi|pilot_doi))
    cache={}
    def evidence(n,x):
        path=C/x['archivo_json']; data=path.read_bytes()
        assert sha(data)==x['sha256_respuesta'] and sha(x['resumen_reconstruido'].encode())==x['sha256_resumen_utf8']
        if path not in cache:cache[path]=json.loads(data)['results']
        matches=[(i,w) for i,w in enumerate(cache[path]) if wid(w['id'])==x['id_openalex_respuesta']]
        assert len(matches)==1
        i,w=matches[0];assert w['title']==x['titulo_respuesta'] and norm(w.get('doi') or '')==norm(x['doi_respuesta_primario'])
        words={p:word for word,positions in w['abstract_inverted_index'].items() for p in positions}
        assert ' '.join(words[p] for p in sorted(words))==x['resumen_reconstruido']
        return dict(identidad=x['identidad'],id_openalex=x['id_openalex_respuesta'],doi=x['doi_respuesta_primario'],titulo=x['titulo_respuesta'],lote=x['lote'],linea_csv=n,archivo_json=x['archivo_json'],indice_resultado=i,sha256_respuesta=x['sha256_respuesta'],sha256_resumen=x['sha256_resumen_utf8'])
    adjud=[]
    for n,x in picked:
        a=evidence(n,x);a.update(decision='E1' if x['identidad'] in REASON else 'P',motivo=REASON.get(x['identidad'],x['motivo_semantico']),categoria_previa=x['categoria_motivo_semantica']);adjud.append(a)
    assert {x['identidad'] for x in adjud if x['decision']=='E1'}==set(REASON)
    six=[]
    for k in SIX:
        n,x=index[k];assert k not in ids;a=evidence(n,x);a['dictamen']='I etapa 2' if k==AMOD else 'P';six.append(a)
    new=[]
    for k,m in REASON.items():
        a=next(x for x in adjud if x['identidad']==k)
        new.append(dict(fecha='2026-12-24',responsable='César Benjamín',id=k,etapa1='E1',motivo=m+' Evidencia exacta: '+a['lote']+'/'+str(a['linea_csv'])+'; adenda-seleccion-y-recibos-20261224/dictamenes.csv.',etapa2='',pendiente='',duplicado_de='',motivo_etapa2=''))
    new.append(dict(fecha='2026-12-24',responsable='César Benjamín',id=AMOD,etapa1='P',motivo='E-05: lectura dirigida en arXiv v1; SRC-0189 y #131.',etapa2='I',pendiente='',duplicado_de='',motivo_etapa2=TEXT_MOTIVE))
    assert len({x['id'] for x in new})==6 and not (ids&{x['id'] for x in new})
    appended=csv_bytes(new,cols).split(b'\n',1)[1];final=base_bytes+appended
    assert final.startswith(base_bytes)
    final_rows=base_rows+new
    outcomes=collections.Counter(x['etapa2'] or x['etapa1'] for x in final_rows)
    assert outcomes=={'I':83,'E1':411,'E2':7,'D':3,'A':13}
    own_hist=[x for _,x in read(R/'historicos-30.csv')]
    own_new=[x for _,x in read(R/'cobertura-entrante-43.csv')]
    assert len(own_hist)==30 and len(own_new)==43 and all(x['status']=='completa' for x in own_new)
    own={x['openalex_id'] for x in own_hist};own|={x['pilot_id'] for x in own_new}
    assert len(own)==73
    inc=[x['id'] for x in final_rows if x['etapa2']=='I'];missing=[k for k in inc if k not in own]
    assert len(missing)==10 and AMOD in missing and own<=set(inc)
    pairs=[x for _,x in read(R/'pares-entrantes-43.csv')]
    incident=[]
    for k in missing:
        matching=[p for p in pairs if p['citing_openalex_id']==k]
        assert matching,k
        dois={norm(p['citing_doi']) for p in matching}; assert len(dois)==1
        doi=next(iter(dois))
        if k in index: assert doi==norm(index[k][1]['doi_respuesta_primario'])
        a=matching[0]; f=R/'citas-entrantes-43'/f"{a['seed_id']}-p{a['page']}.json"; raw=json.loads(f.read_bytes())
        # Igual que validate_page en verificar_entrantes_43.py: recalcular sobre contenido.
        assert raw['seed_id']==a['seed_id'] and raw['page']==int(a['page'])
        assert raw['http_status']==200 and raw['filter']==f"cites:{a['seed_id']},to_publication_date:2026-12-12"
        assert raw['per_page']==100 and raw['returned_rows']==len(raw['results'])
        canonical=json.dumps({'meta':{'count':raw['declared_total']},'results':raw['results']},ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
        assert sha(canonical)==raw['sanitized_page_sha256']==a['sanitized_page_sha256'], f'huella R6 no coincide: {f.name}'
        # El ordinal de arista está definido por el registro primario.
        target=raw['results'][int(a['ordinal'])-1]; assert target['citing_openalex_id']==k and norm(target.get('doi') or '')==doi
        incident.append(dict(id=k,doi=doi,semilla=a['seed_id'],pagina=a['page'],ordinal=a['ordinal'],archivo=f.name,sha256_pagina=a['sanitized_page_sha256'],recibo_propio='no',naturaleza='aparición como citante, no semilla'))
    assert len(incident)==10
    summary={'base':BASE,'base_sha256':BASE_SHA,'historicas':511,'filas':517,'definitivas':504,'pendientes':1842,'universo_trazado':2346,'decisiones':dict(outcomes),'cohorte_reconstruida':192,'E1_nuevas':5,'P_conservadas':187,'I_nueva':1,'recibos_propios':73,'incluidas_sin_recibo_propio':10,'capturas_json':13,'sha256_piloto_propuesto':sha(final)}
    return final,{'dictamenes.csv':csv_bytes(adjud),'seis-prioridades.csv':csv_bytes(six),'adenda-piloto.csv':csv_bytes(new,cols),'recibos-incidentales.csv':csv_bytes(incident),'resultado-verificacion.json':json_bytes(summary)}
def main():
    pilot=ROOT/'registro-investigacion/piloto.csv'; data=pilot.read_bytes()
    # El corte nuevo conserva las 511 filas anteriores byte por byte; separar por filas CSV, no por líneas simples.
    # Reproducibilidad en repositorio público: snapshot histórico explícito, no dependencia del historial remoto.
    base=(P/'piloto-base-511.csv').read_bytes() if (P/'piloto-base-511.csv').exists() else data
    final,art=build(base)
    if '--build' in sys.argv:
        assert data in (base, final), 'No sobrescribir un piloto posterior'
        (P/'piloto-base-511.csv').write_bytes(base)
        for k,v in art.items():(P/k).write_bytes(v)
        pilot.write_bytes(final)
    else:
        assert final==data
        for k,v in art.items():assert (P/k).read_bytes()==v,k
    print(art['resultado-verificacion.json'].decode(),end='')
if __name__=='__main__':main()
