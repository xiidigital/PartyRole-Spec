#!/usr/bin/env python3
import argparse,csv,hashlib,json,io
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parent
PHASE=Path('registro-investigacion/replicacion/fase-1-roles')
PILOTO=Path('registro-investigacion/piloto.csv');CAT=Path('02-bibliografia/fuentes.csv')
INV=PHASE/'campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv'
CONG=PHASE/'e05-salientes-indexadas-198-20261226/piloto-congelado-572.csv'
RAW=PHASE/'campana-metadata-e05-pd-1969-local-20261223/responses/raw'
ANCHORS={PILOTO:'c6c38531f8752ae82843f210ddd424c26d42e213',CAT:'0651fbde7fa9cedd4f4ed4e6cc22ff28a9b83ab1',INV:'f281d75879a8c94e7334468c3f952f7e4f6a0953',CONG:'a7a5369a95c78b47ab14dc11ddc3f26adcfc6010',RAW/'OPENALEX-ID-03.json':'6d550a48851cfb7fcc45307a24689a0ebcecd6e5',RAW/'OPENALEX-ID-12.json':'6331017f361dc9966204c2c1ef785ade9fe1b5f2',RAW/'OPENALEX-ID-13.json':'9b8bb38eef56596a8268aab05495d6acd711f856',RAW/'DOI-LIST-02.json':'c936bf93c62f85acd49c82bb2f3b74abf0fe3597',RAW/'DOI-LIST-03.json':'1620aee53da05e73d6365f5aa16fbb7cdfe26869',RAW/'OPENALEX-ID-09.json':'fb005803ca5c3a076736b64c304b560116032034',RAW/'OPENALEX-ID-06.json':'1567f055765ca86c25bcef44279191f0f16765ea'}
def git(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def rows(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def expected_catalog(base):
 lines=base.splitlines(keepends=True);head=next(csv.reader([lines[0].decode('utf8').rstrip('\r\n')]))
 delta={x['id']:x for x in rows(ROOT/'catalog-update.csv')};assert set(delta)=={'SRC-0309','SRC-0310'}
 for j,l in enumerate(lines):
  if not any(l.startswith((k+',').encode()) for k in delta):continue
  x=dict(zip(head,next(csv.reader([l.decode('utf8').rstrip('\r\n')]))));d=delta.pop(x['id'])
  assert x['status']==d['status_anterior'] and x['notes']==d['nota_anterior'] and d['nota_nueva'].startswith(d['nota_anterior'])
  x['status']=d['status_nuevo'];x['notes']=d['nota_nueva']
  z=io.StringIO();csv.writer(z,lineterminator='\r\n' if l.endswith(b'\r\n') else '\n').writerow([x[k] for k in head]);lines[j]=z.getvalue().encode()
 assert not delta
 b=b''.join(lines);return b+(b'' if b.endswith(b'\n') else b'\n')+(ROOT/'catalog-addendum.csv').read_bytes()
def verify(base,candidate,private):
 for f,h in ANCHORS.items():assert git((base/f).read_bytes())==h,f
 b=(base/PILOTO).read_bytes();assert (candidate/PILOTO).read_bytes()==b+(b'' if b.endswith(b'\n') else b'\n')+(ROOT/'pilot-addendum.csv').read_bytes()
 assert (candidate/CAT).read_bytes()==expected_catalog((base/CAT).read_bytes())
 p=rows(base/PILOTO);q=rows(candidate/PILOTO);c=rows(base/CAT);d=rows(candidate/CAT);i=rows(base/INV)
 assert len(p)==746 and len(q)==753 and p==q[:len(p)] and len({x['id'] for x in q})==753
 assert len(c)==307 and len(d)==313 and len({x['id'] for x in d})==313
 assert sum(x['etapa2']=='I' for x in p)==216 and sum(x['etapa2']=='I' for x in q)==218
 fixed={x['id'] for x in rows(base/CONG)}-{'W3154360074','W4415532933','W7152552949','W7225742120'}
 assert len(i)==1969 and len(fixed)==568 and len(fixed|{x['identidad'] for x in i})==2346
 a=json.loads((ROOT/'fuentes-textuales.json').read_text());assert len(a)==7 and Counter(x['decision'] for x in a)=={'I':2,'E2':5}
 assert {x['id']:x['etapa2'] for x in q[-7:]}=={x['identidad']:x['decision'] for x in a} and all(x['etapa1']=='P' for x in q[-7:])
 cat={x['id']:x for x in d};oldcat={x['id']:x for x in c}
 assert cat['SRC-0309']['status']=='Excluida etapa 2 (E2)' and cat['SRC-0310']['status']==oldcat['SRC-0310']['status']=='Candidata dirigida'
 assert cat['SRC-0310']['doi']=='' and cat['SRC-0327']['doi']=='10.48550/arxiv.2604.23090'
 for item in a:
  key,w,doi=item['identidad'],item['w'],item['doi'];rec=[x for x in i if x['identidad']==key and x['doi']==doi]
  assert len(rec)==1 and rec[0]['decision_actual']=='P' and rec[0]['cohorte']==item['cohorte'] and rec[0]['fuente_fila']==item['fila_origen']
  x=json.loads((base/RAW/(item['raw']+'.json')).read_text())['results'][item['indice_json']]
  assert x['id'].endswith('/'+w) and (x['doi'] or '').split('doi.org/')[-1]==doi
  assert any(l.get('pdf_url')==item['url'] for l in x['locations'])
  assert not any(y['id'] in (key,w) for y in p)
  row=cat[item['id']];assert row['doi']==doi and row['title'].casefold()==item['titulo'].casefold()
  if private:
   found=[]
   for z in private:
    for n in {key,w}:
     if (z/(n+'.pdf')).is_file():found.append(z/(n+'.pdf'))
   exact=[z for z in found if hashlib.sha256(z.read_bytes()).hexdigest()==item['sha256']]
   assert len(exact)==1,(key,found)
   b=exact[0].read_bytes();assert b.startswith(b'%PDF-') and len(b)==item['bytes']
   if w=='W7157077791':assert any(hashlib.sha256(z.read_bytes()).hexdigest()=='56bcd0c8c923330ff7c88ede8d9e6d17bf125712f5bbca5c29758ac7f5874b01' for z in found if z!=exact[0]),'conservar CEUR distinta'
 refs=rows(ROOT/'salientes-arxiv-localizadores.csv');assert [int(x['numero']) for x in refs]==list(range(1,32)) and all(x['manifestacion']=='arXiv:2604.23090v1' for x in refs)
 satellites=rows(ROOT/'salientes-satelite-localizadores.csv');assert [int(x['numero']) for x in satellites]==list(range(1,45))
 dispo=rows(ROOT/'disposicion-26.csv');assert len(dispo)==len({x['identidad_w'] for x in dispo})==26 and [x['identidad_w'] for x in dispo if x['decision']=='I propuesta']==['W4315491621']
 assert not any(x['identidad_w']=='W2605647547' and x['decision']!='P' for x in dispo)
 route=rows(ROOT/'rutas-observadas.csv');assert len(route)==8 and route[2]['sha256']==route[5]['sha256']
 for x in a:
  if x['w'] in {'W2104797872','W32769118','W7157077791'}:assert any(y['identidad_w']==x['w'] and y['tipo']=='application/pdf' and y['sha256']==x['sha256'] for y in route)
 print('Siete decisiones fijas: 2 I + 5 E2. 753 filas, 218 I, catálogo 313 (6 altas y 2 actualizaciones); 692/2346 definitivas, 1654 pendientes. 75 localizadores, 26 disposiciones de acceso y 8 recibos de la pasada independiente.')
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--base',type=Path,required=True);a.add_argument('--candidato',type=Path,required=True);a.add_argument('--custodia-privada',type=Path,action='append');z=a.parse_args();verify(z.base,z.candidato,z.custodia_privada)
