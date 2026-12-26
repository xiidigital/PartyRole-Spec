#!/usr/bin/env python3
import argparse,csv,hashlib,json
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parent
PHASE=Path('registro-investigacion/replicacion/fase-1-roles')
PILOTO=Path('registro-investigacion/piloto.csv');CAT=Path('02-bibliografia/fuentes.csv')
INV=PHASE/'campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv'
CONG=PHASE/'e05-salientes-indexadas-198-20261226/piloto-congelado-572.csv'
ANCHORS={PILOTO:'5bfcc2f4a9d886dfe92460cc6788cbb27a674629',CAT:'db914e5cab4a6f2835975f130e312c102efaf1db',INV:'f281d75879a8c94e7334468c3f952f7e4f6a0953',CONG:'a7a5369a95c78b47ab14dc11ddc3f26adcfc6010'}
def gitsha(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def read(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def verify(base,candidate,priv):
 for f,h in ANCHORS.items():assert gitsha((base/f).read_bytes())==h,f
 for f,add in [(PILOTO,'pilot-addendum.csv'),(CAT,'catalog-addendum.csv')]:
  b=(base/f).read_bytes();assert (candidate/f).read_bytes()==b+(b'' if b.endswith(b'\n') else b'\n')+(ROOT/add).read_bytes()
 p=read(base/PILOTO);q=read(candidate/PILOTO);c=read(base/CAT);d=read(candidate/CAT);i=read(base/INV)
 frozen={r['id'] for r in read(base/CONG)}-{'W3154360074','W4415532933','W7152552949','W7225742120'}
 assert len(i)==1969 and len(frozen)==568 and len(frozen|{r['identidad'] for r in i})==2346
 assert len(p)==738 and len(q)==740 and q[:len(p)]==p and len({r['id'] for r in q})==740
 assert len(c)==299 and len(d)==301 and d[:len(c)]==c and len({r['id'] for r in d})==301
 assert sum(x['etapa2']=='I' for x in p)==209 and sum(x['etapa2']=='I' for x in q)==211
 items=[json.loads(f.read_text()) for f in sorted(ROOT.glob('fuente-W*.json'))];assert len(items)==2
 assert {x['id'] for x in q[-2:]}=={x['w'] for x in items} and all(x['etapa1']=='P' and x['etapa2']=='I' for x in q[-2:])
 for a in items:
  matches=[x for x in i if x['identidad']==x['id_openalex']==a['w'] and x['doi'].casefold()==a['doi'].casefold()];assert len(matches)==1
  x=matches[0];assert x['decision_actual']=='P' and x['cohorte']==a['cohorte'] and x['fuente_fila']==a['fila_origen'] and x['titulo']==a['titulo']
  assert [x['id'] for x in d[-2:] if x['doi']==a['doi'] and x['title']==a['titulo'] and x['url']==a['url']]==[a['id']]
  for f in (PILOTO,CAT):
   text=(base/f).read_text(encoding='utf-8-sig').casefold();assert all(a[k].casefold() not in text for k in ('id','w','doi','titulo')),a['w']
  if priv:
   b=(priv/(a['w']+'.pdf')).read_bytes();assert b.startswith(b'%PDF-') and len(b)==a['bytes'] and hashlib.sha256(b).hexdigest()==a['sha256']
 t=read(ROOT/'salientes-tesis-localizadores.csv');a=read(ROOT/'salientes-articulo-localizadores.csv')
 assert len(a)==46 and [int(x['ordinal']) for x in a]==list(range(1,47))
 assert Counter(int(x['capitulo']) for x in t)=={1:9,2:89,3:49,4:52,5:38,6:50,7:38,8:16,9:20,10:60}
 assert len(t)==len({(x['capitulo'],x['clave_impresa']) for x in t})==421
 assert len([x for x in a if x['doi_token_observado']])==28 and len([x for x in t if x['doi_token_observado']])==108
 assert len({x['doi_token_observado'].casefold() for x in t if x['doi_token_observado']})==82
 print('2 I parciales de cohorte comprobadas, 467 localizadores; piloto 740, catálogo 301, I globales 211. 680/2346 históricas definitivas, 1666 pendientes.')
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--base',type=Path,required=True);a.add_argument('--candidato',type=Path,required=True);a.add_argument('--custodia-privada',type=Path);z=a.parse_args();verify(z.base,z.candidato,z.custodia_privada)
