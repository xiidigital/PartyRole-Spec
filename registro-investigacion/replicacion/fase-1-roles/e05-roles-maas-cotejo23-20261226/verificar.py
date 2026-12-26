#!/usr/bin/env python3
import argparse,csv,hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
PHASE=Path('registro-investigacion/replicacion/fase-1-roles')
PILOTO=Path('registro-investigacion/piloto.csv');CAT=Path('02-bibliografia/fuentes.csv')
INV=PHASE/'campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv'
CONG=PHASE/'e05-salientes-indexadas-198-20261226/piloto-congelado-572.csv'
RAW=PHASE/'campana-metadata-e05-pd-1969-local-20261223/responses/raw'
ANCHORS={PILOTO:'8b3118b61269e1843d4e1c141343e686d1b6b752',CAT:'e46472be43bfc6064dff72ee2d1851e745429163',INV:'f281d75879a8c94e7334468c3f952f7e4f6a0953',CONG:'a7a5369a95c78b47ab14dc11ddc3f26adcfc6010',RAW/'DOI-LIST-01.json':'86747c05ba844ea3145048434f58ccb9d138a4db',RAW/'DOI-LIST-02.json':'c936bf93c62f85acd49c82bb2f3b74abf0fe3597',RAW/'DOI-LIST-03.json':'1620aee53da05e73d6365f5aa16fbb7cdfe26869',RAW/'OPENALEX-ID-08.json':'1c3efe8e8e0b9a4460ae69bb037199d1577fe652'}
def git(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def rows(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def verify(base,candidate,priv):
 for f,h in ANCHORS.items():assert git((base/f).read_bytes())==h,f
 for f,add in [(PILOTO,'pilot-addendum.csv'),(CAT,'catalog-addendum.csv')]:
  b=(base/f).read_bytes();assert (candidate/f).read_bytes()==b+(b'' if b.endswith(b'\n') else b'\n')+(ROOT/add).read_bytes()
 p=rows(base/PILOTO);q=rows(candidate/PILOTO);c=rows(base/CAT);d=rows(candidate/CAT);i=rows(base/INV)
 fixed={r['id'] for r in rows(base/CONG)}-{'W3154360074','W4415532933','W7152552949','W7225742120'}
 assert len(i)==1969 and len(fixed)==568 and len(fixed|{r['identidad'] for r in i})==2346
 assert len(p)==744 and len(q)==745 and q[:len(p)]==p and len({x['id'] for x in q})==745
 assert len(c)==305 and len(d)==306 and d[:len(c)]==c and len({x['id'] for x in d})==306
 assert sum(x['etapa2']=='I' for x in p)==214 and sum(x['etapa2']=='I' for x in q)==215
 a=json.loads((ROOT/'fuente-W3048956412.json').read_text()); assert q[-1]['id']==a['w'] and q[-1]['etapa1']=='P' and q[-1]['etapa2']=='I'
 assert d[-1]['id']==a['id'] and d[-1]['doi']==a['doi_obra'] and d[-1]['title']==a['titulo']
 h=[x for x in i if x['identidad']==x['id_openalex']==a['w'] and x['doi']==a['doi_obra']]
 assert len(h)==1 and h[0]['decision_actual']=='P' and h[0]['fuente_fila']==a['fila_origen'] and h[0]['cohorte']==a['cohorte']
 for f in (PILOTO,CAT):
  b=(base/f).read_text(encoding='utf-8-sig').casefold();assert all(a[k].casefold() not in b for k in ('w','id','doi_obra','titulo'))
 src=a['registro_doi'];assert src['doi']==a['doi_obra'] and src['titulo']==a['titulo'] and src['fecha']=='2020-07-23'
 acts=rows(ROOT/'disposicion-23.csv');assert len(acts)==len({x['w'] for x in acts})==23 and sum(x['decision']=='I propuesta' for x in acts)==1
 raw={n:json.loads((base/RAW/(n+'.json')).read_text()) for n in {x['raw_archivado'] for x in acts}}
 for r in acts:
  x=raw[r['raw_archivado']]['results'][int(r['indice_json'])]
  assert x['id'].split('/')[-1]==r['w'] and x['doi'].split('doi.org/')[-1].casefold()==r['doi'].casefold()
  ids={y['identidad'] for y in i if y['id_openalex']==r['w'] or y['doi'].casefold()==r['doi'].casefold()}
  assert ids and ids==set(r['identidades_inventario'].split(';'))
  check=ids|{r['w']}|{y['id'] for y in c if y['doi'].casefold()==r['doi'].casefold()}
  assert not [y for y in p if y['id'] in check],r['w']
 x=raw['OPENALEX-ID-08']['results'][96];assert x['id'].split('/')[-1]==a['w'] and any(l['landing_page_url']==src['handle'] and l['pdf_url']==a['url_archivada'] and l['version']=='submittedVersion' for l in x['locations'])
 refs=rows(ROOT/'salientes-localizadores.csv');assert len(refs)==91 and len({x['clave_bibliografica'] for x in refs})==91 and all(199<=int(x['pagina_pdf_inicio'])<=205 for x in refs)
 routes=rows(ROOT/'rutas-reales.csv');assert len(routes)==6
 assert [(x['identidad_w'],x['http']) for x in routes]==[('W2041445599','202'),('W2765905913','200'),('W2765905913','403'),('W3048956412','200'),('W3048956412','301'),('W3048956412','200')]
 assert routes[3]['sha256']==a['sha256'] and int(routes[3]['bytes'])==a['bytes'] and routes[-1]['sha256']==src['sha256']
 if priv:
  b=(priv/(a['w']+'.pdf')).read_bytes();assert b.startswith(b'%PDF-') and len(b)==a['bytes'] and hashlib.sha256(b).hexdigest()==a['sha256']
 print('Una I histórica, 22 P; 23 anclas, seis respuestas, 91 localizadores. 745 piloto, 215 I, catálogo 306; 684/2346 definitivas, 1662 pendientes.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--base',type=Path,required=True);p.add_argument('--candidato',type=Path,required=True);p.add_argument('--custodia-privada',type=Path);a=p.parse_args();verify(a.base,a.candidato,a.custodia_privada)
