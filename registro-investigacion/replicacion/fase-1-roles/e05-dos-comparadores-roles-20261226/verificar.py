#!/usr/bin/env python3
"""Verificación de dos comparadores externos y preservación del piloto."""
import argparse,csv,hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
FASE=Path('registro-investigacion/replicacion/fase-1-roles')
PILOTO=Path('registro-investigacion/piloto.csv')
CAT=Path('02-bibliografia/fuentes.csv')
INV=FASE/'campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv'
FROZEN=FASE/'e05-salientes-indexadas-198-20261226/piloto-congelado-572.csv'
CRUCE=FASE/'cruce-historicos-364-20261222/cruce-364.csv'
PRIOR=FASE/'resumenes-r2-b6-181-210-20261218/prior-keys.jsonl'
ANCHORS={PILOTO:'0a8f57e5dd9e8509c17281490faf5d7c713ad2d2',CAT:'5e1935689e6f4aacbee51956f0818a9514056ee4',INV:'f281d75879a8c94e7334468c3f952f7e4f6a0953',FROZEN:'a7a5369a95c78b47ab14dc11ddc3f26adcfc6010',CRUCE:'bea40bd227a787525771af0dda9c517fa8bf1cad',PRIOR:'0dcd030ab42ab76ac2e90b02155c093f2a6a7895'}
def gitsha(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def rows(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def main(s,c,priv):
 for f,sha in ANCHORS.items(): assert gitsha((s/f).read_bytes())==sha
 p=(s/PILOTO).read_bytes();d=(ROOT/'pilot-addendum.csv').read_bytes();q=c.read_bytes()
 assert q==p+(b'' if p.endswith(b'\n') else b'\n')+d
 old=rows(s/PILOTO);new=rows(c);cat=rows(s/CAT)
 assert len(old)==734 and len(new)==736 and new[:734]==old
 assert sum(r['etapa2']=='I' for r in old)==205 and sum(r['etapa2']=='I' for r in new)==207
 inv=rows(s/INV);fr=rows(s/FROZEN)
 assert len(inv)==1969 and len(fr)==572
 # El recorte congelado de 568 excluye cuatro altas posteriores; se verifica la unión fija de 2346.
 exclude={'W3154360074','W4415532933','W7152552949','W7225742120'}
 recorte={x['id'] for x in fr if x['id'] not in exclude}
 assert len(recorte)==568 and len(recorte|{x['identidad'] for x in inv})==2346
 assert len(cat)==297
 items=json.loads((ROOT/'fuentes-externas.json').read_text());assert len(items)==2
 assert {r['id'] for r in new[-2:]}=={a['w'] for a in items}
 assert all(r['etapa1']=='P' and r['etapa2']=='I' for r in new[-2:])
 co=rows(s/CRUCE);plines=(s/PRIOR).read_text().splitlines()
 for a in items:
  x=[r for r in cat if r['id']==a['id']];assert len(x)==1 and x[0]['doi'].casefold()==a['doi'].casefold() and x[0]['url']==a['url']
  t=co[a['fila_cruce364']-2];pkey=json.loads(plines[a['linea_prior_keys']-1])
  assert t['openalex_id']==pkey['openalex_id']==a['w'] and t['doi']==pkey['doi']==a['doi']
  assert t['source_row']==str(a['linea_prior_keys']) and t['source_batch']==pkey['batch']==a['lote_prior'] and t['canonical_ordinal']==pkey['ordinal']==a['ordinal_prior']
  assert not t['pilot_main_ids'] and t['review_note']=='Clave histórica, sin transferencia de decisión textual.'
  for source in (s/INV,s/FROZEN,s/PILOTO):
   text=source.read_text(encoding='utf-8-sig').casefold()
   assert all(a[k].casefold() not in text for k in ('id','w','doi','titulo'))
  if priv:
   b=(priv/(a['id']+'.pdf')).read_bytes();assert len(b)==a['bytes'] and hashlib.sha256(b).hexdigest()==a['sha256'] and b.startswith(b'%PDF-')
 print('Dos claves externas y 2.346 históricas verificadas; prefijo íntegro, 736 filas, 207 I, catálogo 297.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--snapshot-dir',required=True,type=Path);p.add_argument('--piloto-candidato',required=True,type=Path);p.add_argument('--custodia-privada',type=Path);a=p.parse_args();main(a.snapshot_dir,a.piloto_candidato,a.custodia_privada)
