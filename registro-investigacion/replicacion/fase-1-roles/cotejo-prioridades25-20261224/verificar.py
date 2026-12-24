#!/usr/bin/env python3
"""Verificación de conciliación preliminar de 25 prioridades; sólo lectura."""
import argparse,collections,copy,hashlib,json,pathlib,re
def req(x,m): 
    if not x: raise ValueError(m)
def canon(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
def sha(x):return hashlib.sha256(canon(x)).hexdigest()
def doi(x):return (x or '').lower().removeprefix('https://doi.org/').removeprefix('http://doi.org/')
def verify(m,s,ronda=None):
    req(m['manifest_plan_sha256']=='35a59236f42d9d4d492e29779927f6a57e13632dbcde971342646dfcf091a8fa' and sha(s)=='3d5998c7432ad43858ab9f5d572af7ae6d04a07fdc2c63d647886be5d3789e5e','alcance independiente congelado')
    rows=m['rows']; keys=('posicion','grupo','w','doi_esperado','origenes')
    req([{k:x[k] for k in keys} for x in rows]==s,'25 prioridades exactas y orígenes')
    req(len(rows)==25==len({x['w'] for x in rows})==len({x['doi_esperado'] for x in rows}),'identidades únicas')
    req(sum(len(x['origenes']) for x in rows)==28,'28 incidencias, no duplicar W')
    req(collections.Counter(x['http'] for x in rows)=={200:24,None:1},'24 HTTP 200 y uno no verificable')
    st=collections.Counter(x['estado_indice_resumen'] for x in rows)
    req(st=={'PRESENTE':17,'NULO':7,'NO_VERIFICABLE':1},'estado de índice')
    req(all(x['estado_cientifico']=='P_PRELIMINAR_NO_ADJUDICADO' for x in rows) and m['decisiones_nuevas']=={'I':0,'E1':0,'E2':0},'sin dictamen')
    req(m['prioridades']+m['resto_diferido']==m['universo_candidatos_provisional']==499,'cola diferida')
    for x in rows:
        if x['http']==200:
            req(x['doi_respuesta_confirmado']==x['doi_esperado'] and x['fecha_publicacion_respuesta'] and x['fecha_publicacion_respuesta']<=m['corte'],'identidad/fecha respuesta')
        else:
            req(x['w']=='W7119525918' and x['doi_respuesta_confirmado'] is None and x['fecha_publicacion_respuesta'] is None and x['estado_indice_resumen']=='NO_VERIFICABLE','fallo no inventar metadato')
        if ronda:
            for o in x['origenes']:
                p=ronda/o['archivo'];b=p.read_bytes();j=json.loads(b)
                if o['grupo']=='G1':j={'meta':{'count':j['declared_total']},'results':j['results']}
                elif o['grupo']=='G3':j=j['data']
                req(sha(j)==o['sha256_canonico'],'huella de página bibliográfica archivada')
                y=j['results'][o['ordinal']-1]
                req((y.get('id') or y.get('citing_openalex_id')).split('/')[-1]==x['w'] and doi(y.get('doi'))==x['doi_esperado'] and y.get('title')==x['titulo'],'origen bibliográfico exacto')
    admin=m['gestiones_texto_administrativas'];req(len(admin)==6==len({a['w'] for a in admin}),'seis gestiones separadas')
    req({a['w'] for a in admin}=={x['w'] for x in rows if x['gestion_textual']=='CIERRE_ADMIN_SEPARADO_PROPUESTO'},'gestiones enlazadas')
    req(all(a['estado_cientifico']=='P_PRELIMINAR_NO_ADJUDICADO' and a['reintentos']==a['alternativas']==0 and not a['texto_recuperado'] for a in admin),'cierre administrativo no científico')
    req(not re.search(r'/(?:agent_notes|work'+'space|home/agent)/',json.dumps(m,ensure_ascii=False)),'sin rutas privadas')
    return {'prioridades':25,'origenes':28,'http200':24,'indice_presente':17,'indice_nulo':7,'no_verificable':1,'P':25,'I':0,'E1':0,'E2':0,'cierres_admin_propuestos':6,'origenes_raw_verificados':ronda is not None}
def negatives(m,s):
    out=[]
    for label,mut in [('W_alterno',lambda x:x['rows'][0].update(w='W0')),('promover_P',lambda x:x['rows'][0].update(estado_cientifico='I')),('inventar_DOI_fallo',lambda x:x['rows'][20].update(doi_respuesta_confirmado=x['rows'][20]['doi_esperado'])),('cierre_texto_como_E2',lambda x:x['gestiones_texto_administrativas'][0].update(estado_cientifico='E2'))]:
        bad=copy.deepcopy(m);mut(bad)
        try:verify(bad,s)
        except ValueError:out.append(label)
        else:raise ValueError('negativo no rechazado: '+label)
    return out
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--matriz',type=pathlib.Path,required=True);p.add_argument('--alcance',type=pathlib.Path,required=True);p.add_argument('--ronda',type=pathlib.Path,required=True);a=p.parse_args()
    m=json.loads(a.matriz.read_text());s=json.loads(a.alcance.read_text());out=verify(m,s,a.ronda);out['negativos']=negatives(m,s);print(json.dumps(out,ensure_ascii=False,sort_keys=True,indent=2))
