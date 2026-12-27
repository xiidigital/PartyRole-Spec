from plan import *
priv=re.compile(rb'(?i)api[_]key=|bearer [a-z0-9._-]{15,}|authorization[:]|[a-z0-9._+-]+@[a-z0-9.-]+\.[a-z]{2,}|api[_-]?key\s*["\x27]?\s*[:=]|bearer\s+[a-z0-9._-]{8,}')
def validar(d,g):
 assert set(d)<={'meta','results','group_by','group_by_count'}
 m=d['meta'];rs=d['results']
 assert m['count']==len(rs)<=100 and m['page']==1 and m['per_page']==100 and not m.get('next_cursor') and not m.get('merged_ids')
 assert m['cost_usd']==.0001 and len({r['id'] for r in rs})==len(rs)
 for r in rs:
  assert set(r)==set(fields.split(','))
  k=r['id'].split('/')[-1]
  assert k in g and all(r[f]==base[k][f] for f in fields.split(',')[:-1])
def integridad(a):
 if a is None:return 'NULO',None
 if not isinstance(a,dict) or not a:return 'VACIO_O_INVALIDO',None
 if any(not t or not isinstance(p,list) or not p or any(type(i)!=int or i<0 for i in p) for t,p in a.items()):return 'INVALIDO',None
 pos=[i for p in a.values() for i in p]
 if sorted(pos)!=list(range(len(pos))):return 'DISCONTINUO_O_REPETIDO',len(pos)
 if any(sensitive.search(t) for t in a):return 'RESERVA_ALCANCE',None
 return 'INTEGRO',len(pos)
