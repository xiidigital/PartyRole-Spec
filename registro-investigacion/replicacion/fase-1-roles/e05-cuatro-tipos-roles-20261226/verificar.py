#!/usr/bin/env python3
"""Controles de integridad de selección; no reproduce PDFs de acceso reservado."""
import argparse,csv,collections,hashlib,io,json
from pathlib import Path
P=argparse.ArgumentParser()
for k in ['base-pilot','base-catalog','frozen','inventory','pilot','catalog','r2','cruce364']:P.add_argument('--'+k,required=True,type=Path)
P.add_argument('--originales-privados',type=Path)
a=P.parse_args()
ROOT=Path(__file__).resolve().parent
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def read(b):return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig'))))
bp=a.base_pilot.read_bytes();bc=a.base_catalog.read_bytes();f=a.frozen.read_bytes();inv=a.inventory.read_bytes()
assert blob(bp)=='65ffd43fa359258c4c778ae2c43adc91db741e0f'
assert blob(bc)=='52f30cc87319d946ad06ce63b41c419af9c153d0'
assert blob(f)=='a7a5369a95c78b47ab14dc11ddc3f26adcfc6010'
assert blob(inv)=='f281d75879a8c94e7334468c3f952f7e4f6a0953'
exc={'W4415532933','W3154360074','W7152552949','W7225742120'}
fids={r['id'] for r in read(f)};iid={r['identidad'] for r in read(inv)}
assert len(fids)==572 and exc<=fids and len(iid)==1969
fixed=(fids-exc)|iid;assert len(fixed)==2346
keys={'W2098162728','W2166117557','W3003503245','SRC-029'}
assert fixed&keys=={'SRC-029'}
r2=a.r2.read_bytes();assert blob(r2)=='79875855b25c73aecfe463475dea9e38cecc441e'
pair=json.loads(r2.decode().splitlines()[308])
assert pair['src']=='SRC-0001' and pair['page']==4 and pair['position']==9
w=pair['citing_work'];assert w['openalex_id']=='W3003503245' and w['authors']==['Fumiaki Toyoshima'] and w['publication_year']==2018
assert w['landing_page_url'].endswith('/Vol-2205/paper25_ontocom4.pdf') and w['title'].rstrip('.')=='Three Facets of Roles in Foundational Ontologies'
cross=a.cruce364.read_bytes();assert blob(cross)=='bea40bd227a787525771af0dda9c517fa8bf1cad'
cr=read(cross)
assert any(r['openalex_id']=='W2098162728' and r['doi'].lower()=='10.3233/apo-2007-029' for r in cr)
assert any(r['openalex_id']=='W2166117557' and r['doi'].lower()=='10.1080/17517570903046292' for r in cr)

b=a.pilot.read_bytes();c=a.catalog.read_bytes()
assert b==bp+(ROOT/'pilot-addendum.csv').read_bytes()
assert c==bc+b'\n'+(ROOT/'catalog-addendum.csv').read_bytes()
old=read(bp);rows=read(b);sources=read(c)
assert len(old)==730 and len(rows)==734 and len({r['id'] for r in rows})==734
assert collections.Counter(r['etapa2'] for r in old)['I']==201
assert collections.Counter(r['etapa2'] for r in rows)['I']==205
assert {r['id'] for r in rows[-4:]}==keys and all(r['etapa1']=='P' and r['etapa2']=='I' for r in rows[-4:])
assert len(sources)==297 and len({r['id'] for r in sources})==297
assert sources[-1]['id']=='SRC-0314' and not sources[-1]['doi'] and 'SRC-029/W2108234081' in sources[-1]['notes']
assert all(r['id'] in {s['id'] for s in sources} for r in [{'id':'SRC-0011'},{'id':'SRC-0013'},{'id':'SRC-0014'}])
if a.originales_privados:
 for name,size,sha in [('SRC-0011.pdf',134112,'39f55a472bf289247f825eb42c4f60cf36442afd531bc011181e9b381a0510bd'),('SRC-0013.pdf',1411439,'47b10d596741d683d84f388626de891167e83ceb19358b579e3ce817218c33ac'),('SRC-0014.pdf',242194,'64cf9e8085fbaffe7db82b8a8cfb7b847056fd2ad7805c69fea8572bde3ddfc5')]:
  z=(a.originales_privados/name).read_bytes();assert len(z)==size and hashlib.sha256(z).hexdigest()==sha
 print('Tres originales privados: huellas exactas, no redistribución.')
print('OK: cuatro filas aditivas P/I, 734/205, catálogo 297, sólo SRC-029 pertenece al universo fijo. Tesis: huella de acceso observada y localizadores documentados; no retenida. Verificador no prueba exhaustividad científica ni recibe citas nuevas.')
