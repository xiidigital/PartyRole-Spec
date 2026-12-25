#!/usr/bin/env python3
import argparse,copy,csv,hashlib,json,re
from pathlib import Path
from urllib.parse import urlsplit,parse_qs
PREFIX=Path('registro-investigacion/replicacion/fase-1-roles')
DIR=PREFIX/'citas-propias-4i-20261224'
W={'W4410141626':('SRC-0231','10.1017/9781009290562',23,99),'W2338556835':('SRC-0232','10.4000/estetica.629',32,9),'W4231674420':('SRC-0233','10.32388/i9l72j',0,0),'W4380486257':('SRC-0234','10.14201/gredos.128790',0,188)}
ANCHORS={PREFIX/'campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv':'f281d75879a8c94e7334468c3f952f7e4f6a0953',PREFIX/'disposicion-saldo-historico-1791-20261224/disposicion-1791.csv':'6f9a444f29184dcf298a26b8f5f980464e9a732b',Path('registro-investigacion/piloto.csv'):'1cd2edb3651b25716472a8c68aed89e97d9da156',Path('02-bibliografia/fuentes.csv'):'e4db8b86d41960ee8110134b3fd77bdd4e07a79e'}
def req(b,msg):
 if not b:raise AssertionError(msg)
def wid(s):return (s or '').strip().rstrip('/').rsplit('/',1)[-1]
def doi(s):return (s or '').strip().casefold().removeprefix('https://doi.org/').removeprefix('http://doi.org/')
def digest(x):return hashlib.sha256(json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
def blob(b):return hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
def verify(meta,pages):
 pairs=set();citants=set();sal=set()
 for w,(src,d,n,refs) in W.items():
  m=meta[w];x=m['metadata'];q=pages[w]
  req(m['pilot_id']==src and m['seed_id']==w and m['http_status']==200 and wid(x['id'])==w and doi(x['doi'])==d,'identidad metadata')
  req(all(m['presence'].values()) and x['referenced_works_count']==refs and len(x['referenced_works'])==refs,'referencias índice')
  sal.update((w,wid(y)) for y in x['referenced_works'])
  req(q['seed_id']==w and q['pilot_id']==src and q['http_status']==200 and q['page']==1 and q['declared_total']==q['returned_rows']==len(q['results'])==n and not q['has_more'],'terminal/paginación')
  u=urlsplit(q['request_url_without_credentials']);a=parse_qs(u.query)
  req(u.hostname=='api.openalex.org' and a['filter']==[f'cites:{w},to_publication_date:2026-12-12'] and a.get('cursor')==['*'] and a.get('per_page')==['100'] and set(a)=={'filter','per_page','cursor','select'},'URL y corte')
  req(q['sanitized_page_sha256']==digest({k:v for k,v in q.items() if k!='sanitized_page_sha256'}),'huella recibo')
  for y in q['results']:
   pair=(w,y['citing_openalex_id']);req(pair not in pairs,'par duplicado');pairs.add(pair);citants.add(pair[1])
 req(len(pairs)==len(citants)==55 and len(sal)==296,'recuento pares')
 return pairs,citants

def main(root):
 p=root/DIR
 for a,h in ANCHORS.items():req(blob((root/a).read_bytes())==h,f'huella ancla {a}')
 m={w:json.loads((p/f'{w}-metadata.json').read_text()) for w in W};q={w:json.loads((p/f'{w}-p1.json').read_text()) for w in W};pairs,_=verify(m,q)
 files=list(ANCHORS)
 def rows(a):return list(csv.DictReader((root/a).open(encoding='utf-8-sig',newline='')))
 inv,dis,pil,sources=map(rows,files)
 cr=list(csv.DictReader((p/'cruce-55.csv').open(newline='',encoding='utf-8')))
 req(len(cr)==55 and {(x['seed_id'],x['citing_w']) for x in cr}==pairs,'cruce pares')
 for x in cr:
  w=x['citing_w'];d=doi(x['doi']); seed=x['seed_id'];pos=int(x['ordinal1'])-1
  rr=q[seed]['results'][pos];req(x['pilot_id']==W[seed][0] and x['pagina']=='1' and rr['citing_openalex_id']==w and doi(rr.get('doi'))==d,'localizador cruce')
  ims=[y for y in inv if wid(y.get('id_openalex'))==w or (d and doi(y.get('doi'))==d)];keys={y['identidad'] for y in ims}
  pm=[y for y in pil if y['id']==w or y['id'] in keys];sm=[y for y in sources if d and doi(y.get('doi'))==d];dm=[y for y in dis if y['clave']==w or y['clave'] in keys]
  indirect=[y for y in pil if re.search(r'(?<![A-Za-z0-9])'+re.escape(w)+r'(?![A-Za-z0-9])',y.get('motivo','')+' '+y.get('motivo_etapa2','')) and y not in pm]
  req(not(ims or pm or sm or dm or indirect) and x['estado_cruce']=='SIN_COINCIDENCIA_EXACTA_EN_ANCLAS','cruce exacto conservador')
 cases=[]
 for field,val in [('declared_total',999),('seed_id','W1'),('has_more',True),('sanitized_page_sha256','0'*64)]:
  bad=copy.deepcopy(q);bad['W4410141626'][field]=val;cases.append((m,bad))
 bad=copy.deepcopy(q);bad['W4410141626']['results'][1]=bad['W4410141626']['results'][0];b=bad['W4410141626'];b['sanitized_page_sha256']=digest({k:v for k,v in b.items() if k!='sanitized_page_sha256'});cases.append((m,bad))
 badm=copy.deepcopy(m);badm['W4410141626']['metadata']['doi']='10.0/wrong';cases.append((badm,q))
 for mm,qq in cases:
  try:verify(mm,qq)
  except AssertionError:continue
  raise AssertionError('negativo aceptado')
 print('OK: 4/4 propias terminales, 55 pares únicos, 296 salientes de índice, 55 sin coincidencia exacta en anclas. 6 negativos rechazados. Piloto/fuentes intactos.')
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--raiz',type=Path,default=Path(__file__).resolve().parents[4]);main(a.parse_args().raiz)
