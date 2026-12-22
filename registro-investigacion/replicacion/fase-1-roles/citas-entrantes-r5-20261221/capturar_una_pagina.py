#!/usr/bin/env python3
"""Captura una página OpenAlex cites; cursores siguientes solo en estado local privado."""
from __future__ import annotations
import argparse, hashlib, json, os
from datetime import datetime
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

ROOT=Path(__file__).resolve().parent
DATA=ROOT/'datos'
STATE=ROOT/'.cursor_state'
SEEDS=['W1577370705','W2213201536','W2019546779','W2130485792','W2171475148','W4387492937','W4400020954','W4385073874','W4311858218','W4405376743','W7140189198','W4319881075','W3199651620','W2145906432','W2160536524']
SELECT='id,doi,title,publication_year,authorships'
def now(): return datetime.now(ZoneInfo('America/Mexico_City')).isoformat(timespec='seconds')
def main():
    ap=argparse.ArgumentParser(); ap.add_argument('seed_id',choices=SEEDS); ap.add_argument('--continue',dest='cont',action='store_true'); args=ap.parse_args()
    key=os.environ.get('OPENALEX_API_KEY')
    if not key: raise SystemExit('OPENALEX_API_KEY ausente; ninguna solicitud ejecutada.')
    DATA.mkdir(parents=True,exist_ok=True); state=STATE/f'{args.seed_id}.json'
    if args.cont:
        if not state.exists(): raise SystemExit('Sin cursor de continuación para este ID.')
        tmp=json.loads(state.read_text()); cursor=tmp['cursor']; page=tmp['page']; cursor_label='[cursor opaco redactado]'
    else:
        if state.exists(): raise SystemExit('Continuación pendiente; usar --continue.')
        cursor='*'; page=1; cursor_label='*'
    target=DATA/f'{args.seed_id}-p{page}.json'
    if target.exists(): raise SystemExit(f'Ya existe {target.name}; no se sobrescribe ni consulta.')
    params={'filter':f'cites:{args.seed_id},to_publication_date:2026-12-12','per_page':'100','cursor':cursor,'select':SELECT}
    safe={**params,'cursor':cursor_label}
    start=now(); req=Request('https://api.openalex.org/works?'+urlencode(params),headers={'Authorization':f'Bearer {key}','Accept':'application/json'})
    status=0; response=None; error=None
    try:
        with urlopen(req,timeout=60) as resp: status=resp.status; response=json.loads(resp.read())
    except HTTPError as exc: status=exc.code; error=f'HTTP {exc.code}; cuerpo y cabeceras no conservados.'
    except (URLError,TimeoutError) as exc: error=f'Error de conexión: {type(exc).__name__}; cabeceras no conservadas.'
    end=now(); out={'seed_id':args.seed_id,'http_status':status,'request_started_cdmx':start,'request_completed_cdmx':end,'request_url_without_credentials':'https://api.openalex.org/works?'+urlencode(safe),'filter':params['filter'],'per_page':100,'page':page,'fields':['id','doi','title','publication_year','authorships.author.display_name'],'error':error}
    if response is not None:
        rows=[{'citing_openalex_id':(x.get('id') or '').rsplit('/',1)[-1],'doi':x.get('doi') or '', 'title':x.get('title') or '', 'publication_year':x.get('publication_year'),'authors':[(a.get('author') or {}).get('display_name','') for a in (x.get('authorships') or [])]} for x in response.get('results',[])]
        meta=response.get('meta') or {}; safe_body=json.dumps({'meta':{'count':meta.get('count')},'results':rows},ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
        has=bool(meta.get('next_cursor')); out.update({'declared_total':meta.get('count'),'returned_rows':len(rows),'has_more':has,'sanitized_page_sha256':hashlib.sha256(safe_body).hexdigest(),'results':rows})
        if status==200 and has:
            STATE.mkdir(parents=True,exist_ok=True); state.write_text(json.dumps({'cursor':meta['next_cursor'],'page':page+1})); state.chmod(0o600)
        elif state.exists():
            state.unlink()
            if not any(STATE.iterdir()): STATE.rmdir()
    target.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
    print(f'{args.seed_id} p{page}: HTTP {status or "sin respuesta"}; filas {out.get("returned_rows",0)}; continuación {"sí" if out.get("has_more") else "no"}; recibo saneado guardado.')
    return 0 if status==200 else 2
if __name__=='__main__': raise SystemExit(main())
