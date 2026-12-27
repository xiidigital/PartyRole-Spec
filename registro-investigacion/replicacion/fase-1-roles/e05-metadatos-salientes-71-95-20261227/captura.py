"""Único canal autorizado. No guardar autorización, identificador de cuenta ni mensajes libres."""
import datetime
import hashlib
import json
import os
import re
import urllib.error
import urllib.request
from pathlib import Path

D = Path(__file__).resolve().parent
API = 'https://api.openalex.org'
def ahora():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def huella(b):
    return hashlib.sha256(b).hexdigest()

class SinRedireccion(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None

def obtener(ruta):
    assert ruta == '/rate-limit' or ruta in permitidas
    clave = os.environ['OPENALEX_API_KEY']
    assert clave
    req = urllib.request.Request(API + ruta, headers={
        'Authorization': 'Bearer ' + clave, 'Accept':'application/json'})
    traza = {'inicio_utc': ahora()}
    try:
        try:
            resp = urllib.request.build_opener(SinRedireccion()).open(req, timeout=60)
        except urllib.error.HTTPError as exc:
            resp = exc
        with resp:
            traza['http'] = resp.status
            for campo in ['X-RateLimit-Remaining-USD','X-RateLimit-Cost-USD',
                          'X-RateLimit-Reset','Retry-After']:
                valor = resp.headers.get(campo, '')
                if re.fullmatch(r'\d+(?:\.\d+)?', valor):
                    traza[campo] = valor
            raw = resp.read()
            if ruta != '/rate-limit':
                traza.update(sha256_original=huella(raw), bytes_original=len(raw))
            data = json.loads(raw)
            if resp.status != 200:
                if data.get('reason') in ('requests_per_second','daily_budget','usage_lookup_failed'):
                    traza['motivo'] = data['reason']
                return traza, None, None
            return traza, data, raw
    except Exception as exc:
        traza['error'] = type(exc).__name__
        return traza, None, None
    finally:
        traza['fin_utc'] = ahora()

def capacidad():
    with (D/'capacidad.json').open('x') as f:
        traza, data, _ = obtener('/rate-limit')
        if data:
            quota = data.get('rate_limit', {})
            for k in ['daily_budget_usd','daily_remaining_usd','resets_in_seconds']:
                if type(quota.get(k)) in (float,int):
                    traza[k] = quota[k]
            unitario = quota.get('endpoint_costs_usd',{}).get('singleton')
            if type(unitario) in (float,int):
                traza['unitario_usd'] = unitario
            coste = quota.get('endpoint_costs_usd',{}).get('list')
            if type(coste) in (float,int):
                traza['lista_usd'] = coste
            traza['autenticada'] = bool(data.get('api_key')) and data['api_key'] not in ('anonymous','none')
        json.dump(traza, f, indent=2)
        f.write('\n')

import csv,time,sys
from decimal import Decimal
from alcance import control
campos='id,doi,title,publication_date,publication_date_precision,type,language,is_pulled,is_retracted,is_xpac'
def lotes():
    b=(D/'alcance.json').read_bytes()
    assert huella(b)=='81abbeb70b834fdde56eb9902b157f041a072fedc4489113869e45c5c73cb148'
    for x in json.loads(b)['lotes']:
        i,ids=x['lote'],x['ids']
        assert 71<=i<=95 and 1<=len(ids)<=100
        yield i,ids,'/works?filter=ids.openalex:'+'|'.join(ids)+'&per_page=100&page=1&corpus=core&select='+campos
permitidas={ruta for _,_,ruta in lotes()}
def canon(x):
    return (json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode()
def solicitud(ruta):
    return huella(('GET '+API+ruta).encode())
def validar(data):
    assert set(data)<=set(['meta','results','group_by','group_by_count'])
    m=data['meta'];rs=data['results']
    assert m['count']==len(rs)<=100 and m.get('page')==1 and m.get('per_page')==100
    assert not m.get('next_cursor')
    assert all(set(r)<=set(campos.split(',')) and 'id' in r for r in rs)
    assert len({r['id'] for r in rs})==len(rs)
def capturar():
    if not __debug__ or not os.getenv('OPENALEX_API_KEY'):raise RuntimeError('Sin capacidad verificada')
    assert control()==(D/'alcance.json').read_bytes()
    assert len(permitidas)==25 and sum(len(ids) for _,ids,_ in lotes())==2476
    privado=D.parent/'private'
    assert not list(privado.iterdir()) and not (D/'recibos.jsonl').exists()
    capacidad()
    c=json.loads((D/'capacidad.json').read_text())
    assert c['http']==200 and c['autenticada'] and c['daily_budget_usd']==1 and c['lista_usd']==0.0001
    assert c['daily_remaining_usd']>=0.0025 and c['resets_in_seconds']>600
    with (D/'recibos.jsonl').open('x') as f:
        for i,ids,ruta in lotes():
            time.sleep(0.75)
            (privado/('%03d.request'%i)).write_text('GET '+API+ruta)
            t,data,raw=obtener(ruta)
            t.update(lote=i,ids=ids,sha256_peticion=solicitud(ruta),terminal=False)
            try:
                if t.get('http')!=200 or not data:raise ValueError('Fallo de ruta')
                t['fase']='CONTROL_PRIVACIDAD'
                assert os.environ['OPENALEX_API_KEY'].encode() not in raw
                assert not re.search(rb'(?i)api_key=|bearer [a-z0-9._-]{15,}|authorization:|[a-z0-9._+-]+@[a-z0-9.-]+\.[a-z]{2,}',raw)
                t['fase']='VALIDACION_RESPUESTA'
                (privado/('%03d.json'%i)).write_bytes(raw)
                validar(data)
                m=data['meta']
                t.update(n=m['count'],siguiente=m.get('next_cursor') or None,campo_cursor='next_cursor' in m,alias=m.get('merged_ids',[]),coste=m.get('cost_usd'),terminal=True)
                assert Decimal(str(t['coste']))==Decimal('0.0001')
                assert Decimal(str(t.get('X-RateLimit-Cost-USD','0.0001')))==Decimal('0.0001')
                assert Decimal(str(t.get('X-RateLimit-Remaining-USD',c['daily_remaining_usd'])))>=Decimal('0.0001')*(95-i)
                t['fase']='TERMINAL'
            finally:
                f.write(canon(t).decode());f.flush()
                print(i,t.get('http'),t.get('n'),t.get('coste'),flush=True)
if __name__=='__main__':capturar()
