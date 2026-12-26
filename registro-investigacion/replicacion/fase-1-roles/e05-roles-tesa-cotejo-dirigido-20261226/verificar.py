#!/usr/bin/env python3
import argparse,csv,hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
PHASE=Path('registro-investigacion/replicacion/fase-1-roles')
PILOTO=Path('registro-investigacion/piloto.csv');CAT=Path('02-bibliografia/fuentes.csv')
INV=PHASE/'campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv'
CONG=PHASE/'e05-salientes-indexadas-198-20261226/piloto-congelado-572.csv'
RAW=PHASE/'campana-metadata-e05-pd-1969-local-20261223/responses/raw/OPENALEX-ID-13.json'
ANCHORS={PILOTO:'7d797973fff9295fe9e43fe385d43de9f8b0cd05',CAT:'31d0c18d16d8b15ce5f3649b3ec1ca946f2ef0c1',INV:'f281d75879a8c94e7334468c3f952f7e4f6a0953',CONG:'a7a5369a95c78b47ab14dc11ddc3f26adcfc6010',RAW:'9b8bb38eef56596a8268aab05495d6acd711f856'}
def git(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def rows(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def verify(base,candidate,priv):
 for f,h in ANCHORS.items():assert git((base/f).read_bytes())==h,f
 for f,add in [(PILOTO,'pilot-addendum.csv'),(CAT,'catalog-addendum.csv')]:
  b=(base/f).read_bytes();assert (candidate/f).read_bytes()==b+(b'' if b.endswith(b'\n') else b'\n')+(ROOT/add).read_bytes()
 p=rows(base/PILOTO);q=rows(candidate/PILOTO);c=rows(base/CAT);d=rows(candidate/CAT);i=rows(base/INV)
 fixed={r['id'] for r in rows(base/CONG)}-{'W3154360074','W4415532933','W7152552949','W7225742120'}
 assert len(i)==1969 and len(fixed)==568 and len(fixed|{r['identidad'] for r in i})==2346
 assert len(p)==745 and len(q)==746 and q[:len(p)]==p and len({x['id'] for x in q})==746
 assert len(c)==306 and len(d)==307 and d[:len(c)]==c and len({x['id'] for x in d})==307
 assert sum(x['etapa2']=='I' for x in p)==215 and sum(x['etapa2']=='I' for x in q)==216
 a=json.loads((ROOT/'fuente-W7202167234.json').read_text());assert q[-1]['id']==a['w'] and q[-1]['etapa1']=='P' and q[-1]['etapa2']=='I'
 assert d[-1]['id']==a['id'] and d[-1]['doi']==a['doi'] and d[-1]['title']==a['titulo']
 h=[x for x in i if x['identidad']==x['id_openalex']==a['w'] and x['doi']==a['doi']]
 assert len(h)==1 and h[0]['decision_actual']=='P' and h[0]['fuente_fila']==a['fila_origen']
 for f in (PILOTO,CAT):
  txt=(base/f).read_text(encoding='utf-8-sig').casefold();assert all(a[k].casefold() not in txt for k in ('w','id','doi','titulo'))
 x=json.loads((base/RAW).read_text())['results'][88]
 assert x['id'].split('/')[-1]==a['w'] and x['doi'].split('doi.org/')[-1]==a['doi'] and any(l['pdf_url']==a['ruta_archivada'] and l['version']=='publishedVersion' and l['license']=='cc-by-nc' for l in x['locations'])
 r=rows(ROOT/'rutas-texto.csv');assert len(r)==5 and [(x['w'],x['http']) for x in r]==[('W2095852222','403'),('W267718','403'),('W1505556572','503'),('W7202167234','301'),('W7202167234','200')]
 assert r[-1]['sha256']==a['sha256'] and int(r[-1]['bytes'])==a['bytes']
 s=json.loads((ROOT/'recibos-9-estado.json').read_text());assert len(s['seeds'])==9 and len(set(s['seeds']))==9 and len(s['resultados'])==9 and s['resultados'][0]['http']==429
 assert [x['w'] for x in s['resultados']]==s['seeds']; assert all(x['estado'].startswith('NO_EJECUTADA') for x in s['resultados'][1:])
 assert all(any(x['id']==w and x['etapa2']=='I' for x in p) for w in s['seeds'])
 refs=rows(ROOT/'salientes-localizadores.csv');assert [int(x['numero']) for x in refs]==list(range(1,35)) and all(int(x['pagina_pdf_inicio'])+64==int(x['pagina_impresa_inicio']) for x in refs)
 if priv:
  b=(priv/'W7202167234-original.pdf').read_bytes();assert b.startswith(b'%PDF-') and len(b)==a['bytes'] and hashlib.sha256(b).hexdigest()==a['sha256']
 print('Una I histórica, 34 localizadores, cinco gestiones de texto y una respuesta 429. 746 piloto, 216 I, catálogo 307; 685/2346 definitivas, 1661 pendientes.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--base',type=Path,required=True);p.add_argument('--candidato',type=Path,required=True);p.add_argument('--custodia-privada',type=Path);a=p.parse_args();verify(a.base,a.candidato,a.custodia_privada)
