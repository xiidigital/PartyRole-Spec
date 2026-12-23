#!/usr/bin/env python3
"""Build an offline, bounded metadata-query inventory. This script never calls a provider."""
from __future__ import annotations
import argparse, csv, hashlib, json, re, sys
from pathlib import Path

PKG = Path(__file__).resolve().parent
ROOT = PKG.parents[0]
REPO = PKG.parents[4]
R6 = ROOT / 'cribado-r6-local-20261222' / 'cribado-1467.csv'
ADJ = ROOT / 'consolidado-907-propuestas-20261222' / 'adjudicacion-final.csv'
FORM8 = ROOT / 'salientes-43-nuevas-20261222' / 'formalizacion-8-e1.csv'
Q13 = ROOT / 'formalizacion-r6-51-e1-etapa1-20261223' / 'consultas-dirigidas-openalex-13-20261223' / 'dictamenes-e05-13.csv'
NO_RETRY = ROOT / 'formalizacion-r6-51-e1-etapa1-20261223' / 'impedimentos-sin-reintento-2.csv'
SUMMARY = PKG / 'entradas' / 'resumenes-json-exactos.csv'


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as f: return list(csv.DictReader(f))

def write_csv(path, rows, fields):
    with path.open('w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction='ignore', lineterminator='\n')
        w.writeheader(); w.writerows(rows)

def norm_doi(s):
    s = (s or '').strip().lower()
    s = re.sub(r'^https?://(?:dx\.)?doi\.org/', '', s)
    return s.rstrip('/')

def oa_id(s):
    m = re.search(r'(?<![A-Za-z0-9])(W\d+)(?!\d)', s or '')
    return m.group(1) if m else ''

def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024), b''): h.update(b)
    return h.hexdigest()

def summary_recorded(level):
    """Conservative positive signal for a summary/passage already evaluated in #247."""
    level = level or ''
    if not re.search(r'abstract|resumen|summary', level, re.I): return False
    if re.search(r'sin\s+(?:abstract|resumen)|resumen\s+no\s+recuperad[oa]|no\s+(?:se\s+)?recuperad[oa].{0,24}(?:abstract|resumen)', level, re.I): return False
    return True

def source_hashes():
    paths = [R6, ADJ, FORM8, Q13, NO_RETRY, SUMMARY]
    return {str(p.relative_to(REPO)) if REPO in p.parents else 'entradas/' + p.name: sha(p) for p in paths}

def build():
    r6, adj, f8, q13, blockers, summaries = map(read, [R6, ADJ, FORM8, Q13, NO_RETRY, SUMMARY])
    qmap = {oa_id(r['id_openalex']): r for r in q13}
    assert len(qmap) == 13 and all(qmap.values())
    formal_groups = {r['grupo'] for r in f8}
    blocked_by_group = {r['grupo_o_id']: r for r in blockers}
    blocked_groups = set(blocked_by_group)
    sids = {oa_id(r.get('id_proveedor', '')) for r in summaries}; sids.discard('')
    sdoi = {norm_doi(r.get('doi', '')) for r in summaries}; sdoi.discard('')
    rows=[]
    for r in r6:
        if r['decision_propuesta'] != 'P_PENDIENTE': continue
        wid, doi = oa_id(r['id_openalex']), norm_doi(r['doi'])
        qr = qmap.get(wid)
        state = ('CONSULTADO_RESUMEN_EVALUADO' if qr and qr['resumen_presente'] == 'sí' else
                 'CONSULTADO_SIN_RESUMEN' if qr else 'CONSULTA_EXACTA_PENDIENTE')
        route = '' if qr else 'OPENALEX_ID' if wid else 'DOI_EXACTO' if doi else 'NO_LOCALIZADOR'
        rows.append(dict(cohorte='R6', identidad=r['id_openalex'], id_grupo='', id_openalex=wid, doi=doi,
            titulo=r['titulo'], decision_actual='P', decision_origen=r['decision_propuesta'],
            categoria=state, evidencia_resumen='si' if qr and qr['resumen_presente']=='sí' else 'no',
            consulta_previa='si' if qr else 'no', impedimento_sin_reintento='no', ruta_consulta=route,
            tipo_impedimento='',
            clave_consulta=('oa:'+wid if route=='OPENALEX_ID' else 'doi:'+doi if route=='DOI_EXACTO' else ''),
            fuente_fila=f"cribado-1467.csv:{r['linea_fisica_cruce']}", localizador=r.get('referencias_fuente',''),
            nota='R6 ya examinada por título; no se repite cribado. Resumen solo si respuesta exacta de las 13 consultas.' if qr else 'Pendiente de una única consulta exacta, si se autoriza.'))
    for r in adj:
        decision = r['decision_final'] or r['decision_propuesta']
        if decision not in ('P','D') or r['grupo'] in formal_groups: continue
        # Only current pending P/D is part of the 689 denominator.
        wid, doi = oa_id(r['id_proveedor']), norm_doi(r['doi'])
        if decision == 'D': state='D_PRESERVADO_NO_CONSULTAR'
        elif r['grupo'] in blocked_groups: state='BLOQUEO_SIN_REINTENTO'
        elif wid in sids or (doi and doi in sdoi): state='RESUMEN_EXACTO_YA_EVALUADO'
        elif summary_recorded(r.get('nivel_evidencia')): state='RESUMEN_PASAJE_YA_REGISTRADO'
        else: state='CONSULTA_EXACTA_PENDIENTE'
        route = 'OPENALEX_ID' if state=='CONSULTA_EXACTA_PENDIENTE' and wid else 'DOI_EXACTO' if state=='CONSULTA_EXACTA_PENDIENTE' and doi else ''
        rows.append(dict(cohorte='#247', identidad=r['grupo'], id_grupo=r['grupo'], id_openalex=wid, doi=doi,
            titulo=r['titulo'], decision_actual=decision, decision_origen=decision,
            categoria=state, evidencia_resumen='si' if state in ('RESUMEN_EXACTO_YA_EVALUADO','RESUMEN_PASAJE_YA_REGISTRADO') else 'no',
            consulta_previa='si' if state in ('RESUMEN_EXACTO_YA_EVALUADO','RESUMEN_PASAJE_YA_REGISTRADO','BLOQUEO_SIN_REINTENTO') else 'no',
            impedimento_sin_reintento='si' if state=='BLOQUEO_SIN_REINTENTO' else 'no', ruta_consulta=route,
            tipo_impedimento=('GET_403_NO_REINTENTAR' if r['grupo'] in blocked_by_group and '403' in blocked_by_group[r['grupo']]['evidencia_que_falta'] else 'FECHA_PUBLICACION_PENDIENTE' if r['grupo'] in blocked_by_group else ''),
            clave_consulta=('oa:'+wid if route=='OPENALEX_ID' else 'doi:'+doi if route=='DOI_EXACTO' else ''),
            fuente_fila=f"adjudicacion-final.csv:{r['grupo']}", localizador=r.get('fuente_localizador',''),
            nota='Resumen exacto presente en tabla de resúmenes ya evaluados.' if state=='RESUMEN_EXACTO_YA_EVALUADO' else
                 'Resumen/pasaje ya evaluado según nivel de evidencia versionado; no repetir consulta.' if state=='RESUMEN_PASAJE_YA_REGISTRADO' else
                 'Impedimento explícito: no reintentar ni inferir.' if state=='BLOQUEO_SIN_REINTENTO' else
                 'Decisión D preservada; no reabrir en este lote.' if decision=='D' else
                 'Pendiente de una única consulta exacta, si se autoriza.'))
    # No title joins; overlapping exact IDs/DOIs are rejected and reported, never silently collapsed.
    keys=[]
    for r in rows:
        for k in (('id:'+r['id_openalex']) if r['id_openalex'] else '', ('doi:'+r['doi']) if r['doi'] else ''):
            if k: keys.append((k,r['cohorte'],r['identidad']))
    by= {}
    for k,c,i in keys: by.setdefault(k,[]).append((c,i))
    overlaps={k:v for k,v in by.items() if len({x[0] for x in v})>1}
    if overlaps: raise SystemExit('Exact cross-cohort overlap requires reconciliation: '+repr(overlaps))
    fields=list(rows[0])
    write_csv(PKG/'inventario-pd-1969.csv', rows, fields)
    pending=[r for r in rows if r['categoria']=='CONSULTA_EXACTA_PENDIENTE']
    pending.sort(key=lambda r:(r['clave_consulta'], r['cohorte'], r['identidad']))
    for ix,r in enumerate(pending,1): r['lote']=f'L{(ix-1)//100+1:02d}'
    write_csv(PKG/'consultas-planificadas-si-autorizacion.csv', pending, fields+['lote'])
    batches=[]
    for i in range(0,len(pending),100):
        group=pending[i:i+100]
        batches.append(dict(lote=group[0]['lote'], orden=len(batches)+1, solicitudes=len(group),
            openalex_id=sum(x['ruta_consulta']=='OPENALEX_ID' for x in group), doi_exacto=sum(x['ruta_consulta']=='DOI_EXACTO' for x in group),
            primera_clave=group[0]['clave_consulta'], ultima_clave=group[-1]['clave_consulta']))
    write_csv(PKG/'lotes-disjuntos.csv', batches, list(batches[0]))
    counts={k:sum(r['categoria']==k for r in rows) for k in sorted({r['categoria'] for r in rows})}
    manifest=dict(version=1, modo='OFFLINE_PLAN_ONLY_NO_API', saldo_antes=1969,
        cohorts={'r6_p':1280, 'pr247_pending_p':648, 'pr247_d_preservado':41},
        filas_inventario=len(rows), categorias=counts, solicitudes_planificadas=len(pending),
        rutas=dict(openalex_id=sum(r['ruta_consulta']=='OPENALEX_ID' for r in pending),doi_exacto=sum(r['ruta_consulta']=='DOI_EXACTO' for r in pending)),
        lote_max=100, numero_lotes=len(batches), lote_tamanos=[b['solicitudes'] for b in batches],
        impedimentos=dict(get_403_no_reintentar=sum(r['tipo_impedimento']=='GET_403_NO_REINTENTAR' for r in rows),fecha_publicacion_pendiente=sum(r['tipo_impedimento']=='FECHA_PUBLICACION_PENDIENTE' for r in rows)),
        balance_pendiente_antes_253=1969, balance_pendiente_prospectivo_dos_i_253=1967,
        nota_253='No se descuentan propuestas nuevas del inventario congelado; ambas filas conocidas de las 13 consultas quedan ya excluidas como consultadas. Reconciliar por ID cuando #253 se integre.',
        source_sha256=source_hashes())
    (PKG/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    return manifest

def verify():
    rows=read(PKG/'inventario-pd-1969.csv'); plan=read(PKG/'consultas-planificadas-si-autorizacion.csv'); batches=read(PKG/'lotes-disjuntos.csv'); m=json.loads((PKG/'manifest.json').read_text())
    assert len(rows)==1969 and len([r for r in rows if r['cohorte']=='R6'])==1280
    assert sum(r['cohorte']=='#247' and r['decision_actual']=='P' for r in rows)==648
    assert sum(r['cohorte']=='#247' and r['decision_actual']=='D' for r in rows)==41
    assert len({r['identidad'] for r in rows if r['cohorte']=='R6'})==1280
    assert len({r['identidad'] for r in rows if r['cohorte']=='#247'})==689
    assert sum(r['categoria']=='CONSULTADO_RESUMEN_EVALUADO' for r in rows)==7
    assert sum(r['categoria']=='CONSULTADO_SIN_RESUMEN' for r in rows)==6
    assert sum(r['categoria']=='RESUMEN_EXACTO_YA_EVALUADO' for r in rows)==24
    assert sum(r['categoria']=='RESUMEN_PASAJE_YA_REGISTRADO' for r in rows)==181
    assert sum(r['categoria']=='BLOQUEO_SIN_REINTENTO' for r in rows)==2
    assert sum(r['tipo_impedimento']=='GET_403_NO_REINTENTAR' for r in rows)==1
    assert sum(r['tipo_impedimento']=='FECHA_PUBLICACION_PENDIENTE' for r in rows)==1
    assert sum(r['categoria']=='D_PRESERVADO_NO_CONSULTAR' for r in rows)==41
    assert len(plan)==1708
    assert sum(r['cohorte']=='R6' for r in plan)==1267
    assert sum(r['cohorte']=='#247' for r in plan)==441
    keys=[r['clave_consulta'] for r in plan]
    assert all(keys) and len(keys)==len(set(keys)), 'duplicate/missing request keys'
    assert_identity_binding(plan, rows)
    assert all(r['categoria']=='CONSULTA_EXACTA_PENDIENTE' for r in plan)
    assert len(batches)==18 and [int(x['solicitudes']) for x in batches]==[100]*17+[8]
    assert all(int(x['solicitudes'])<=100 for x in batches)
    assert sum(int(x['openalex_id'])+int(x['doi_exacto']) for x in batches)==1708
    assert sum(r['lote']=='L18' for r in plan)==8
    assert len({r['clave_consulta'] for r in plan if r['lote']=='L18'})==8
    assert m['solicitudes_planificadas']==1708 and m['categorias']=={k:sum(r['categoria']==k for r in rows) for k in sorted({r['categoria'] for r in rows})}
    assert source_hashes()==m['source_sha256'], 'source input changed'
    # Negative controls: route substitution, duplication, omission, and abstract -> decision.
    def expect_bad(test,fn):
        try: fn()
        except AssertionError: return
        raise AssertionError('negative control did not fail: '+test)
    altered=[dict(x) for x in plan]; altered[0]['clave_consulta']='oa:W0000000000'
    expect_bad('identity substitution',lambda:assert_identity_binding(altered,rows))
    expect_bad('duplicate',lambda:assert_unique_keys(plan+[dict(plan[0])]))
    expect_bad('omission',lambda:assert_expected_count(plan[:-1],1708))
    altered_summary=[dict(x) for x in rows]
    altered_summary[next(i for i,x in enumerate(altered_summary) if x['categoria']=='RESUMEN_EXACTO_YA_EVALUADO')]['decision_actual']='I'
    expect_bad('summary alone cannot adjudicate',lambda:assert_summary_not_decision(altered_summary))
    return {'ok':True,'inventory':len(rows),'planned':len(plan),'batches':len(batches),'batch_sizes':[int(x['solicitudes']) for x in batches], 'categories':m['categorias']}

def assert_identity_binding(plan,inventory):
    source={(r['cohorte'],r['identidad']):r for r in inventory}
    for p in plan:
        r=source[(p['cohorte'],p['identidad'])]
        expected=('oa:'+r['id_openalex']) if r['id_openalex'] else ('doi:'+r['doi'])
        assert p['clave_consulta']==expected

def assert_unique_keys(rows):
    k=[r['clave_consulta'] for r in rows]; assert len(k)==len(set(k)) and all(k)

def assert_expected_count(rows,n): assert len(rows)==n

def assert_summary_not_decision(rows):
    assert all(r['decision_actual']=='P' for r in rows if r['categoria']=='RESUMEN_EXACTO_YA_EVALUADO')

if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('command',choices=['build','verify'])
    args=ap.parse_args()
    if args.command=='build': print(json.dumps(build(),ensure_ascii=False,indent=2))
    else: print(json.dumps(verify(),ensure_ascii=False,indent=2))
