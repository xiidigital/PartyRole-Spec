#!/usr/bin/env python3
"""Comprueba la adenda RQ del corte #394 exclusivamente con metadatos archivados."""
import argparse,csv,json,hashlib,collections
from pathlib import Path

def check(c,msg):
    if not c: raise ValueError(msg)
def rows(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def line(rs,n):return rs[int(n)-2]
def digest(data):return hashlib.sha256(data).hexdigest()
def gitblob(data):return hashlib.sha1(('blob '+str(len(data))).encode()+bytes([0])+data).hexdigest()
def locate(base,trace):
    f,n=trace.rsplit(' · registro ',1);return line(rows(base/f),n)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--base',type=Path,required=True,help='Checkout/árbol de metadatos congelado en #394');ap.add_argument('--censo',type=Path,help='Opcional: censo-278.csv derivado del mismo corte');a=ap.parse_args();d=Path(__file__).resolve().parent;m=json.loads((d/'manifest.json').read_text());
    for ent in m['inputs']:
        data=(a.base/ent['path']).read_bytes();check(len(data)==ent['bytes'] and digest(data)==ent['sha256'] and gitblob(data)==ent['blob'],'Insumo divergente: '+ent['path'])
    pi=rows(a.base/'registro-investigacion/piloto.csv');ca=rows(a.base/'02-bibliografia/fuentes.csv');old=rows(a.base/'registro-investigacion/replicacion/fase-1-roles/e05-censo-recibos-220-20261226/recibos-220.csv');current={r['id'] for r in pi if r['etapa2']=='I'};prior={r['identidad_piloto'] for r in old};check(len(current)==278 and len(prior)==220 and prior<=current,'Universo I/censo inconsistente')
    qpath=d/'conjuntos218.json';check(digest(qpath.read_bytes())==m['conjuntos_historicos']['sha256'],'Conjuntos históricos alterados');q=json.loads(qpath.read_text());expected={'a7':7,'a52':52,'a139':139,'a20':20};check({k:len(v) for k,v in q.items()}==expected,'Recuento conjuntos históricos');prior_index=set(k for v in q.values() for k in v);check(len(prior_index)==218 and prior_index<=prior,'Solapamiento o fuera del censo 220')
    ix=rows(d/'indice-rq-adenda60.csv');ids={r['identidad'] for r in ix};delta={r['identidad'] for r in ix if r['capa_adenda']=='DELTA_POST380'};brecha={r['identidad'] for r in ix if r['capa_adenda']=='BRECHA_PRE380'};check(len(ix)==len(ids)==60,'Cardinalidad de adenda');check(delta==current-prior and len(delta)==58,'Delta no exacto');check(brecha==prior-prior_index and len(brecha)==2,'Brecha no exacta');check(prior_index.isdisjoint(ids) and prior_index|ids==current,'Unión 278 no exacta')
    ev=json.loads((a.base/'registro-investigacion/replicacion/fase-1-roles/e05-cinco-capitulos-fort-20261226/evidencias.json').read_text()); evx={r['id']:r for r in ev['originales']};art=json.loads((a.base/'registro-investigacion/replicacion/fase-1-roles/e05-once-gestiones65-20261226/fuentes-textuales.json').read_text())['artefacto_existente'];
    for r in ix:
        p=line(pi,r['registro_piloto394']);check(p['id']==r['identidad'] and p['etapa2']=='I' and p==locate(a.base,r['localizador_dictamen']),'Fila/adenda piloto: '+r['identidad']); c=line(ca,r['registro_catalogo394']);check(c['id']==r['fuente_catalogo'],'Catálogo: '+r['identidad']);rq=r['RQ_explicita'];check(bool(rq) and all(x in ('RQ-01','RQ-02','RQ-03','RQ-04','RQ-05','RQ-06') for x in rq.split(';')),'RQ inválida')
        if r['tipo_enlace'].startswith('ALTA_'):
            check(r['fuente_RQ']=='CATALOGO394' and c['related_rq']==rq and c==locate(a.base,r['localizador_alta_catalogo']),'Correspondencia alta catálogo/RQ: '+r['identidad'])
        elif r['fuente_RQ']=='DICTAMEN394_JSON_EXPLICITO':
            e=evx[r['identidad']];check(e['rq']==rq and e['existing'] is True and e['src']==r['fuente_catalogo'] and not r['localizador_alta_catalogo'],'Capítulo fuente existente: '+r['identidad'])
        elif r['fuente_RQ']=='CATALOGO394_EXISTENTE_SIN_RQ_NUEVA':
            check(art['identidad']==r['identidad'] and art['fuente']==r['fuente_catalogo'] and c['related_rq']==rq and not r['localizador_alta_catalogo'],'Artefacto existente gUFO')
        else: raise ValueError('Fuente RQ no acreditada: '+r['identidad'])
        check(r['estado_cientifico']=='I' and r['estado_recibo_censo'] in ('SIN_RECIBO_ACREDITADO','SIN_W_EXACTO'),'No transferir recibos')
    receipt='No comprobado contra archivo censo278 derivado; reglas de no transferencia verificadas'
    if a.censo:
        check(digest(a.censo.read_bytes())==m['receipt_source_sha256'],'Censo derivado alterado');census={r['identidad']:r for r in rows(a.censo)};check(set(census)==current,'Censo derivado universo distinto')
        for r in ix:
            s=census[r['identidad']];check(s['estado']==r['estado_recibo_censo'] and s['W_indice_controlado']==r['W_controlado'] and s['W_relacionado_no_transferible']==r['W_relacionado_no_transferible'],'Recibo/vínculo: '+r['identidad'])
        receipt='Censo derivado 278 contrastado: ninguna transferencia'
    result={'commit':m['commit'],'insumos_git_verificados':len(m['inputs']),'I_globales_piloto':len(current),'I_censo_380':len(prior),'conjuntos_historicos':expected,'union_historica_sin_RQ_individual':len(prior_index),'brecha_pre380':len(brecha),'delta_post380':len(delta),'filas_adenda':len(ix),'union_total':len(prior_index|ids),'tipos_enlace':dict(collections.Counter(r['tipo_enlace'] for r in ix)),'fuente_RQ':dict(collections.Counter(r['fuente_RQ'] for r in ix)),'recibos':receipt,'resultado':'OK'};print(json.dumps(result,ensure_ascii=False,sort_keys=True,indent=2))
if __name__=='__main__':main()
