#!/usr/bin/env python3
"""Construye la propuesta local de 51 E1 R6 desde evidencia versionada."""
from __future__ import annotations
import csv, hashlib, json, pathlib, shutil, sys

PKG = pathlib.Path(__file__).resolve().parent
ROOT = PKG.parents[3]
PHASE = ROOT / 'registro-investigacion/replicacion/fase-1-roles'
R6 = PHASE / 'cribado-r6-local-20261222'
CROSS = PHASE / 'salientes-43-nuevas-20261222'
PILOT = ROOT / 'registro-investigacion/piloto.csv'
SNAPSHOT = PKG / 'piloto-propuesto-377.csv'

def readcsv(path):
    with path.open(encoding='utf-8-sig', newline='') as f: return list(csv.DictReader(f))
def writecsv(path, rows, fields):
    with path.open('w', encoding='utf-8', newline='') as f:
        w=csv.DictWriter(f, fieldnames=fields, lineterminator='\n', extrasaction='ignore')
        w.writeheader(); w.writerows(rows)
def normdoi(v):
    v=(v or '').strip().lower()
    for prefix in ('https://doi.org/','http://doi.org/','https://dx.doi.org/','http://dx.doi.org/'):
        if v.startswith(prefix): v=v[len(prefix):]; break
    return v.rstrip('/')
def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def main():
    revision=readcsv(R6/'revision-titular-76.csv')
    r6=readcsv(R6/'cribado-1467.csv')
    crossrows=readcsv(CROSS/'cruce-identidades-entrantes.csv')
    original=readcsv(PKG/'piloto-historico-326.csv')
    if len(original)!=326: raise SystemExit('baseline piloto debe tener exactamente 326 filas')
    source_bytes=(PKG/'piloto-historico-326.csv').read_bytes()
    selected=[x for x in revision if x['decision_revisada']=='E1_ETAPA1_PROPUESTA']
    if len(selected)!=51 or len({x['id_openalex'] for x in selected})!=51: raise SystemExit('conjunto E1 R6 no es exactamente 51 IDs únicos')
    byid={x['id_openalex']:x for x in r6}
    physical={str(i):line for i,line in enumerate((CROSS/'cruce-identidades-entrantes.csv').read_text(encoding='utf-8-sig').splitlines(),1)}
    cross_byid={x['citing_openalex_id']:x for x in crossrows}
    for x in selected:
        source=byid.get(x['id_openalex'])
        if not source or source['decision_propuesta'] not in ('P_PENDIENTE','E1_ETAPA1_PROPUESTA'): raise SystemExit('origen R6 ausente/decisión incompatible: '+x['id_openalex'])
        if source['titulo']!=x['titulo'] or normdoi(source['doi'])!=normdoi(x['doi']): raise SystemExit('ID/DOI/título no concuerdan: '+x['id_openalex'])
        if source['categoria_cruce']!='NUEVA_SIN_COINCIDENCIA_EXACTA' or source['coincide_piloto326']!='no': raise SystemExit('fila no es identidad nueva/no duplicada: '+x['id_openalex'])
        line=physical.get(x['linea_fisica_cruce'])
        if line is None: raise SystemExit('línea física R6 inexistente: '+x['linea_fisica_cruce'])
        cells=next(csv.reader([line]))
        if len(cells)<3 or cells[0]!=x['id_openalex'] or cells[2]!=x['titulo'] or normdoi(cells[1])!=normdoi(x['doi']): raise SystemExit('localizador físico no identifica ID/DOI/título: '+x['id_openalex'])
        c=cross_byid.get(x['id_openalex'])
        if not c or c['exact_pilot_id_match']!='no' or c['exact_prior_citation_id_match']!='no': raise SystemExit('cruce de identidad no concuerda: '+x['id_openalex'])
        if not x['objeto_fuera_de_alcance'].strip() or not x['motivo_revision'].strip() or 'no se revisó resumen ni texto' not in x['motivo_revision'].lower(): raise SystemExit('faltan motivo/alcance/límite de título: '+x['id_openalex'])
    ids_old={x['id'].strip() for x in original}
    dois_old={normdoi(x['id']) for x in original if normdoi(x['id']) and x['id'].strip().lower().startswith(('10.','https://doi.org/','http://doi.org/'))}
    newrows=[]; formal=[]
    for x in selected:
        doi=normdoi(x['doi']); key=doi or x['id_openalex']
        if key in ids_old or (doi and doi in dois_old): raise SystemExit('duplicado por ID/DOI del piloto: '+x['id_openalex'])
        title=x['titulo'].replace('\n',' ').replace('\r',' ')
        reason=(f"E-05 R6 #251; OpenAlex ID {x['id_openalex']}; DOI {doi or 'no depositado'}; título exacto: {title}; "
                f"E1 de etapa 1 por objeto fuera de alcance identificado en el título: {x['objeto_fuera_de_alcance']}. "
                f"Motivo revisado: {x['motivo_revision']} Fuente y localizador interno: cribado-r6-local-20261222/cribado-1467.csv por ID/DOI; "
                f"cruce-identidades-entrantes.csv:L{x['linea_fisica_cruce']}. Evidencia limitada a título/metadatos: no se revisaron resumen ni texto.")
        newrows.append({'fecha':'2026-12-23','responsable':'César Benjamín','id':key,'etapa1':'E1','motivo':reason,'etapa2':'','pendiente':'','duplicado_de':'','motivo_etapa2':''})
        formal.append({'id_openalex':x['id_openalex'],'doi_original':x['doi'],'doi_normalizado':doi,'titulo':x['titulo'],'linea_fisica_cruce':x['linea_fisica_cruce'],'decision':'E1','etapa':'etapa 1','base_previa':'P_PENDIENTE','evidencia':'Título/metadatos capturados; sin resumen ni texto','objeto_fuera_de_alcance':x['objeto_fuera_de_alcance'],'motivo_revision':x['motivo_revision'],'id_piloto':key,'fuente_localizador':'cribado-r6-local-20261222/cribado-1467.csv por ID/DOI; salientes-43-nuevas-20261222/cruce-identidades-entrantes.csv:L'+x['linea_fisica_cruce'],'duplicado_piloto':'no por ID/DOI normalizado'})
    writecsv(PKG/'formalizacion-e1-etapa1-51.csv',formal,list(formal[0]))
    # Reconstruye desde el snapshot congelado. El prefijo de 326 filas nunca se serializa de nuevo.
    import io
    suffix=bytearray()
    if source_bytes and not source_bytes.endswith(b'\n'): suffix.extend(b'\n')
    for row in newrows:
        s=io.StringIO(newline=''); w=csv.writer(s,lineterminator='\n'); w.writerow([row[k] for k in ['fecha','responsable','id','etapa1','motivo','etapa2','pendiente','duplicado_de','motivo_etapa2']]); suffix.extend(s.getvalue().encode('utf-8'))
    expected_pilot=source_bytes+bytes(suffix)
    # #252 owns a fixed historical snapshot. Never write the shared pilot: later
    # reviewed batches may extend it while this package remains reproducible.
    if SNAPSHOT.exists() and SNAPSHOT.read_bytes()!=expected_pilot:
        raise SystemExit('snapshot local de #252 difiere de la reconstrucción; no se sobrescribe')
    SNAPSHOT.write_bytes(expected_pilot)
    (PKG/'PILOTO_SHA256.txt').write_text(sha(SNAPSHOT)+'  piloto-propuesto-377.csv\n',encoding='utf-8')
    shared=PILOT.read_bytes()
    if not shared.startswith(expected_pilot): raise SystemExit('piloto compartido no conserva el prefijo exacto de #252')
    priorities=readcsv(PKG/'prioridades-20.csv')
    if len(priorities)!=20: raise SystemExit('prioridades debe conservar exactamente 20 filas')
    priority_by={x['grupo_o_id']:x for x in priorities}
    comparison_ids=['SRC-S-0672','SRC-S-0687','SRC-S-0707','SRC-S-0774','SRC-S-0779']
    adjud=readcsv(PHASE/'consolidado-907-propuestas-20261222/adjudicacion-final.csv')
    adjud_by={x['grupo']:x for x in adjud}
    contextual=[]
    extra={
      'SRC-S-0774':'Aporte documental del usuario: ficha editorial con fecha explícita 2026-08-28; PDF editorial CC BY-NC 4.0; p.317 (hoja 6) desarrolla criterio por región espaciotemporal. Sin hash binario verificado.',
      'SRC-S-0779':'Aporte documental del usuario: PDF editorial, p.43 criterio de separabilidad; p.45 (hoja 3) calentamiento/rotación simultáneos con efectos causales distintos pese a colocalización; p.49 predicciones causales distintas. Sin hash binario ni licencia de redistribución acreditados.'}
    for gid in comparison_ids:
        p=priority_by[gid]; a=adjud_by[gid]
        contextual.append({'grupo':gid,'doi':a['doi'],'titulo':a['titulo'],'estado':'P contextual; no E1 ni I','nivel_evidencia_previo':a['nivel_evidencia'],'localizador_exactamente_conservado':a['fuente_localizador'],'motivo_fuente_conservado':a['motivo_fuente'],'evidencia_aportada':extra.get(gid,''),'limite':'No conecta por sí solo identidad de evento/sortal con identidad de parte, asignación contextual, autoridad, mandato o ejercicio. Mantener P.'})
    writecsv(PKG/'comparadores-contextuales-5.csv',contextual,list(contextual[0]))
    blockers=[priority_by['SRC-S-0704'],priority_by['SRC-S-0894']]
    writecsv(PKG/'impedimentos-sin-reintento-2.csv',blockers,list(blockers[0]))
    future=priorities[7:]
    if len(future)!=13: raise SystemExit('lista dirigida futura debe tener 13 casos')
    for r in future: r['consulta']='NO REALIZADA; solo con autorización futura'
    writecsv(PKG/'consulta-dirigida-futura-13.csv',future,list(future[0]))
    # Resumen reproducible de categorías; E1 formalizadas dejan R6-P sin cambio respecto a corte ya depurado.
    c247=readcsv(PHASE/'consolidado-907-propuestas-20261222/adjudicacion-final.csv')
    f8=readcsv(CROSS/'formalizacion-8-e1.csv')
    pending=[x for x in c247 if x['decision_final'] in ('P','D')]
    keys8=set()
    for x in f8: keys8.add(x['grupo'])
    formal8=[x for x in c247 if x['grupo'] in keys8]
    if len(c247)!=907 or len(pending)!=697 or len(formal8)!=8 or any(x['decision_final']!='P' for x in formal8): raise SystemExit('saldo #247/8 E1 no coincide')
    residual=[x for x in pending if x['grupo'] not in keys8]
    if len(residual)!=689: raise SystemExit('saldo residual #247 no es 689')
    r6p=[x for x in r6 if x['decision_propuesta']=='P_PENDIENTE']
    if len(r6)!=1467 or len(r6p)!=1280: raise SystemExit('saldo R6 no coincide')
    def ids(row, id_fields, doi_fields):
        out=set()
        for field in id_fields:
            v=(row.get(field) or '').strip().rstrip('/')
            if v:
                out.add(v.lower())
                if '/w' in v.lower(): out.add(v.lower().rsplit('/',1)[-1])
        for field in doi_fields:
            d=normdoi(row.get(field))
            if d: out.add('doi:'+d)
        return out
    active_keys=set().union(*(ids(x,['id_openalex'],['doi']) for x in r6p))
    residual_keys=set().union(*(ids(x,['id_proveedor'],['doi']) for x in residual))
    overlap=active_keys & residual_keys
    if overlap: raise SystemExit('intersección activa R6/#247 no vacía: '+repr(sorted(overlap)))
    # Comprueba las ocho formalizaciones del PR #250 por identidad de proveedor/DOI, no solo grupo.
    for f in f8:
        candidates=[x for x in c247 if x['grupo']==f['grupo']]
        if len(candidates)!=1: raise SystemExit('grupo formalizado #250 no es único: '+f['grupo'])
        row=candidates[0]
        expected=ids({'id':f['id_piloto'],'doi':f['doi']},['id'],['doi'])
        if not (expected & ids(row,['id_proveedor'],['doi'])): raise SystemExit('formalización #250 no coteja ID/DOI: '+f['grupo'])
    pilot_new=list(csv.DictReader(expected_pilot.decode('utf-8-sig').splitlines()))
    if len(pilot_new)!=377: raise SystemExit('piloto nuevo no tiene 377 filas')
    qdir=PKG/'consultas-dirigidas-openalex-13-20261223'
    qdec=readcsv(qdir/'dictamenes-e05-13.csv') if (qdir/'dictamenes-e05-13.csv').exists() else []
    summary={'base_head':'7fc5126b2cb8f7c900c5b690cd2dafafbf678a50','branch':'local/formalizacion-r6-51-20261223','r6':{'total':1467,'historicas':136,'nuevas':1331,'e1_etapa1_formalizadas':51,'p_pendientes':1280},'#247':{'total':907,'antes_pendientes_pd':697,'e1_etapa2_formalizadas_preexistentes':8,'residuo_pd':689},'interseccion_activa_r6p_con_247pd_residual':len(overlap),'cola_pendiente_combinada':1969,'piloto':{'historico_filas':326,'filas_formales_nuevas':51,'propuesto_filas':377,'i_historicas_conservadas':sum(x['etapa2']=='I' for x in original),'i_propuestas_sin_cambio':sum(x['etapa2']=='I' for x in pilot_new)},'prioridades':{'total':20,'comparadores_contextuales_p':5,'impedimentos_sin_reintento':2,'consulta_dirigida_autorizada_realizada':len(qdec),'consulta_dirigida_http200':sum(x.get('http')=='200' for x in qdec),'consulta_dirigida_resumen_presente':sum(x.get('resumen_presente')=='sí' for x in qdec),'consulta_dirigida_sin_resumen':sum(x.get('resumen_presente')=='no' for x in qdec),'consulta_dirigida_decisiones_p':sum(x.get('decision_e05')=='P' for x in qdec)},'consultas_nuevas':13 if qdec else 0,'pr_nuevo':False,'fase1_cerrada':False}
    (PKG/'resumen.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(summary,ensure_ascii=False,indent=2))
if __name__=='__main__': main()
