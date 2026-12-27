#!/usr/bin/env python3
"""Tipología evidencial estática de los objetos documentales existentes; no ejecuta productos."""
import argparse,collections,csv,hashlib,io,json,pathlib,re
H=pathlib.Path(__file__).resolve().parent
basepaths={
 'm400':'registro-investigacion/replicacion/119-contraste-primario-seis-20261226/manifest-copias-aptas.csv',
 'm405':'registro-investigacion/replicacion/119-contraste-pinned-delta-20261227/manifest-copias.csv',
 'd400':'registro-investigacion/replicacion/119-contraste-primario-seis-20261226/matriz-documental.csv',
 'd405':'registro-investigacion/replicacion/119-contraste-pinned-delta-20261227/matriz-delta.csv'}
expected_blobs={'m400':'34c045d8377d3964a61f2e0d69e71fde4b2bff7a','m405':'ab41047caf2125999d6d39aa00c0f25d97a19099','d400':'2970034dd8b364ba581160afbd567449555978f0','d405':'97e0152b91c3632fca2c7fea866a345b81f1e0de'}
sha=lambda b:hashlib.sha256(b).hexdigest()
blob=lambda b:hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def table(b):return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig'),newline='')))
def csvbytes(rows):
 s=io.StringIO(newline='');w=csv.DictWriter(s,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows);return s.getvalue().encode()
def rx(lines,expr):
 for n,l in enumerate(lines,1):
  if re.search(expr,l,re.I):return n
 raise AssertionError(expr)
def classify(s,p,b):
 name=p.rsplit('/',1)[-1];ls=b.decode('utf-8').splitlines()
 if name.upper() in ('LICENSE','LICENSE.TXT','NOTICE.TXT'):
  return ('LICENCIA_AVISO','DERECHOS_DOCUMENTALES',1,min(5,len(ls)),'Licencia/aviso de distribución del artefacto; conservar atribución.','No demuestra capacidad, conformidad o derechos de otra versión.')
 if s=='SRC-0393':
  n=rx(ls,r'RFC 2119')
  return ('TEXTO_ESPECIFICACION','NORMATIVIDAD_POR_CLAUSULA',1,n,'Especificación core v1.0.2; lenguaje normativo acotado por cláusula.','No prueba formato recibido, autenticidad o implementación conforme.')
 if s=='SRC-0394':
  status={'01-flag-evaluation.md':'stable','03-evaluation-context.md':'hardening','06-tracking.md':'experimental'}[name]
  n=rx(ls,r'Status&message='+status)
  return ('TEXTO_ESPECIFICACION','ESTADO_'+status.upper(),7,n,'Sección de especificación v0.9.0 con estado explícito; cada requisito tiene alcance propio.','No extrapolar estabilidad del conjunto ni acreditar SDK/proveedor/conformidad.')
 if s=='SRC-0399' and p.startswith('standards/'):
  n=rx(ls,r'Stability: Stable');assert rx(ls,r'Status of This Memo')>n
  return ('TEXTO_ESPECIFICACION','ESTADO_STABLE_EN_COMMIT',1,7,'Documento de estándar fijado a commit; estabilidad documental declarada.','No es release SPIRE ni acredita conformidad de su implementación.')
 if s=='SRC-0396' and name.endswith('.proto'):
  k='CONTRATO_SERVICIO' if name=='openfga_service.proto' else 'ESQUEMA_MODELO_MENSAJES'
  n=rx(ls,r'^service\s+' if k=='CONTRATO_SERVICIO' else r'^message\s+')
  return (k,'CONTRATO_ESTRUCTURAL' if k=='CONTRATO_SERVICIO' else 'ESQUEMA_ESTRUCTURAL',1,n,'Declaraciones protobuf del contrato API fijado; describe estructura, no salida ejecutada.','No acredita interoperabilidad semántica, decisión observada ni cumplimiento del servidor.')
 if name=='go.mod':
  n=rx(ls,r'github.com/openfga/api/proto.*f153694bfc20')
  return ('DESCRIPTOR_BUILD_DEPENDENCIA','VINCULO_VERSION_EXPLICITO',n,n,'Dependencia declarada del servidor FGA hacia commit API f153694bfc20.','Declaración de dependencia no demuestra compilación, ejecución o conformidad.')
 if name=='pom.xml':
  n=rx(ls,r'<modelVersion>');z=rx(ls,r'<version>26\.8\.4</version>')
  return ('DESCRIPTOR_BUILD_DEPENDENCIA','VERSION_BUILD_DECLARADA',n,z,'POM raíz identifica versión de construcción Keycloak.','No artefacto compilado, norma ni reporte de conformidad.')
 # Documentación de implementación / índice / nota general: título o encabezado que identifica la pieza, sin reproducir instrucciones.
 if s=='SRC-0399': subtype='INTRODUCCION_AL_PROYECTO_ESPECIFICACION'
 elif s=='SRC-0398': subtype='README_PROVEEDOR'
 elif s=='SRC-0400': subtype='DOCUMENTACION_IMPLEMENTACION'
 elif name in ('index.adoc','topics.adoc','events.adoc','assembly-roles-groups.adoc'):subtype='NAVEGACION_DOCUMENTAL'
 elif name=='README.md':subtype='DOCUMENTACION_PROYECTO'
 else:subtype='DOCUMENTACION_IMPLEMENTACION'
 if name.endswith('.adoc'):
  n=next((i for i,l in enumerate(ls,1) if l.startswith('=') or l.startswith('[[')),next(i for i,l in enumerate(ls,1) if l.strip()))
 else:n=next(i for i,l in enumerate(ls,1) if l.strip())
 return ('DOCUMENTACION',subtype,n,n,'Archivo documental contextual o de organización de la documentación; no constituye por sí una norma independiente.','No prueba comportamiento real, cumplimiento, mandato ni autoridad.')
def build(base):
 inputs={};raws={}
 for key,path in basepaths.items():
  b=(base/path).read_bytes();assert blob(b)==expected_blobs[key],key
  inputs[key]={'path':path,'git_blob':blob(b),'sha256':sha(b),'bytes':len(b)};raws[key]=table(b)
 assert len(raws['m400'])==13 and len(raws['m405'])==47
 rr='registro-investigacion/replicacion/119-contraste-pinned-delta-20261227/README.md'
 rb=(base/rr).read_bytes();assert blob(rb)=='173eda8b44d2b2661cbb551cb15b802ce82ae19f'
 rn=rx(rb.decode().splitlines(),r'cinco archivos de docs permanecen fuera')
 inputs['r405']={'path':rr,'git_blob':blob(rb),'sha256':sha(rb),'bytes':len(rb)}
 for key,expected in [('d400',{'C':9,'ND':7,'NA':2}),('d405',{'C':8,'ND':10})]:
  assert collections.Counter(x['estado_documental'] for x in raws[key])==expected and all(x['resultado_h11']=='ND' for x in raws[key])
 out=[]
 for key in ('m400','m405'):
  for idx,x in enumerate(raws[key],1):
   if key=='m400':
    src=x['catalogo_id'];repo=x['repositorio'];up=x['ruta_origen'];path=x['ruta_copia_repo'];ref=x['ref'];bl=x['blob_git_sha1'];lic=x['licencia_ruta_repo']
   else:
    src=x['comparador'][:8];repo=x['repo'];up=x['ruta_upstream'];path=x['ruta_copia'];ref=x['version'];bl=x['git_blob'];lic=x['licencia_copia']
   b=(base/path).read_bytes();assert blob(b)==bl and len(b)==int(x['bytes']) and sha(b)==x['sha256'] and x['licencia']=='Apache-2.0',path
   kind,sub,l1,l2,allowed,limit=classify(src,up,b);ls=b.decode('utf-8').splitlines();assert 1<=l1<=l2<=len(ls)
   anchor=sha('\n'.join(ls[l1-1:l2]).encode())
   out.append(dict(SRC=src,origen=key,registro_manifiesto=idx,repo=repo,revision=ref,commit=x['commit'],ruta_upstream=up,ruta_repo=path,blob_git=bl,sha256=sha(b),bytes=len(b),licencia=x['licencia'],ruta_licencia=lic,clase=kind,subtipo=sub,lineas=f'{l1}-{l2}',sha256_ancla_utf8=anchor,afirmacion_admisible=allowed,limite=limit,conformidad='ND',H11='ND'))
 assert len(out)==len({x['ruta_repo'] for x in out})==60 and len({x['SRC'] for x in out})==8
 counts=dict(collections.Counter(x['clase'] for x in out))
 assert counts=={'LICENCIA_AVISO':9,'TEXTO_ESPECIFICACION':8,'ESQUEMA_MODELO_MENSAJES':2,'CONTRATO_SERVICIO':1,'DESCRIPTOR_BUILD_DEPENDENCIA':2,'DOCUMENTACION':38},counts
 # Vínculos: no convertir declaración de dependencia en conformidad. No buscar dinámicamente los enlaces no fijados.
 def row_for(src,suffix):
  t=[x for x in out if x['SRC']==src and x['ruta_upstream']==suffix];assert len(t)==1;return t[0]
 fg=row_for('SRC-0395','go.mod');api=row_for('SRC-0396','openfga/v1/openfga_service.proto');assert api['commit'].startswith('f153694bfc20');assert 'f153694bfc20' in (base/fg['ruta_repo']).read_text()
 sp=row_for('SRC-0400','README.md');spec=row_for('SRC-0399','standards/SPIFFE_Workload_API.md');sl=(base/sp['ruta_repo']).read_text().splitlines();n=rx(sl,r'SPIRE \(the');assert '/main/' in sl[n-1] and spec['commit'] not in sl[n-1]
 pom=row_for('SRC-0401','pom.xml');doc=row_for('SRC-0401','docs/documentation/README.md');assert pom['commit']==doc['commit']
 opa=row_for('SRC-0398','README.md')
 edges=[{'origen':fg['ruta_repo'],'destino':api['ruta_repo'],'ancla':fg['lineas'],'estado_vinculo':'DEPENDENCIA_DECLARADA_COMMIT','limite':'No compilación ni resultado de servidor; conformidad ND.'},
 {'origen':sp['ruta_repo'],'destino':spec['ruta_repo'],'ancla':str(n),'estado_vinculo':'REFERENCIA_DINAMICA_NO_EQUIVALENCIA','limite':'README referencia APIs/spec en main; revisión SPIFFE archivada distinta, sin acreditación de versión conforme.'},
 {'origen':pom['ruta_repo'],'destino':doc['ruta_repo'],'ancla':pom['lineas'],'estado_vinculo':'CO_REVISION_VERSION_BUILD','limite':'Commit compartido, no normatividad ni artefacto ejecutado o conformidad.'},
 {'origen':opa['ruta_repo'],'destino':'NO_INCLUIDO_DOCS_OPA','ancla':rr+':L'+str(rn),'estado_vinculo':'DOCUMENTACION_RESERVADA','limite':'No incorporar docs de licencia reservada ni extrapolar README a toda la plataforma.'}]
 manifest={'commit_base':'ab1cab4c319399e546dabf5b7e5d8e89a6699bb2','insumos':inputs,'archivos':60,'SRC':8,'tipologia':counts,'capacidades_preservadas':{'CE_OF_FGA':{'C':9,'ND':7,'NA':2},'OPA_SPIFFE_SPIRE_KEYCLOAK':{'C':8,'ND':10}},'H11':'ND','conformidad':'ND','limite':'Tipología por artefacto, no capacidad científica o comportamiento. No ejecución. No nuevas fuentes ni modificación de #29, #119, E-05. No implica cierre de entregable4.'}
 return {'ledger-60.csv':csvbytes(out),'vinculos.csv':csvbytes(edges),'manifest.json':(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n').encode()}
p=argparse.ArgumentParser();p.add_argument('--base',type=pathlib.Path,required=True);p.add_argument('--generate',action='store_true');a=p.parse_args()
result=build(a.base)
if a.generate:
 for name,b in result.items():(H/name).write_bytes(b)
else:
 for line in (H/'SHA256SUMS').read_text().splitlines():
  h,name=line.split('  ',1);assert sha((H/name).read_bytes())==h,name
 for name,b in result.items():assert (H/name).read_bytes()==b,name
 print('PASS 60 originales/8 SRC, clases evidenciales y 4 vínculos; matrices 9C/7ND/2NA y8C/10ND preservadas, H11/conformidad ND.')
