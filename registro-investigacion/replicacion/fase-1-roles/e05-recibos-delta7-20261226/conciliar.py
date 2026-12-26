#!/usr/bin/env python3
"""Conciliación acotada del delta de siete I posteriores al censo 198."""
import argparse,csv,json,hashlib,re
from pathlib import Path
ROOT=Path(__file__).resolve().parent
FASE=Path('registro-investigacion/replicacion/fase-1-roles')
CENSO=FASE/'adenda-recibos-198-20261226/censo-recibos-198.csv'
PILOTO=Path('registro-investigacion/piloto.csv')
ALIAS=FASE/'adenda-aliases-recibos-198-post356-20261226.md'
CLAVES={
'W3003391406':('W3003391406','SRC-0012','#358','CITANTE_INCIDENTAL_R1'),
'SRC-0179':('','SRC-0179','#359','SIN_W_PROPIO_EN_ANCLAS'),
'SRC-0190':('','SRC-0190','#360','SIN_W_PROPIO_EN_ANCLAS'),
'W2098162728':('W2098162728','SRC-0011','#362','SIN_RECIBO_ACREDITADO_EN_ANCLAS'),
'W2166117557':('W2166117557','SRC-0013','#362','SIN_RECIBO_ACREDITADO_EN_ANCLAS'),
'W3003503245':('W3003503245','SRC-0014','#362','CITANTE_INCIDENTAL_R1'),
'SRC-029':('W2108234081','SRC-0314','#362','GESTION_HISTORICA_OFFLINE_P'),
}
def gitsha(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def readcsv(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def main(s):
 assert gitsha((s/PILOTO).read_bytes())=='0a8f57e5dd9e8509c17281490faf5d7c713ad2d2'
 assert gitsha((s/CENSO).read_bytes())=='2c7944b98021356e632612847db978e966014973'
 assert gitsha((s/ALIAS).read_bytes())=='6a278f6be122f38a71a3b65810a4eb1b6e1ecbc2'
 c=readcsv(s/CENSO);p=readcsv(s/PILOTO);i={r['id'] for r in p if r['etapa2']=='I'};hist={r['id'] for r in c}
 assert len(c)==len(hist)==198 and len(i)==205 and hist<=i and i-hist==set(CLAVES)
 assert sum(x['status']=='TERMINAL' for x in c)==178
 assert len({x['w'] for x in c if x['status']=='TERMINAL'})==178
 assert not ({w for w,_,_,_ in CLAVES.values() if w}&{x['w'] for x in c})
 inventario=json.loads((ROOT/'inventario-rutas.json').read_text())
 assert inventario['tree']=='57295c0891c7c3794b8766adc33398aa69c6f189'
 assert len(inventario['dirs'])==41 and len({x['path'] for x in inventario['dirs']})==41
 assert len(inventario['files'])==564 and len({x['path'] for x in inventario['files']})==564
 nombres=re.compile(r'W3003391406|W2098162728|W2166117557|W3003503245|W2108234081|SRC-0179|SRC-0190|SRC-0012|SRC-0011|SRC-0013|SRC-0014|SRC-0314|SRC-029\b',re.I)
 assert not any(nombres.search(x['path']) for x in inventario['files'])
 m=json.loads((ROOT/'insumos-37.json').read_text())
 assert len(m)==len({x['path'] for x in m})==37
 indice={str(FASE/Path(x['path'])):(x['sha'],x['size']) for x in inventario['files']}
 assert all(indice[x['path']]==(x['sha'],x['size']) for x in m)
 pat=re.compile(r'W3003391406|W2098162728|W2166117557|W3003503245|W2108234081|SRC-0179|SRC-0190|SRC-0012|SRC-0011|SRC-0013|SRC-0014|SRC-0314|SRC-029\b|10\.1371/journal\.pone\.0141202',re.I)
 hits={}
 for x in m:
  b=(s/x['path']).read_bytes();assert len(b)==x['size'] and gitsha(b)==x['sha']
  h=pat.findall(b.decode('utf-8'))
  if h:hits[x['path']]=h
 r1=str(FASE/'citas-entrantes-r1-20261218/consultas-cites-ronda1.json')
 mat=str(FASE/'adenda-cuatro-I-dos-E1-recibos-299-20261224/matriz.json')
 assert set(hits)=={r1,mat}
 j=json.loads((s/r1).read_text());assert j[0]['results'][51]['citing_openalex_id']=='W3003391406' and j[0]['results'][59]['citing_openalex_id']=='W3003503245'
 g=json.loads((s/mat).read_text())['gestiones'][69];assert (g['id'],g['w'],g['groups'],g['status'])==('SRC-029','W2108234081',['offline'],'P')
 ev={'W3003391406':r1+' $[0].results[51]','W3003503245':r1+' $[0].results[59]','SRC-029':mat+' $.gestiones[69]'}
 rows=[]
 for k,(w,src,pr,basis) in CLAVES.items():rows.append(dict(id=k,w=w,fuente=src,pr=pr,estado_cobertura='SIN_RECIBO_TERMINAL_ACREDITADO_EN_ANCLAS',observacion=basis,localizador=ev.get(k,'')))
 with (ROOT/'delta-recibos-7.csv').open('w',newline='',encoding='utf-8') as f:
  wr=csv.DictWriter(f,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
 print('205 I, 198 históricas preservadas, 7 nuevas; 178 terminales acreditados en corte histórico; 37 objetos y tres menciones no terminales verificadas.')
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--snapshot-dir',required=True);main(Path(ap.parse_args().snapshot_dir))
