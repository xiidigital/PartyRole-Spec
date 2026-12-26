#!/usr/bin/env python3
"""Comprueba adendas append-only, pertenencia a cohorte e identidad de fuentes."""
import argparse,csv,hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
FASE=Path('registro-investigacion/replicacion/fase-1-roles')
PILOTO=Path('registro-investigacion/piloto.csv')
CAT=Path('02-bibliografia/fuentes.csv')
INV=FASE/'campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv'
CONG=FASE/'e05-salientes-indexadas-198-20261226/piloto-congelado-572.csv'
R1=FASE/'citas-entrantes-r1-20261218/cribado-163-obras.csv'
R5=FASE/'citas-entrantes-r5-20261221/D-fuera-universo-editorial-r5.csv'
R5J=FASE/'citas-entrantes-r5-20261221/datos/W2213201536-p1.json'
ANCHORS={PILOTO:'a9213d092a478dbfd292b1f2a0019524ff4fa01d',CAT:'5e1935689e6f4aacbee51956f0818a9514056ee4',INV:'f281d75879a8c94e7334468c3f952f7e4f6a0953',CONG:'a7a5369a95c78b47ab14dc11ddc3f26adcfc6010',R1:'24dcbaa73dcc914e91d74dde736f712424c98393',R5:'b595b986c4d9f1ccc39e73ff96068d7ed36c23d7',R5J:'c2710a0a2caa1dc00469cf3189b527d578ac9fa8'}
def git(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def rows(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def verify(base,candidate,priv):
 for f,h in ANCHORS.items():assert git((base/f).read_bytes())==h,f
 for f,add in [(PILOTO,'pilot-addendum.csv'),(CAT,'catalog-addendum.csv')]:
  b=(base/f).read_bytes();assert (candidate/f).read_bytes()==b+(b'' if b.endswith(b'\n') else b'\n')+(ROOT/add).read_bytes()
 old=rows(base/PILOTO);new=rows(candidate/PILOTO);catalog=rows(candidate/CAT);oldcat=rows(base/CAT)
 inv=rows(base/INV);frozen=rows(base/CONG);fixed={r['id'] for r in frozen}-{'W3154360074','W4415532933','W7152552949','W7225742120'}
 assert len(inv)==1969 and len(frozen)==572 and len(fixed)==568 and len(fixed|{r['identidad'] for r in inv})==2346
 source0=json.loads((ROOT/'fuente-externa.json').read_text());sources=[source0]+[json.loads(p.read_text()) for p in sorted(ROOT.glob('fuente-historica*.json'))]
 n=len(sources);assert len(old)==736 and len(new)==736+n and new[:736]==old
 assert len(oldcat)==297 and len(catalog)==297+n and catalog[:297]==oldcat
 assert sum(r['etapa2']=='I' for r in old)==207 and sum(r['etapa2']=='I' for r in new)==207+n
 assert len({r['id'] for r in new})==len(new) and len({r['id'] for r in catalog})==len(catalog)
 assert {r['id'] for r in new[-n:]}=={s['w'] for s in sources}
 assert all(r['etapa1']=='P' and r['etapa2']=='I' for r in new[-n:])
 row=rows(base/R1)[source0['r1_fila']-2];assert row['openalex_id']==source0['w'] and row['title'].casefold()==source0['titulo'].casefold() and row['stage1_label']=='P'
 row=rows(base/R5)[source0['r5_fila']-2];assert row['citante_id']==source0['w'] and row['decision_original']=='D' and 'Fuera de los 383' in row['saldo_editorial']
 row=json.loads((base/R5J).read_text())['results'][source0['r5_indice_json']];assert row['citing_openalex_id']==source0['w'] and row['title'].casefold()==source0['titulo'].casefold() and row['doi']=='' and source0['r5_indice_json']+1==source0['r5_ordinal_historico']
 for s in sources:
  x=[r for r in catalog[-n:] if r['id']==s['id']];assert len(x)==1 and x[0]['title']==s['titulo'] and x[0]['doi']==(s['doi'] or '') and x[0]['url']==s['url']
  for f in (PILOTO,CAT):
   text=(base/f).read_text(encoding='utf-8-sig').casefold()
   assert all(str(s[k]).casefold() not in text for k in ('id','w','titulo'))
   if s['doi']:assert s['doi'].casefold() not in text
  if s is source0:
   for f in (INV,CONG):
    text=(base/f).read_text(encoding='utf-8-sig').casefold();assert all(s[k].casefold() not in text for k in ('id','w','titulo'))
  else:
   hits=[r for r in inv if r['identidad']==s['w'] and r['id_openalex']==s['w'] and r['doi'].casefold()==s['doi'].casefold()]
   assert len(hits)==1 and hits[0]['decision_actual']=='P' and hits[0]['fuente_fila']==s['fila_origen'] and hits[0]['cohorte']==s['cohorte']
  if priv:
   matches=[p/s['w'] for p in priv];found=[p.with_suffix('.pdf') for p in matches if p.with_suffix('.pdf').is_file()]
   assert len(found)==1
   b=found[0].read_bytes();assert b.startswith(b'%PDF-') and len(b)==s['bytes'] and hashlib.sha256(b).hexdigest()==s['sha256']
 print(f'{n} inclusiones parciales, {n-1} dentro de cohorte; piloto {736+n}, I {207+n}, catálogo {297+n}; definitivas históricas {677+n-1}, pendientes {1669-(n-1)}. Prefijos, anclas y versiones documentadas.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--base',type=Path,required=True);p.add_argument('--candidato',type=Path,required=True);p.add_argument('--custodia-privada',type=Path,action='append');a=p.parse_args();verify(a.base,a.candidato,a.custodia_privada)
