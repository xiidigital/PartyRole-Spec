#!/usr/bin/env python3
"""Una consulta OpenAlex por cada uno de los 13 IDs autorizados; sin reintentos."""
import csv, datetime as dt, hashlib, json, os, pathlib, time, urllib.error, urllib.parse, urllib.request
from zoneinfo import ZoneInfo
PKG=pathlib.Path(__file__).resolve().parent
OUT=PKG/'consultas-dirigidas-openalex-13-20261223'
IDS=['W137437123','W1498444112','W1496126757','W1485087672','W1554807277','W1564001577','W1574699459','W1594773397','W1597487941','W1677686081','W1711794216','W1502679004','W111219300']
FIELDS='id,doi,title,publication_date,authorships,abstract_inverted_index,type,primary_location,open_access,best_oa_location'
TZ=ZoneInfo('America/Mexico_City')
def now(): return dt.datetime.now(TZ).isoformat(timespec='seconds')
def abstract(index):
    if not index: return ''
    words={}
    for word,positions in index.items():
        for p in positions: words[int(p)]=word
    return ' '.join(words[i] for i in sorted(words))
def main():
    key=os.environ.get('OPENALEX_API_KEY')
    if not key: raise SystemExit('OPENALEX_API_KEY ausente; ninguna consulta ejecutada')
    if OUT.exists(): raise SystemExit('El directorio de resultados ya existe; no se reescribe ni se reconsulta')
    OUT.mkdir(parents=True)
    with (PKG/'consulta-dirigida-futura-13.csv').open(encoding='utf-8-sig',newline='') as f: expected={r['id_openalex']:r for r in csv.DictReader(f)}
    if set(IDS)!=set(expected): raise SystemExit('Los IDs exactos no coinciden con la lista local autorizada')
    events=[]; summary=[]
    for ident in IDS:
        start=now(); t0=time.monotonic(); base=f'https://api.openalex.org/works/{ident}?select={FIELDS}'
        query=urllib.parse.urlencode({'api_key':key})
        req=urllib.request.Request(base+'&'+query,headers={'User-Agent':'PartyRole-Spec E-05 exact-ID research/1.0','Accept':'application/json'})
        status=''; body=b''; error=''
        try:
            with urllib.request.urlopen(req,timeout=45) as res:
                status=str(res.status); body=res.read()
        except urllib.error.HTTPError as e:
            status=str(e.code); body=e.read(); error='HTTPError'
        except Exception as e:
            status='NETWORK_ERROR'; error=type(e).__name__+': '+str(e)
        finished=now(); elapsed=round(time.monotonic()-t0,3)
        path=OUT/(ident+'.json')
        if body: path.write_bytes(body)
        parsed={}
        if body:
            try: parsed=json.loads(body)
            except Exception as e: error=(error+'; ' if error else '')+'JSON_PARSE_'+type(e).__name__
        returned_id=parsed.get('id','') if isinstance(parsed,dict) else ''
        returned_doi=parsed.get('doi','') if isinstance(parsed,dict) else ''
        title=parsed.get('title','') if isinstance(parsed,dict) else ''
        abst=abstract(parsed.get('abstract_inverted_index') or {}) if isinstance(parsed,dict) else ''
        summary.append({'id_solicitado':ident,'id_openalex_respuesta':returned_id,'doi_respuesta':returned_doi,'titulo_respuesta':title,'fecha_publicacion':parsed.get('publication_date','') if isinstance(parsed,dict) else '', 'tipo':parsed.get('type','') if isinstance(parsed,dict) else '', 'http':status,'resumen_presente':'sí' if abst else 'no','resumen':abst,'sha256_resumen_utf8':hashlib.sha256(abst.encode('utf-8')).hexdigest() if abst else '', 'archivo_json':path.name if body else '', 'sha256_respuesta':hashlib.sha256(body).hexdigest() if body else '', 'inicio_cdmx':start,'fin_cdmx':finished,'segundos':elapsed,'error':error,'doi_esperado':expected[ident].get('doi',''),'titulo_capturado':expected[ident].get('titulo','')})
        events.append({'id_solicitado':ident,'method':'GET','endpoint_sin_clave':base,'http':status,'inicio_cdmx':start,'fin_cdmx':finished,'segundos':elapsed,'intentos':1,'reintentos':0,'archivo_json':path.name if body else '', 'sha256_respuesta':hashlib.sha256(body).hexdigest() if body else '', 'error':error})
    fields=list(summary[0])
    with (OUT/'resultados-13.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerows(summary)
    with (OUT/'consultas-13.jsonl').open('w',encoding='utf-8') as f:
        for e in events:f.write(json.dumps(e,ensure_ascii=False,separators=(',',':'))+'\n')
    meta={'fecha_corte_cdmx':now(),'ids_autorizados':IDS,'cantidad_consultas':len(events),'intentos_por_id':1,'reintentos':0,'api_key_presente':True,'api_key_valor_almacenado':False,'select':FIELDS,'endpoint_base':'https://api.openalex.org/works/{OpenAlex_ID}','query_key_redacted':'api_key=[REDACTED]','datos_sin_reconstruir':'respuesta HTTP cruda por ID en JSON; sha256 registrado en consultas-13.jsonl','regla':'solo IDs exactos; no búsquedas temáticas ni citas'}
    (OUT/'manifest.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(f"Consultas exactas completadas: {len(events)}; HTTP200={sum(x['http']=='200' for x in events)}; respuestas con resumen={sum(x['resumen_presente']=='sí' for x in summary)}; sin reintentos.")
    for x in summary: print(f"{x['id_solicitado']} {x['http']} {x['id_openalex_respuesta']} {x['doi_respuesta']} abstract={'sí' if x['resumen_presente']=='sí' else 'no'}")
if __name__=='__main__': main()
