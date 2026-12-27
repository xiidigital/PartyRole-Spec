import re,json,csv,hashlib
from pathlib import Path
def sha(b):return hashlib.sha256(b).hexdigest()
def tabla(p):return list(csv.DictReader(Path(p).open(encoding='utf-8-sig')))
def W(v):return re.fullmatch('https://openalex.org/(W[0-9]+)',v)[1]
def doi(v):return (v or '').removeprefix('https://doi.org/').lower()
def norm(t):return re.sub(r'\W+','',t.casefold())
F='id,doi,title,publication_year'
def params(w,s):return {'select':F+',referenced_works'} if s else {'filter':f'cites:{w},to_publication_date:2026-12-12','per_page':100,'select':F}
def verificar_saliente(o,x):
 assert set(o)==set(params(x['W'],True)['select'].split(','))
 assert W(o['id'])==x['W'] and doi(o['doi'])==x['DOI'].lower() and norm(o['title'])==norm(x['titulo']) and o['publication_year']==int(x['anio'])
 assert isinstance(o['referenced_works'],list)
 return [W(y) for y in o['referenced_works']]
def validar_entrada(m,rs,w,vistos,total):
 assert m['filtros']==dict(referenced_works=w,to_publication_date='2026-12-12') and m['per_page']==100 and not m['timed_out']
 assert m['count']==total and len(rs)<=100
 assert all(set(r)==set(F.split(',')) for r in rs)
 keys=[W(r['id']) for r in rs]
 assert len(set(keys))==len(keys) and not vistos.intersection(keys)
 assert len(vistos)+len(keys)<=total
 if not m['cursor_sha256']:assert len(vistos)+len(keys)==total
 else:assert keys
 return keys
priv=re.compile(rb'(?i)api[_]key=|bearer [a-z0-9._-]{15,}|authorization[:]|[a-z0-9._+-]+@[a-z0-9.-]+\.[a-z]{2,}|api[_-]?key\s*["\x27]?\s*[:=]|bearer\s+[a-z0-9._-]{8,}')
