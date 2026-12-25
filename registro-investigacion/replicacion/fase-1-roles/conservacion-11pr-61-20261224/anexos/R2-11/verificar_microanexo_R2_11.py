#!/usr/bin/env python3
"""Verificador sin red del microanexo R2. Sólo valida consistencia/procedencia y el corte del piloto; no adjudica."""
import argparse,csv,hashlib,io,json,unicodedata,re
from pathlib import Path
def blob(b):return hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()
def doi(x):
    x=(x or "").strip().lower()
    return re.sub(r'^(?:https?://(?:dx\.)?doi\.org/|doi:)','',x).strip()
def w(x):return re.sub(r'^https?://openalex\.org/','',(x or '').strip(),flags=re.I).upper()
def title(x):return " ".join(unicodedata.normalize("NFKC",x or "").casefold().split())
def csv_rows(root,path,sha):
    b=(root/path).read_bytes()
    assert blob(b)==sha,f"Blob Git discrepante: {path}"
    return list(csv.DictReader(io.StringIO(b.decode("utf-8-sig"),newline="")))
def verificar(m,root):
    rows=m['registros']; c=m['conteos']
    assert len(rows)==11 and len({r['w'] for r in rows})==11 and len({r['ordinal_r2'] for r in rows})==11
    assert sorted(r['ordinal_r2'] for r in rows)==[50,58,91,92,93,96,109,236,256,284,369]
    nonempty=[doi(r['doi']) for r in rows if r['doi']]
    assert len(nonempty)==len(set(nonempty))==8 and sum(r['doi'] is None for r in rows)==3
    cache={}; matches=0
    for r in rows:
        s=r['origen']; path=s['archivo']; key=(path,s['blob_git'])
        if key not in cache: cache[key]=csv_rows(root,path,s['blob_git'])
        found=[x for x in cache[key] if int(x['canonical_ordinal'])==r['ordinal_r2']]
        assert len(found)==1,f"Ordinal no unívoco: {r['ordinal_r2']}"
        x=found[0]
        assert w(x['openalex_id'])==r['w'] and doi(x['doi'])==doi(r['doi']) and x['title']==r['titulo'] and int(x['year'])==r['anio']
        assert x['seed_src']==s['semilla_src'] and w(x['seed_openalex_id'])==s['semilla_w'] and int(x['source_page'])==s['pagina'] and int(x['source_position'])==s['posicion'] and x['decision_stage1']==s['etapa1_historica']
        assert r['estado_nuevo_propuesto']=="P_NO_ADJUDICADO" and not any(r[k] for k in ['cambia_estado_historico','decision_formal','solicitud_texto','cierre_administrativo'])
        matches+=1
    resolved=[r for r in rows if r['revision']['modalidad']=='singleton_publico_exacto']
    old=[r for r in rows if r['revision']['modalidad']=='reevaluacion_evidencia_archivada']
    assert len(resolved)==6 and len(old)==5
    assert all(r['revision']['http']==200 and r['revision']['identidad_w_doi_titulo_anio_exacta'] for r in resolved)
    assert sum(r['revision']['abstract_indexado'] for r in resolved)==2
    assert sum(r['revision']['nueva_ficha_primaria'] for r in resolved)==2
    assert all(r['revision']['http_ficha']==200 and r['revision']['indice_contiguo'] for r in resolved if r['revision']['nueva_ficha_primaria'])
    assert all(not r['revision']['nueva_consulta'] and not r['revision']['ratifica_E1'] for r in old)
    assert sum(r['origen']['etapa1_historica']=='E1' for r in rows)==3
    assert sum(r['origen']['etapa1_historica']=='P' and r['revision']['modalidad']=='reevaluacion_evidencia_archivada' for r in rows)==2
    assert c=={'identidades':11,'singleton_http200':6,'abstract_indexado':2,'abstract_nulo':4,'fichas_primarias_http200':2,'reevaluaciones_archivadas':5,'origen_etapa1_P':8,'origen_etapa1_E1':3,'propuestas_E1_de_revision_historica_no_ratificadas':2,'total_juicios_E1_historicos_no_ratificados':5,'P_conservadas':11,'I_nuevas':0,'E1_nuevas':0,'descarga_texto':0,'cierre_administrativo_texto':0,'doi_ausentes_historicos':3}
    docs={}
    for k,a in m['anclas'].items():
        docs[k]=csv_rows(root,a['path'],a['blob']);assert len(docs[k])==a['filas']
    assert m['anclas']['snapshot']['prefijo_universo']==377 and m['universo']['congelado']==2346
    for r in rows:
        k=r['w'];d=doi(r['doi']);t=title(r['titulo'])
        match_inv=[x for x in docs['inventario'] if w(x.get('id_openalex'))==k or w(x.get('identidad'))==k or d and doi(x.get('doi'))==d or title(x.get('titulo'))==t]
        match_fu=[x for x in docs['fuentes'] if d and doi(x.get('doi'))==d or title(x.get('title'))==t]
        ids={k,*[x['identidad'] for x in match_inv],*[x['id'] for x in match_fu]}
        match_pi=[x for x in docs['piloto'] if x['id'] in ids or d and doi(x['id'])==d]
        match_snap=[x for x in docs['snapshot'][:377] if x['id'] in ids or d and doi(x['id'])==d]
        assert not any([match_inv,match_fu,match_pi,match_snap]),f"Coincidencia requiere conciliación: {k}"
        assert r['fuera_universo_congelado_por_claves_exactas']
    return {'base_cruce':m['base_cruce'],'csv_fuente_verificados':len(cache),'identidades_exactas':matches,'anclas_verificadas':{k:a['blob'] for k,a in m['anclas'].items()},'coincidencias_con_anclas':0,'conteos':c,'resultado':'PASS','alcance_verificador':'Procedencia, consistencia de decisiones y anclas; no verifica el contenido íntegro de las publicaciones.'}
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--raiz',type=Path,required=True,help='Checkout o copia exacta de los archivos R2 y anclas fijados en la matriz, sin red.')
    p.add_argument('--matriz',type=Path,default=Path(__file__).with_name('microanexo-R2-11-20261224.json'))
    a=p.parse_args()
    print(json.dumps(verificar(json.loads(a.matriz.read_text()),a.raiz),ensure_ascii=False,indent=2))
