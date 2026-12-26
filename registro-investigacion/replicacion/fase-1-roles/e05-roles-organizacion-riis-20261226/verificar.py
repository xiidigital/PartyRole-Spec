#!/usr/bin/env python3
import argparse,csv,hashlib,json
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parent
PHASE=Path('registro-investigacion/replicacion/fase-1-roles')
PILOTO=Path('registro-investigacion/piloto.csv');CAT=Path('02-bibliografia/fuentes.csv')
INV=PHASE/'campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv'
CONG=PHASE/'e05-salientes-indexadas-198-20261226/piloto-congelado-572.csv'
PREV=PHASE/'consolidado-100-rutas-77-admin385-20261226/lecturas-pdf-efimeras-10.csv'
R2_7=PHASE/'citas-entrantes-r2-20261218/screening-batch-07.csv';R2_6=PHASE/'citas-entrantes-r2-20261218/screening-batch-06.csv'
ANCHORS={PILOTO:'23354ff750ffb4bde7fe1abc0b4b079dcf73497f',CAT:'8a9076d800f95a15bb89389247e605ac7f5e2095',INV:'f281d75879a8c94e7334468c3f952f7e4f6a0953',CONG:'a7a5369a95c78b47ab14dc11ddc3f26adcfc6010',PREV:'d394aa72a360f113fe07f2b95fa6ba8626cf5af7',R2_7:'00b156dc4e6f3da1db5985b7c821dd3349d483fa',R2_6:'a07c2a66310d2dba6f81f5876febb99fd88b086f'}
def git(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def rows(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def verify(base,candidate,priv):
 for f,h in ANCHORS.items():assert git((base/f).read_bytes())==h,f
 for f,add in [(PILOTO,'pilot-addendum.csv'),(CAT,'catalog-addendum.csv')]:
  b=(base/f).read_bytes();assert (candidate/f).read_bytes()==b+(b'' if b.endswith(b'\n') else b'\n')+(ROOT/add).read_bytes()
 p=rows(base/PILOTO);q=rows(candidate/PILOTO);c=rows(base/CAT);d=rows(candidate/CAT);i=rows(base/INV)
 fixed={r['id'] for r in rows(base/CONG)}-{'W3154360074','W4415532933','W7152552949','W7225742120'}
 assert len(i)==1969 and len(fixed)==568 and len(fixed|{r['identidad'] for r in i})==2346
 assert len(p)==742 and len(q)==744 and q[:len(p)]==p and len({r['id'] for r in q})==744
 assert len(c)==303 and len(d)==305 and d[:len(c)]==c and len({r['id'] for r in d})==305
 assert sum(x['etapa2']=='I' for x in p)==212 and sum(x['etapa2']=='I' for x in q)==214
 hist=json.loads((ROOT/'fuente-W7212292950.json').read_text());ext=json.loads((ROOT/'fuente-W3089998448.json').read_text())
 assert {x['id'] for x in q[-2:]}=={hist['w'],ext['w']} and all(x['etapa1']=='P' and x['etapa2']=='I' for x in q[-2:])
 hits=[x for x in i if x['identidad']==x['id_openalex']==hist['w'] and x['doi'].casefold()==hist['doi'].casefold()]
 assert len(hits)==1 and hits[0]['decision_actual']=='P' and hits[0]['cohorte']==hist['cohorte'] and hits[0]['fuente_fila']==hist['fila_origen']
 prev=[x for x in rows(base/PREV) if x['identidad_openalex']==hist['w']]
 assert len(prev)==1 and prev[0]['estado_http']=='200' and int(prev[0]['bytes_temporales_leidos'])==hist['bytes'] and int(prev[0]['paginas_pdf_detectadas'])==hist['paginas'] and prev[0]['sha256_pdf_temporal']==hist['sha256'] and prev[0]['url_pdf_saneada']==hist['url']
 x=rows(base/R2_7)[5];assert x['openalex_id']==ext['w'] and x['canonical_ordinal']=='306' and x['doi']=='' and x['title']==ext['titulo'] and x['decision_stage1']=='P' and x['landing_page_url']=='http://hdl.handle.net/10419/208825'
 for source in (INV,CONG):
  txt=(base/source).read_text(encoding='utf-8-sig').casefold()
  assert all(ext[k].casefold() not in txt for k in ('w','titulo','isbn_online'))
 for a in (hist,ext):
  assert [x['id'] for x in d[-2:] if x['title']==a['titulo'] and x['doi']==(a['doi'] or '')]==[a['id']]
  for f in (PILOTO,CAT):
   txt=(base/f).read_text(encoding='utf-8-sig').casefold();assert all(a[k].casefold() not in txt for k in ('id','w','titulo'))
   if a['doi']:assert a['doi'].casefold() not in txt
  if priv:
   found=[p/(a['w']+'.pdf') for p in priv if (p/(a['w']+'.pdf')).is_file()]
   assert len(found)==1; b=found[0].read_bytes();assert b.startswith(b'%PDF-') and len(b)==a['bytes'] and hashlib.sha256(b).hexdigest()==a['sha256']
 routes=rows(ROOT/'rutas-r2.csv');assert len(routes)==4
 for n,w,u in [(21,'W2134526032','http://mp.binaervarianz.de/ontology_composition_gb.pdf'),(23,'W2249731628','https://doi.org/10.70675/86d2f4aczb0abz4089zbefcz5c30cba08bf4')]:
  x=rows(base/R2_6)[n-2];assert x['openalex_id']==w and x['landing_page_url']==u and x['decision_stage1']=='P'
 assert [(x['identidad_w'],x['http']) for x in routes]==[('W2134526032','503'),('W2249731628','200'),('W3089998448','200'),('W3089998448','200')]
 assert routes[-1]['sha256']==ext['sha256'] and int(routes[-1]['bytes'])==ext['bytes']
 ref=rows(ROOT/'salientes-riis-localizadores.csv');other=rows(ROOT/'salientes-embodied-localizadores.csv')
 assert len(ref)==540 and Counter(x['lista'] for x in ref)=={'tesis':314,'paper-I':34,'paper-II':33,'paper-III':25,'paper-IV':47,'paper-V':47,'paper-VI':40}
 assert len({(x['lista'],x['ordinal']) for x in ref})==540
 assert len(other)==54 and [int(x['numero']) for x in other]==list(range(1,55))
 print('2 I parciales, una en cohorte, otra externa; 594 apariciones, 744 filas, 214 I, catálogo 305; 683/2346 definitivas, 1663 pendientes.')
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--base',type=Path,required=True);a.add_argument('--candidato',type=Path,required=True);a.add_argument('--custodia-privada',type=Path,action='append');z=a.parse_args();verify(z.base,z.candidato,z.custodia_privada)
