#!/usr/bin/env python3
import argparse,copy,csv,hashlib,io,json
from collections import Counter
from pathlib import Path
P=Path('registro-investigacion/replicacion/fase-1-roles');D=P/'adenda-dos-I-fundamentales-y-recibo-0235-20261224';PP=Path('registro-investigacion/piloto.csv');SP=Path('02-bibliografia/fuentes.csv');IP=P/'campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv';F=P/'adenda-frontera-55-20261224/matriz-frontera55.json';H=P/'adenda-reasignacion-130-20261224/matriz-130.json'
ANCHORS={PP:'547626733954e66a29a746e5602c2c0b660a373f',SP:'b4da7aa972183de39466933b15b1cfda0e86cc45',IP:'f281d75879a8c94e7334468c3f952f7e4f6a0953',F:'8f1f3395d02c2aac08aa470595525ed55c4833a4',H:'328b4371ee3ac138e67f6d20e1bae96559b96f96'}
I={'W7239473325':'SRC-0236','W7225471760':'SRC-0237'}
def req(x,s):
 if not x:raise AssertionError(s)
def blob(b):return hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
def sha(b):return hashlib.sha256(b).hexdigest()
def rows(b):return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig'),newline='')))
def doi(x):return (x or '').casefold().removeprefix('https://doi.org/')
def wid(x):return (x or '').rsplit('/',1)[-1]
def check_sources(base,c,m):
 req({x['w']:x['src'] for x in m['I']}==I and all(x['doi'] is None for x in m['I']),'2 I históricas exactas, sin DOI inferido')
 inv={x['identidad']:x for x in rows((base/IP).read_bytes())};prior={x['id']:x for x in json.loads((base/H).read_text())['filas']}
 for x in m['I']:
  w=x['w'];req(w in inv and inv[w]['id_openalex']==w and not inv[w]['doi'] and prior[w]['decision']=='P' and prior[w]['ordinal0']==x['ordinal0'] and prior[w]['raw']==x['raw'] and prior[w]['blob']==x['raw_blob'],'ancla previa P exacta')
  p=(c/x['pdf_path']).read_bytes();req(p.startswith(b'%PDF-') and len(p)==x['pdf_bytes'] and sha(p)==x['pdf_sha256'] and 'CC BY 4.0' in x['licencia'],'copia editorial pública exacta')
  req((c/f"02-bibliografia/{x['src']}.md").is_file(),'ficha fuente')
 req(m['P']['w']=='W7169571064' and m['P']['http']==503 and m['P']['cierre_gestion_sin_texto'] and prior[m['P']['w']]['decision']=='P','P no excluida')
 req(m['historico']['universo']==2346 and m['historico']['definitivas_antes']==574 and m['historico']['definitivas_despues']==576 and m['historico']['pendientes_despues']==1770,'saldo histórico')
def check_receipt(base,meta,q,cr):
 m=meta['metadata'];req(meta['http_status']==200 and wid(m['id'])=='W3024064975' and doi(m['doi'])=='10.3389/fbloc.2020.00019' and m['referenced_works_count']==len(m['referenced_works'])==33,'metadato exacto')
 req(q['pilot_id']=='SRC-0235' and q['seed_id']=='W3024064975' and q['http_status']==200 and q['page']==1 and q['declared_total']==q['returned_rows']==len(q['results'])==66 and not q['has_more'] and 'to_publication_date:2026-12-12' in q['filter'],'terminal al corte')
 req(q['sanitized_page_sha256']==sha(json.dumps({k:v for k,v in q.items() if k!='sanitized_page_sha256'},sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()),'huella recibo')
 req(len({x['citing_openalex_id'] for x in q['results']})==66 and len(cr)==66 and len({x['citing_w'] for x in cr})==66,'66 W únicas')
 inv=rows((base/IP).read_bytes());pil=rows((base/PP).read_bytes());src=rows((base/SP).read_bytes());fr=json.loads((base/F).read_text())['filas']
 for x in cr:
  rr=q['results'][int(x['ordinal1'])-1];w=x['citing_w'];d=doi(x['doi']);req(x['seed']==q['seed_id'] and rr['citing_openalex_id']==w and doi(rr.get('doi'))==d,'localizador cruce')
  req(not any(wid(y['id_openalex'])==w or (d and doi(y['doi'])==d) for y in inv) and not any(y['id']==w for y in pil) and not any(d and doi(y['doi'])==d for y in src) and not any(y['w']==w or (d and doi(y['doi'])==d) for y in fr) and x['estado']=='SIN_COINCIDENCIA_EXACTA_EN_ANCLAS','cruce conservador')
def main(base,c):
 for a,h in ANCHORS.items():req(blob((base/a).read_bytes())==h,'ancla '+str(a))
 bp=(base/PP).read_bytes();bs=(base/SP).read_bytes();p=(c/PP).read_bytes();s=(c/SP).read_bytes();req(p.startswith(bp) and s.startswith(bs),'prefijos')
 pp=rows(p);ss=rows(s);req(len(pp)==609 and len(ss)==224 and len({x['id'] for x in pp})==609 and len({x['id'] for x in ss})==224,'filas/IDs')
 req(Counter(x['etapa2'] or x['etapa1'] for x in pp)=={'I':129,'E1':451,'E2':13,'D':3,'A':13},'globales')
 req({x['id'] for x in pp[-2:]}==set(I) and all(x['etapa1']=='P' and x['etapa2']=='I' for x in pp[-2:]) and {x['id'] for x in ss[-2:]}==set(I.values()) and all(not x['doi'] for x in ss[-2:]),'apéndice exacto')
 d=c/D;m=json.loads((d/'matriz.json').read_text());meta=json.loads((d/'W3024064975-metadata.json').read_text());q=json.loads((d/'W3024064975-p1.json').read_text());cr=rows((d/'cruce-66.csv').read_bytes());check_sources(base,c,m);check_receipt(base,meta,q,cr)
 neg=[]
 for k,v in [('declared_total',67),('has_more',True),('sanitized_page_sha256','0'*64)]:bad=copy.deepcopy(q);bad[k]=v;neg.append((m,bad))
 bad=copy.deepcopy(m);bad['I'][0]['doi']='10.0/inventado';neg.append((bad,q));bad=copy.deepcopy(m);bad['I'][1]['pdf_sha256']='0'*64;neg.append((bad,q));bad=copy.deepcopy(m);bad['historico']['pendientes_despues']=1769;neg.append((bad,q))
 for mm,qq in neg:
  try:check_sources(base,c,mm);check_receipt(base,meta,qq,cr)
  except AssertionError:continue
  raise AssertionError('negativo aceptado')
 print('OK: 609/224; 596 globales, 129 I; 576 históricas/1770 pendientes; 2 fuentes CEUR CC BY, 66 pares terminales y 33 salientes índice; 6 negativos rechazados.')
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--base',type=Path,required=True);a.add_argument('--candidato',type=Path,required=True);x=a.parse_args();main(x.base,x.candidato)
