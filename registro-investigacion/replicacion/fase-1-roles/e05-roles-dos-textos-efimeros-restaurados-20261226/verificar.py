#!/usr/bin/env python3
import argparse,csv,hashlib,json
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parent
PHASE=Path('registro-investigacion/replicacion/fase-1-roles')
PILOTO=Path('registro-investigacion/piloto.csv');CAT=Path('02-bibliografia/fuentes.csv')
INV=PHASE/'campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv'
CONG=PHASE/'e05-salientes-indexadas-198-20261226/piloto-congelado-572.csv'
ANCHORS={PILOTO:'14aa104070149b6f794893207dd7388eac17525f',CAT:'606e4727537e05a602ea4ef10ceadaa594fe660d',INV:'f281d75879a8c94e7334468c3f952f7e4f6a0953',CONG:'a7a5369a95c78b47ab14dc11ddc3f26adcfc6010'}
PREV=PHASE/'consolidado-100-rutas-77-admin385-20261226/lecturas-pdf-efimeras-10.csv'
ANCHORS[PREV]='d394aa72a360f113fe07f2b95fa6ba8626cf5af7'
def gitsha(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def read(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def verify(base,candidate,priv):
 for f,h in ANCHORS.items():assert gitsha((base/f).read_bytes())==h,f
 for f,add in [(PILOTO,'pilot-addendum.csv'),(CAT,'catalog-addendum.csv')]:
  b=(base/f).read_bytes();assert (candidate/f).read_bytes()==b+(b'' if b.endswith(b'\n') else b'\n')+(ROOT/add).read_bytes()
 p=read(base/PILOTO);q=read(candidate/PILOTO);c=read(base/CAT);d=read(candidate/CAT);i=read(base/INV)
 frozen={r['id'] for r in read(base/CONG)}-{'W3154360074','W4415532933','W7152552949','W7225742120'}
 assert len(i)==1969 and len(frozen)==568 and len(frozen|{r['identidad'] for r in i})==2346
 assert len(p)==740 and len(q)==742 and q[:len(p)]==p and len({r['id'] for r in q})==742
 assert len(c)==301 and len(d)==303 and d[:len(c)]==c and len({r['id'] for r in d})==303
 assert sum(x['etapa2']=='I' for x in p)==211 and sum(x['etapa2']=='I' for x in q)==212
 items=[json.loads(f.read_text()) for f in sorted(ROOT.glob('fuente-W*.json'))];assert len(items)==2
 assert {x['id'] for x in q[-2:]}=={x['w'] for x in items} and all(x['etapa1']=='P' for x in q[-2:]) and {x['id']:x['etapa2'] for x in q[-2:]}=={a['w']:a['decision'] for a in items}
 for a in items:
  matches=[x for x in i if x['identidad']==x['id_openalex']==a['w'] and x['doi'].casefold()==a['doi'].casefold()];assert len(matches)==1
  x=matches[0];assert x['decision_actual']=='P' and x['cohorte']==a['cohorte'] and x['fuente_fila']==a['fila_origen'] and x['titulo']==a['titulo']
  assert [x['id'] for x in d[-2:] if x['doi']==a['doi'] and x['title']==a['titulo'] and x['url']==a['url']]==[a['id']]
  for f in (PILOTO,CAT):
   text=(base/f).read_text(encoding='utf-8-sig').casefold();assert all(a[k].casefold() not in text for k in ('id','w','doi','titulo')),a['w']
  prev=[x for x in read(base/PREV) if x['identidad_openalex']==a['w']]
  assert len(prev)==1 and prev[0]['estado_http']=='200' and int(prev[0]['bytes_temporales_leidos'])==a['bytes'] and int(prev[0]['paginas_pdf_detectadas'])==a['paginas'] and prev[0]['sha256_pdf_temporal']==a['sha256'] and prev[0]['url_pdf_saneada']==a['url']
  if priv:
   b=(priv/(a['w']+'.pdf')).read_bytes();assert b.startswith(b'%PDF-') and len(b)==a['bytes'] and hashlib.sha256(b).hexdigest()==a['sha256']
 refs=read(ROOT/'salientes-localizadores.csv')
 assert len(refs)==517 and [int(x['numero']) for x in refs]==list(range(1,518))
 assert all(35<=int(x['pagina_pdf_inicio'])<=62 for x in refs)
 assert sum(bool(x['doi_token_observado']) for x in refs)==68 and sum(bool(x['arxiv_token_observado']) for x in refs)==227
 known={x['doi'].casefold() for x in i+c if x['doi']}
 for x in refs:
  tokens={t.casefold() for t in x['doi_token_observado'].split(';') if t}|{'10.48550/arxiv.'+t for t in x['arxiv_token_observado'].split(';') if t}
  assert not known&tokens
 print('1 I parcial y 1 E2 de cohorte; 517 localizadores, piloto 742, catálogo 303, I globales 212. 682/2346 históricas definitivas, 1664 pendientes.')
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--base',type=Path,required=True);a.add_argument('--candidato',type=Path,required=True);a.add_argument('--custodia-privada',type=Path);z=a.parse_args();verify(z.base,z.candidato,z.custodia_privada)
