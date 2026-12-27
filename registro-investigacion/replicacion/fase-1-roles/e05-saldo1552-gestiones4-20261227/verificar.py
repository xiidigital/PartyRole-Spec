"""Verificación local. Sin acceso a proveedores. Instrucciones en README.md."""
import sys,io,json,csv,hashlib,zipfile,re,subprocess,datetime
from pathlib import Path
from zoneinfo import ZoneInfo
from collections import Counter
if not __debug__:raise RuntimeError('No optimizar')
D=Path(__file__).resolve().parent
A='de775649c4c9a0bd2011b89620109a3f6c96888a'
Z='17711bc427f16a706b80bb72f8cbabebe61360834b883e8bb3efb6d7a9d29315'
F='registro-investigacion/replicacion/fase-1-roles/'
C=F+'campana-metadata-e05-pd-1969-local-20261223/'
R=F+'e05-registro-admin1556-401-20261227/registro-1556.csv'
I=C+'inventario-pd-1969.csv'
S=C+'adjudicacion-semantica-1708.csv'
P='registro-investigacion/piloto.csv'
K='02-bibliografia/fuentes.csv'
N='W2741223763 W2800827505 W4415012996 W7156169592'.split()
T='W3047838942 W4311129238 W4408165122 W7128395248 W2750630744 SRC-S-0258'.split()
NOTAS=['El resumen previo trata monitorización clínica. La colaboración entre agentes no acredita una regla de asignación de rol.',
'La asignación distribuida de tareas exige distinguir tarea de papel contextual. El resumen no resuelve esa distinción.',
'La unidad registrada es el volumen de actas de TRA 2024. La pertinencia del volumen queda indeterminada y ningún capítulo lo sustituye.',
'La contribución con DOI propio terminado en _14 trata el papel institucional en infraestructura de IA. No trasladar el fallo previo de acceso al volumen ni inferir una relación formal.']
def sha(b):return hashlib.sha256(b).hexdigest()
def filas(b):return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig'))))
def rows(n):return filas((D/n).read_bytes())
def render(rs):
 f=io.StringIO();w=csv.DictWriter(f,fieldnames=list(rs[0]),lineterminator='\n');w.writeheader();w.writerows(rs)
 return f.getvalue().encode()
def sel(r,c):return {k:r[k] for k in c.split()}
def git(g,*a):return subprocess.check_output(['git','-C',g,*a])
def get(g,p):return git(g,'show',A+':'+p)
def local(t):return datetime.datetime.fromisoformat(t).astimezone(ZoneInfo('America/Mexico_City')).isoformat()
def recibo(k):return (D/'recibos'/(k+'.json')).read_bytes()
def ledger(r):
 k=r['clave'];i=N.index(k);b=recibo(k);j=json.loads(b)
 assert j['W']==k and j['doi']==r['DOI'] and j['url_sha256']==r['url_sha256']
 assert j['metodo']=='GET' and j['http']==[403,503,503,503][i] and j['tipo']=='text/html'
 assert j['estado']=='HTTP_'+str(j['http']) and j['bytes']==[6154,8739,8739,8739][i] and re.fullmatch('[0-9a-f]{64}',j['sha256'])
 assert j['inicio']<j['fin']
 return dict(W=k,DOI=r['DOI'],unidad=r['unidad'],version_indice=r['version'],licencia_indice=r['licencia'],url_sha256=r['url_sha256'],fecha_hora=local(j['inicio']),fin=local(j['fin']),metodo='GET',intentos=1,http=j['http'],tipo=j['tipo'],bytes=j['bytes'],respuesta_sha256=j['sha256'],recibo_sha256=sha(b),original='NO_OBTENIDO',version_original='ND',licencia_original='ND',paginas='ND',lectura='RESUMEN_PREVIO_SIN_NUEVO_TEXTO',estado_previo='P',propuesta='MANTENER_P',dictamen_nuevo=0,accion='NO_REINTENTAR',motivo=NOTAS[i],registro_sem=r['registro_sem'],segunda_lectura='PENDIENTE_SIN_ORIGINAL')
def proyectar(g,z):
 assert sha(Path(z).read_bytes())==Z
 with zipfile.ZipFile(z) as arch:
  def entrada(n):return filas(arch.read('out/'+n+'.csv'))
  saldo=entrada('saldo-1552');q=entrada('cola-condicional');alt=entrada('alternativas-con-antecedentes');rutas=entrada('rutas-oa')
 a={r['identidad']:(i,r) for i,r in enumerate(filas(get(g,R)),2)}
 def ficha(r):
  i,u=a[r['clave']]
  return dict(**sel(r,'clave W DOI unidad fecha_indice version licencia url_sha256 raw git_blob raw_sha256 puntero'),registro_admin=i,registro_sem=u['registro_sem'],registro_inventario=u['registro_inventario'],antecedente=r['antecedente'].split(' | ')[1],situacion_previa=r['estado_clave'],gestion_actual='INTENTO_UNICO_NO_REPETIR' if r['clave'] in N else 'RESERVA_SIN_CONSULTA')
 q=[ficha(r) for r in q];alt=[ficha(r) for r in alt]
 f=[]
 for x in saldo:
  k=x['clave'];i,u=a[k]
  f.append(dict(**sel(x,'clave estado cohorte gestion n_objetos pdf_oa publicada_CC aceptada estado_auditoria'),registro_admin=i,resultado_actual=('HTTP_403' if k==N[0] else 'HTTP_503') if k in N else ('ALTERNATIVA_CON_ANTECEDENTE' if k in T else 'SIN_GESTION_NUEVA')))
 r=[sel(x,'clave version licencia tipo url_sha256 raw_sha256 puntero coincidencia_estricta') for x in rutas]
 return {'saldo-1552.csv':f,'ubicaciones-oa-570.csv':r,'rutas-4.csv':q,'alternativas-6.csv':alt,'gestiones-4.csv':[ledger(x) for x in q]}
def insumos(g,q):
 paths=[K,P,I,S,R,'01-protocolo-investigacion/protocolo-investigacion.md','01-protocolo-investigacion/enmiendas.md']+[
  F+'campana-metadata-e05-pd-1969-local-20261223/responses/raw/DOI-LIST-01.json',
  F+'campana-metadata-e05-pd-1969-local-20261223/responses/raw/DOI-LIST-02.json',
  F+'campana-metadata-e05-pd-1969-local-20261223/responses/raw/DOI-LIST-03.json',
  F+'campana-metadata-e05-pd-1969-local-20261223/responses/raw/OPENALEX-ID-01.json',
  F+'campana-metadata-e05-pd-1969-local-20261223/responses/raw/OPENALEX-ID-02.json',
  F+'campana-metadata-e05-pd-1969-local-20261223/responses/raw/OPENALEX-ID-03.json',
  F+'campana-metadata-e05-pd-1969-local-20261223/responses/raw/OPENALEX-ID-04.json',
  F+'campana-metadata-e05-pd-1969-local-20261223/responses/raw/OPENALEX-ID-05.json',
  F+'campana-metadata-e05-pd-1969-local-20261223/responses/raw/OPENALEX-ID-06.json',
  F+'campana-metadata-e05-pd-1969-local-20261223/responses/raw/OPENALEX-ID-07.json',
  F+'campana-metadata-e05-pd-1969-local-20261223/responses/raw/OPENALEX-ID-08.json',
  F+'campana-metadata-e05-pd-1969-local-20261223/responses/raw/OPENALEX-ID-09.json',
  F+'campana-metadata-e05-pd-1969-local-20261223/responses/raw/OPENALEX-ID-10.json',
  F+'campana-metadata-e05-pd-1969-local-20261223/responses/raw/OPENALEX-ID-11.json',
  F+'campana-metadata-e05-pd-1969-local-20261223/responses/raw/OPENALEX-ID-12.json',
  F+'campana-metadata-e05-pd-1969-local-20261223/responses/raw/OPENALEX-ID-13.json',
  F+'campana-metadata-e05-pd-1969-local-20261223/responses/raw/OPENALEX-ID-14.json',
  F+'campana-metadata-e05-pd-1969-local-20261223/responses/raw/OPENALEX-ID-15.json',
  F+'citas-entrantes-r4-20261220/acceso-texto-completo-p.json',
  F+'consultas-modelado-conceptual-20261218/openalex_role_conceptual_modeling_page1.json',
  F+'consultas-modelado-conceptual-20261218/openalex_role_conceptual_modeling_page2.json'
 ]
 return [dict(ruta=p,blob=git(g,'rev-parse',A+':'+p).decode().strip(),sha256=sha(get(g,p))) for p in sorted(set(paths))]
def cotejar(g,r,u,v,t):
 k=r['clave']
 assert k==u['identidad']==v['identidad']==t['identidad']
 assert u['estado_cientifico']==t['decision_semantica']=='P' and u['registro_sem']==r['registro_sem'] and u['registro_inventario']==r['registro_inventario']
 assert r['raw'].startswith(C+'responses/raw/') and r['git_blob']==git(g,'rev-parse',A+':'+r['raw']).decode().strip()
 b=get(g,r['raw']);assert r['raw_sha256']==sha(b)==t['sha256_respuesta']
 m=re.fullmatch(r'\$\.results\[(\d+)\]\.locations\[(\d+)\]',r['puntero']);assert m
 x=json.loads(b)['results'][int(m[1])];l=x['locations'][int(m[2])]
 assert x['id'].split('/')[-1]==r['W']==t['id_openalex_respuesta'] and not t['alias_a_superviviente']
 assert x['doi'].lower().split('doi.org/')[-1]==r['DOI']==v['doi'].lower().split('doi.org/')[-1]
 assert x['title']==v['titulo'] and x['type']==r['unidad'] and x['publication_date']==r['fecha_indice']<='2026-12-12'
 assert l['is_oa'] is True and l['version']==r['version']=='publishedVersion' and l['license']==r['licencia'] and l['license_id'].endswith('/'+r['licencia'])
 assert sha(l['pdf_url'].encode())==r['url_sha256'] and l['landing_page_url'].lower().split('doi.org/')[-1]==r['DOI']
 if k in N:assert u['cierre_administrativo']=='NO_CIERRE_ACCESO' and r['gestion_actual']=='INTENTO_UNICO_NO_REPETIR'
 else:assert k in T and r['gestion_actual']=='RESERVA_SIN_CONSULTA'
def comprobar_ubicaciones(g,r,v,t,s):
 index={x['identidad']:x for x in v}
 claves={x['clave'] for x in s}
 ws={};ds={}
 for k in claves-index.keys():
  if k.startswith("W"):ws.setdefault(k,set()).add(k)
 for k in claves & index.keys():
  w=index[k]['id_openalex'] or (k if k.startswith('W') else '')
  if w:ws.setdefault(w,set()).add(k)
  d=index[k]['doi'].lower().split('doi.org/')[-1]
  if d:ds.setdefault(d,set()).add(k)
 datos={};todos=set()
 for ins in rows('insumos.csv'):
  if not ins['ruta'].endswith('.json'):continue
  raw=json.loads(get(g,ins['ruta']))['results'];datos[ins['sha256']]=raw
  for x in raw:
   w=(x.get('id') or x.get('openalex_id') or '').split('/')[-1]
   d=(x.get('doi') or '').lower().split('doi.org/')[-1]
   for k in ws.get(w,set())|ds.get(d,set()):
    for l in x.get('locations') or []:
     if l.get('is_oa') is True and l.get('pdf_url'):
      todos.add((k,sha(l['pdf_url'].encode()),l.get('version') or '',l.get('license') or ''))
 assert len(datos)==21
 obs={(x['clave'],x['url_sha256'],x['version'],x['licencia']) for x in r}
 assert len(obs)==570 and obs==todos,(len(obs),len(todos),len(obs-todos),len(todos-obs))
 for x in r:
  m=re.fullmatch(r'\$\.results\[(\d+)\]\.locations\[(\d+)\]',x['puntero']);assert m
  obra=datos[x['raw_sha256']][int(m[1])];l=obra['locations'][int(m[2])]
  w=(obra.get('id') or obra.get('openalex_id') or '').split('/')[-1]
  d=(obra.get('doi') or '').lower().split('doi.org/')[-1]
  assert x['clave'] in ws.get(w,set())|ds.get(d,set())
  assert l['is_oa'] is True and sha(l['pdf_url'].encode())==x['url_sha256']
  assert (l.get('version') or '')==x['version'] and (l.get('license') or '')==x['licencia']
  tipo='CC' if x['version']=='publishedVersion' and x['licencia'].startswith('cc') else 'AUTOR' if x['version'] in ('acceptedVersion','submittedVersion') else 'OTRA'
  assert tipo==x['tipo']
def validar(g,z=None):
 H={r[66:]:r[:64] for r in (D/'SHA256SUMS').read_text().splitlines()}
 assert set(H)=={str(p.relative_to(D)) for p in D.rglob('*') if p.is_file() and p.name!='SHA256SUMS' and '__pycache__' not in p.parts}
 for n,h in H.items():assert sha((D/n).read_bytes())==h,n
 q=rows('rutas-4.csv');alt=rows('alternativas-6.csv');s=rows('saldo-1552.csv');r=rows('ubicaciones-oa-570.csv')
 assert [x['clave'] for x in q]==N and [x['clave'] for x in alt]==T and not set(N)&set(T)
 assert len({x['url_sha256'] for x in q+alt})==10
 assert render(insumos(g,q+alt))==(D/'insumos.csv').read_bytes()
 assert git(g,'rev-parse',A+':'+P).strip()==b'91551534127f10ebd84d30ceae50099d67da73ae'
 assert git(g,'rev-parse',A+':'+K).strip()==b'69edd94dc2f158dae885bb6c32cea162d924d03d'
 a=filas(get(g,R));pi=filas(get(g,P));v=filas(get(g,I));t=filas(get(g,S))
 assert [len(x) for x in [a,pi,v,t]]==[1556,862,1969,1708]
 comprobar_ubicaciones(g,r,v,t,s)
 removidos={x['identidad'] for x in a}&{x['id'] for x in pi if (x['etapa2'] or x['etapa1']) in ('I','D','E1','E2')}
 assert removidos==set('W3135312249 W2972375652 W4320492242 W7239510002'.split())
 assert [x['clave'] for x in s]==[x['identidad'] for x in a if x['identidad'] not in removidos]
 assert Counter(x['estado'] for x in s)=={'P':1541,'A':11}
 assert len(r)==570 and Counter(x['tipo'] for x in r)==dict(CC=136,AUTOR=308,OTRA=126)
 assert len({x['clave'] for x in r})==466 and len({x['clave'] for x in r if x['tipo']=='CC'})==122
 for x in s:
  u=a[int(x['registro_admin'])-2]
  assert (u['identidad'],u['estado_cientifico'],u['estado_gestion'])==(x['clave'],x['estado'],x['gestion'])
  y=[j for j in r if j['clave']==x['clave']]
  assert [int(x[n]) for n in ('pdf_oa','publicada_CC','aceptada')]==[len(y),sum(j['tipo']=='CC' for j in y),sum(j['version']=='acceptedVersion' for j in y)]
 for x in q+alt:
  cotejar(g,x,a[int(x['registro_admin'])-2],v[int(x['registro_inventario'])-2],t[int(x['registro_sem'])-2])
  assert any(all(x[k]==y[k] for k in ('clave','url_sha256','version','licencia','raw_sha256','puntero')) and y['coincidencia_estricta']=='1' for y in r)
 assert (D/'gestiones-4.csv').read_bytes()==render([ledger(x) for x in q])
 assert all(ledger(x)['fin']<ledger(y)['fecha_hora'] for x,y in zip(q,q[1:]))
 assert len(list((D/'recibos').glob('*.json')))==4
 neg='W DOI version licencia url_sha256 raw_sha256 unidad fecha_indice puntero gestion_actual'.split()
 x=q[0]
 for k in neg:
  try:cotejar(g,dict(x,**{k:'X'}),a[int(x['registro_admin'])-2],v[int(x['registro_inventario'])-2],t[int(x['registro_sem'])-2])
  except AssertionError:continue
  raise ValueError(k)
 if z:
  for n,rs in proyectar(g,z).items():assert render(rs)==(D/n).read_bytes(),n
 print('OK',len(H),'huellas,',len(rows('insumos.csv')),'insumos Git, 1552 claves, 570 ubicaciones, 4 intentos, 6 reservas, 10 negativos, reproyección',bool(z))
if __name__=='__main__':validar(*sys.argv[1:])
