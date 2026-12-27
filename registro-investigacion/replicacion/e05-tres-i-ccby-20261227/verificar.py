#!/usr/bin/env python3
"""Contrasta la adenda propuesta con los cortes #404 y #405 sin consultar proveedores."""
import csv,hashlib,json,io,re,subprocess
from pathlib import Path
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2]
if not __debug__:
 raise SystemExit("Se requieren las comprobaciones de Python sin -O")
piloto=(ROOT/'registro-investigacion/piloto.csv').read_bytes()
catalogo=(ROOT/'02-bibliografia/fuentes.csv').read_bytes()
def prefijo(data,n):
 lector=csv.reader(io.StringIO(data.decode(),newline=''))
 for _ in range(n+1):next(lector)
 return b'\n'.join(data.split(b'\n')[:lector.line_num])+b'\n'
M=json.loads((HERE/'evidencias.json').read_text())
I=json.loads((HERE/'insumos.json').read_text())
def sha(b):return hashlib.sha256(b).hexdigest()
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def read(k):
 x=I[k]
 b=(ROOT/x['path']).read_bytes()
 if k=='pilot':b=prefijo(b,859)
 if k=='catalogo':b=prefijo(b,380)
 assert sha(b)==x['sha256'] and blob(b)==x['blob']
 return b
def tab(b):return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig'),newline='')))
def index(k,id='identidad'):
 return {r[id]:r for r in tab(read(k))}
bp=read('pilot');bc=read('catalogo');p=tab(bp);c=tab(bc);s=tab(read('saldo'));sem=tab(read('sem'));inv=tab(read('inv'))
assert len(p)==859 and len(c)==380 and len(s)==1653 and c[-1]['id']=='SRC-0397'
assert blob(bp)==M['pilot_base_blob'] and blob(bc)==M['catalog_base_blob']
q=tab((HERE/'pilot-addendum.csv').read_bytes());r=tab((HERE/'catalog-addendum.csv').read_bytes())
assert len(q)==len(r)==3 and [x['id'] for x in r]==['SRC-0402','SRC-0403','SRC-0404']
assert all(x['etapa1']=='P' and x['etapa2']=='I' for x in q)
ids={x['id'] for x in q};assert len(ids)==3 and not ids&{x['id'] for x in p}
D=lambda x:x['etapa2'] in ('I','D','E1','E2') or x['etapa1'] in ('D','E1')
saldo={x['identidad'] for x in s}
assert ids<=saldo and len(saldo&{x['id'] for x in p if D(x)})==98
assert len(saldo&{x['id'] for x in p+q if D(x)})==101
assert sum(x['etapa2']=='I' for x in p)==279 and sum(x['etapa2']=='I' for x in p+q)==282
assert 2346-(1653-101)==794
b=prefijo(catalogo,384)
assert sha(b)==M['catalog_condicional_post119_sha'] and b.startswith(bc)
assert blob(b)=='7389210747258ff942a4b1eb389a7b4980aab974'
assert [x['id'] for x in tab(b)[-4:]]==['SRC-0398','SRC-0399','SRC-0400','SRC-0401']
for data,base,name,n in [(piloto,bp,'pilot',862),(catalogo,b,'catalog',387)]:
 header,delta=(HERE/(name+'-addendum.csv')).read_bytes().split(b'\n',1)
 assert header==base.splitlines()[0] and prefijo(data,n)==base+delta
 assert len({x['id'] for x in tab(prefijo(data,n))})==n
assert len(saldo)==1653 and len(saldo-{x['id'] for x in p+q if D(x)})==1552
# Anclas breves de las ediciones conservadas, por página física.
anclas={
 'W2972375652':{4:['case data'],5:['Case Study'],9:['(available) doctors','Figure 7','status'],10:['medical case'],24:['CC BY','licenses/by/4.0/']},
 'W4320492242':{1:['CC BY','licenses/by/','4.0/'],8:['Definition 1 (Node)','Definition 2 (Domain)'],9:['functional roles'],11:['functional roles'],12:['Definition 5'],13:['Dynamic Computational Scope'],14:['Definition 6','Figure 8']},
 'W7239510002':{1:['EKAW 2024','CC BY 4.0'],5:['Ownership info','registration plate','Part+','Chain+','(anonymous) intermediate object']}
}
assert list(anclas)==[x['id'] for x in q]==[x['identidad'] for x in M['originales']]
for x,y,z in zip(M['originales'],q,r):
 assert x['src']==z['id'] and x['identidad'] in z['notes']
 for campo,clave in [('autores','authors'),('titulo','title'),('anio','year'),('doi','doi'),('url','url'),('rq','related_rq')]:
  assert x[campo]==z[clave]
 assert x['localizador'] in y['motivo_etapa2'] and x['motivo'] in z['notes']
 assert all(u['title'].casefold()!=z['title'].casefold() and (not z['doi'] or u['doi'].lower()!=z['doi']) for u in tab(b))
 pdf=ROOT/x['copia']
 texto=subprocess.check_output(['pdftotext','-layout','-enc','UTF-8',str(pdf),'-']).decode()
 paginas=[' '.join(p.split()) for p in texto.rstrip().split('\f')]
 assert len(paginas)==x['paginas'] and 'CC BY' in paginas[x['licencia_pagina_pdf']-1]
 assert x['titulo'] in paginas[0] and x['doi'] in paginas[0]
 for n,frases in anclas[y['id']].items():
  for frase in frases:
   assert frase in paginas[n-1],(pdf,n,frase)
raw={k:json.loads(read(k)) for k in I if k.startswith('raw')}
def locate(x):
 name=x['raw'].split('/')[-1];key='raw'+name.split('-')[-1].split('.')[0]
 assert I[key]['sha256']==x['raw_sha']
 n=int(re.search(r'results\[(\d+)\]',x['puntero']).group(1));w=raw[key]['results'][n]
 assert w['id'].split('/')[-1]==x['identidad']
 doi=(w.get('doi') or '').removeprefix('https://doi.org/').lower()
 assert doi==(x.get('doi') or '').lower()
 loc=int(re.search(r'locations\[(\d+)\]',x['puntero']).group(1))
 return w,w['locations'][loc]
for x in M['originales']:
 i=x['identidad'];assert i in ids and sem[x['registro_sem']-2]['identidad']==i and inv[x['registro_inv']-2]['identidad']==i and s[x['registro_saldo']-2]['identidad']==i
 assert sem[x['registro_sem']-2]['sha256_resumen_utf8']==x['sha_resumen']
 w,l=locate(x);assert l['pdf_url']==x['url'] and l['license']=='cc-by' and l['version']=='publishedVersion'
 assert 'referenced_works' not in w
 data=(ROOT/x['copia']).read_bytes();assert data.startswith(b'%PDF') and len(data)==x['bytes'] and sha(data)==x['sha256']
 assert x['licencia']=='CC BY 4.0' and x['licencia_pagina_pdf']<=x['paginas']
 assert x['src'] in {y['id'] for y in r}
reserve=M['reserva'];locate(reserve);assert reserve['estado']=='P' and reserve['identidad'] not in ids
assert not any(reserve['identidad'] in str(f) for f in (ROOT/'ref/pub').rglob('*.pdf'))
g=tab((HERE/'gestiones-ruta.csv').read_bytes())
assert len(g)==len({z['identidad'] for z in g})==7 and sum(bool(z['http']) for z in g)==6
assert not ids&{z['identidad'] for z in g}
for z in g:
 w,l=locate(z);assert l['pdf_url']==z['ruta'] and z['cientifico']=='P'
 assert z['http'] in ('','403','418')
 if z['http']:assert z['estado']=='CIERRE_RUTA_NUEVA_NO_REINTENTAR'
 else:assert z['estado']=='ANTECEDENTE_NO_REINTENTADO'
last=tab(read('censo279'));assert len(last)==279 and not ids&({x['identidad'] for x in last}|{x['w'] for x in last})
rec=tab((HERE/'recibos-pendientes.csv').read_bytes());assert ids=={x['identidad'] for x in rec} and all(x['estado_entrantes']==x['estado_salientes']=='NO_EJECUTADO_NUEVO' for x in rec)
for line in (HERE/'SHA256SUMS').read_text().splitlines():
 h,ruta=line.split('  ',1);assert sha((ROOT/ruta).read_bytes())==h
assert reserve['identidad']=='W3155661433' and reserve['identidad'] in saldo
assert not any(x['id']==reserve['identidad'] for x in p+q)
assert all(sha(f.read_bytes())!=reserve['sha256_original'] for f in (ROOT/'ref/pub').rglob('*.pdf') if f.stat().st_size==reserve['bytes'])
assert [x['identidad'] for x in g if not x['http']]==['W3195626893']
assert sorted(x['http'] for x in g)==['']+['403']*4+['418']*2
print('OK · 3 I parciales y 1 P · 794/2346 · 1552 pendientes · 282 I · 862 filas de piloto · 387 fuentes · 6 cierres y 1 antecedente')
