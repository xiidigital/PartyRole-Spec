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
    assert ruta == '/rate-limit' or ruta.startswith('/works?filter=cites%3AW3135312249%2C') or re.fullmatch(r'/works/W[0-9]+[?]select=id,doi,title,publication_year,referenced_works',ruta)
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

if __name__ == '__main__':
    capacidad()
