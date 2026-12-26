#!/usr/bin/env python3
"""Enumera bibliografías de manifestaciones exactas, sin consultar índices externos."""
import argparse,csv,hashlib,io,json,re,subprocess,xml.etree.ElementTree as ET
from pathlib import Path
P=argparse.ArgumentParser()
for arg in ('toy','jats','merrell','inventory','catalog','pilot','cruce','sem','out'):P.add_argument('--'+arg,required=True,type=Path)
P.add_argument('--include-merrell',action='store_true')
a=P.parse_args()
def readcsv(p):
 return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def blob(p):
 b=p.read_bytes();return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
anchor={'toy':'9e3de0a0cd3fd4430798d6b19f4b09c9f9060ced','jats':'982e26bd706549a46590b8be03f813cef4394083','merrell':'bad9c7ac9c63664fa13b5d02bd036b746654ec45','inventory':'f281d75879a8c94e7334468c3f952f7e4f6a0953','cruce':'bea40bd227a787525771af0dda9c517fa8bf1cad','sem':'7999906fc1e023f3b74896f4283880a66cc30673'}
for k,s in anchor.items():assert blob(getattr(a,k))==s,k
pilot={r['id']:r for r in readcsv(a.pilot)}
assert pilot['W3003391406']['etapa2']=='I'
assert pilot['SRC-0179']['etapa2']=='I'
if a.include_merrell:assert pilot['SRC-0190']['etapa2']=='I'
cat={r['id']:r for r in readcsv(a.catalog)}
inv=readcsv(a.inventory);assert len(inv)==1969
cruce=readcsv(a.cruce);sem=readcsv(a.sem)
def normdoi(s):return re.sub(r'^https?://(?:dx\.)?doi\.org/|^doi\s*:\s*','',s.strip().lower()).strip(' .;,')
def norm(s):return ' '.join(s.split())
def stage(i):return (pilot[i]['etapa2'] or pilot[i]['etapa1']) if i in pilot else 'SIN_FILA_PILOTO'
rows=[]
def row(source,catid,ordinal,locator,txt,dois=()):
 ds=sorted(set(normdoi(d) for d in dois if d))
 cm=sorted({k for k,v in cat.items() if normdoi(v['doi']) in ds})
 im=sorted({v['identidad'] for v in inv if normdoi(v['doi']) in ds})
 arc=sorted({v['openalex_id'] for v in cruce if normdoi(v['doi']) in ds and v['openalex_id']}); se=sorted({v['identidad'] for v in sem if ds and (normdoi(v['doi_esperado']) in ds or normdoi(v['doi_respuesta_primario']) in ds)})
 rows.append(dict(origen_I=source,fuente_catalogo=catid,ordinal=ordinal,localizador=locator,entrada_bibliografica=norm(txt),dois_literales=';'.join(ds),coincidencias_DOI_catalogo=';'.join(cm),coincidencias_DOI_inventario=';'.join(im),coincidencias_DOI_cruce364=';'.join(arc),coincidencias_DOI_sem1708=';'.join(se),estado_en_piloto_por_identidad=';'.join(f'{x}:{stage(x)}' for x in sorted(set(cm+im+arc+se))),limite='Entrada de bibliografía de la manifestación; no acredita cita en cuerpo, equivalencia de edición ni selección.'))
def pdfrefs(path,source,catid,pat,n,stop=None):
 text=subprocess.check_output(['pdftotext','-raw',str(path),'-']).decode()
 refs_start=re.search(r'(?m)^References\s*$',text)
 assert refs_start
 end=text.find(stop,refs_start.end()) if stop else len(text)
 assert end>=0
 part=text[refs_start.end():end]
 matches=list(re.finditer(pat,part,re.M))
 assert [int(x.group(1)) for x in matches]==list(range(1,n+1)),[x.group(1) for x in matches]
 for j,m in enumerate(matches):
  start=refs_start.end()+m.start(); page=text.count('\f',0,start)+1
  t=part[m.end():matches[j+1].start() if j+1<len(matches) else len(part)]
  # remove only whitespace across page boundaries; no title reconstruction
  row(source,catid,j+1,f'página física {page}, referencia {j+1}',t)
pdfrefs(a.toy,'W3003391406','SRC-0012',r'^\[(\d+)\]\s*',44)
xml=ET.parse(a.jats)
refs=xml.findall('.//{*}back/{*}ref-list/{*}ref')
assert len(refs)==43
for i,r in enumerate(refs,1):
 assert r.attrib['id']==f'pone.0141202.ref{i:03d}' and r.find('{*}label').text==str(i)
 c=r.find('{*}mixed-citation')
 assert c is not None
 doi=[(x.text or '') for x in c.findall('.//{*}pub-id') if x.attrib.get('pub-id-type')=='doi']
 row('SRC-0179','SRC-0179',i,r.attrib['id'],''.join(c.itertext()),doi)
if a.include_merrell:pdfrefs(a.merrell,'SRC-0190','SRC-0190',r'^(\d{1,2})\.\s+',17,'Response to Reviewers')
# Six explicitly cotejados in Toyoshima; catalogue matches not selection, no title-only automation.
bridges=[(3,'SRC-0013','Almeida, Guizzardi, Santos Jr.; 2009; EIS 3(3) 253–277'),(5,'SRC-0172','Boella/van der Torre; DALT 2006; LNCS 4327 78–88'),(10,'SRC-0001','Steimann 2000 DKE 35(1) 83–106; variation Modeling/Modelling'),(11,'SRC-0014','Toyoshima 2018 JOWO CEUR 2205; not the 2021 paper'),(30,'SRC-0145','Vieu, Borgo, Masolo FOIS 2008 pp.121–134'),(36,'SRC-0011','Steimann 2007 Applied Ontology 2(2) 89–103')]
assert all(k in cat for _,k,_ in bridges)
def catalog_alias(k):
 d=normdoi(cat[k]['doi']);return sorted({v['openalex_id'] for v in cruce if d and normdoi(v['doi'])==d and v['openalex_id']})
bs=[dict(origen_I='W3003391406',ordinal=i,candidato_catalogo=k,titulo_catalogo=cat[k]['title'],doi_catalogo=cat[k]['doi'],cotejo_explicito=why,estado_directo_en_piloto=stage(k),alias_W_cruce364=';'.join(catalog_alias(k)),estado_por_alias=';'.join(f'{w}:{stage(w)}' for w in catalog_alias(k)),limite='Coincidencia bibliográfica con ficha por autor, año, sede y paginación; no decisión nueva ni equivalencia de manifestaciones.') for i,k,why in bridges]
assert len(rows)==(104 if a.include_merrell else 87)
a.out.mkdir(parents=True,exist_ok=True)
for filename,data in [('enumeracion-rodante.csv',rows),('enlaces-catalogo-cotejados.csv',bs)]:
 with (a.out/filename).open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
res={'corte_historico_198_conservado':True,'fuentes_nuevas_con_bibliografia_completa':3 if a.include_merrell else 2,'entradas':len(rows),'toyoshima':44,'telang':43,'merrell':17 if a.include_merrell else 0,'doi_literales_jats':sum(bool(r['dois_literales']) for r in rows),'entradas_DOI_catalogo':sum(bool(r['coincidencias_DOI_catalogo']) for r in rows),'entradas_DOI_inventario':sum(bool(r['coincidencias_DOI_inventario']) for r in rows),'entradas_DOI_cruce364':sum(bool(r['coincidencias_DOI_cruce364']) for r in rows),'entradas_DOI_sem1708':sum(bool(r['coincidencias_DOI_sem1708']) for r in rows),'enlaces_bibliograficos_catalogo_toy':len(bs),'no_nuevas_decisiones':True,'no_recibos_nuevos':True}
(a.out/'resumen.json').write_text(json.dumps(res,ensure_ascii=False,indent=2)+'\n')
print(res)
