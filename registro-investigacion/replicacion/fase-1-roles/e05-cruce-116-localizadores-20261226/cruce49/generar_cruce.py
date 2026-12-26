#!/usr/bin/env python3
import argparse, csv, hashlib, io, pathlib, re, subprocess, unicodedata
from collections import Counter
P=pathlib.Path(__file__).resolve().parent
BASE_SHA="07758c3e0a2faa41903cbebbca98fdd24c1eb8db"
def rows_bytes(data,delimiter=','):
    return list(csv.DictReader(io.StringIO(data.decode('utf-8'),newline=''),delimiter=delimiter))
def git_hash_bytes(data):
    return hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()
def sha(data):return hashlib.sha256(data).hexdigest()
parser=argparse.ArgumentParser(description="Verifica los 49 localizadores y su cruce contra el corte #384, sin red.")
parser.add_argument('--base',type=pathlib.Path,help='Raíz del checkout o exportación exacta del corte #384; omitido, usa git show del commit fijado.')
parser.add_argument('--original-ceur',type=pathlib.Path,help='PDF privado opcional para comprobar los mismos bytes del original CEUR.')
parser.add_argument('--original-tr',type=pathlib.Path,help='PDF privado opcional del informe técnico.')
parser.add_argument('--original-aamas',type=pathlib.Path,help='PDF privado opcional de las actas AAMAS.')
args=parser.parse_args()
sources={
'W2574801296':(args.original_ceur,'3fbab81c991188425e9f53cc50626f315d4127f499f473b070b0bf5c8c0ba801'),
'W2183829215':(args.original_tr,'2f5739261b9d84f100d647e3bfeabc491a59940f05217b0e7f7215a011d4a7b8'),
'W28160164':(args.original_aamas,'ad4e1b1790124d1878f00ff1588d7618ac068154df95d8354edf8014ee0eb7b3')}
verified_originals=[]
for ident,(path,h) in sources.items():
    if path is not None:
        assert sha(path.read_bytes())==h, f'Original no coincide con SHA-256 registrado: {ident}'
        verified_originals.append(ident)
inputs={
'pilot':('registro-investigacion/piloto.csv','3b71ceaaf3f72377bdfae2947defab404a846f8d'),
'catalog':('02-bibliografia/fuentes.csv','a8ed186dafad6dcd5cea146f4a5324876a0fa764'),
'inv':('registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv','f281d75879a8c94e7334468c3f952f7e4f6a0953'),
'sem':('registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/adjudicacion-semantica-1708.csv','7999906fc1e023f3b74896f4283880a66cc30673')}
def load_input(key):
    path,h=inputs[key]
    if args.base is None:
        data=subprocess.check_output(['git','show',f'{BASE_SHA}:{path}'])
    else:
        data=(args.base/path).read_bytes()
    assert git_hash_bytes(data)==h,f'Blob distinto del corte esperado: {path}'
    return rows_bytes(data)
p,c,i,s=[load_input(k) for k in ('pilot','catalog','inv','sem')]
source_tsv=(P/'referencias.tsv').read_bytes()
assert sha(source_tsv)=='32d5169239e8b59a007926cf6b0bf33b4e5322cf3c35c87e7f08d1fe38f287e8','TSV de localizadores difiere de la transcripción cotejada.'
refs=rows_bytes(source_tsv,'\t')
assert len(refs)==len({(r['origin'],r['ordinal']) for r in refs})==49
assert Counter(r['origin'] for r in refs)=={'W2574801296':22,'W2183829215':21,'W28160164':6}
# Record number counts logical CSV rows from header=1, not physical lines in multiline fields.
pidx={r['id']:(n,r) for n,r in enumerate(p,2)}
cidx={r['id']:(n,r) for n,r in enumerate(c,2)}
sidx={r['identidad']:(n,r) for n,r in enumerate(s,2)}
iidx={r['identidad']:(n,r) for n,r in enumerate(i,2)}
assert pidx['10.1017/s0269888905000317'][0]==279 and pidx['10.1017/s0269888905000317'][1]['etapa2']=='I'
assert pidx['W28160164'][0]==775 and pidx['W28160164'][1]['etapa2']=='I'
assert cidx['SRC-0343'][0]==327 and cidx['SRC-0343'][1]['status']=='I parcial etapa 2'
def p_source(w):
    sn,sr=sidx[w]; inn,ir=iidx[w]; assert sr['doi_respuesta_primario'].lower()==ir['doi'].lower()
    assert w not in pidx
    doi=sr['doi_respuesta_primario'].lower()
    if doi: assert doi not in pidx and 'doi:'+doi not in pidx
    return f'sem registro {sn}; inventario registro {inn}; {sr["archivo_json"]}; {sr["fuente_fila"]}',sr['doi_respuesta_primario']
H='piloto main registro 279; adjudicación #247 SRC-S-0995; edición vol19(4), 2004; DOI 10.1017/s0269888905000317; la copia I es autorial mayo 2005, no VOR.'
L='piloto main registro 775; catálogo main registro 327 SRC-0343; sem registro 1031; inventario registro 603.'
matches={}
def add(o,n,state,w,doi,evidence,why,alternate=''):
    matches[(o,str(n))]=dict(resultado_cruce=state,destino_w_o_clave=w,doi_destino_archivado=doi,fuente_destino=evidence,criterio=why,alternativa_reservada=alternate)
for n,w in [(2,'W2211931215'),(5,'W2145548735'),(6,'W259864207')]:
    ev,doi=p_source(w);add('W2574801296',n,'IDENTIDAD_P',w,doi,ev,'Título normalizado, autores y año concordantes; DOI solo en archivo, no impreso; no estado definitivo en piloto.')
ev,doi=p_source('W1602036692');add('W2183829215',21,'IDENTIDAD_P','W1602036692',doi,ev,'Título, autores y año concordantes; sin DOI en referencia ni archivo.')
for o,n in [('W2574801296',13),('W28160164',3)]:
    add(o,n,'IDENTIDAD_I','10.1017/s0269888905000317','10.1017/s0269888905000317',H,'Título, año y volumen/número editoriales coincidentes con adjudicación documentada. Identidad bibliográfica, no identidad binaria ni transferencia de recibo.')
add('W2183829215',9,'PROBABLE_I_RESERVA','10.1017/s0269888905000317','10.1017/s0269888905000317',H,'Título, revista, número y páginas concordantes con otras referencias; año impreso aquí 2005 vs edición editorial archivada 2004. No acreditar enlace exacto ni confundir manuscrito con VOR.')
add('W2183829215',13,'IDENTIDAD_I','W28160164','',L,'Título base y autores/año/páginas 1329–1330 coinciden con la copia exacta de actas incluida; sufijo Extended Abstract omitido en referencia.', 'W133077321 (sem registro 456, DOI 10.65109/nquk2649 no impreso); no acreditar segunda identidad ni D.')
ev,doi=p_source('W2144804481');add('W2183829215',17,'PROBABLE_P_RESERVA','W2144804481',doi,ev,'Título y autores concordantes; cita año 2008, fecha registrada 2007. DOI no impreso ni equivalencia de edición acreditada.')
ev,doi=p_source('W113276989');add('W28160164',2,'PROBABLE_P_RESERVA','W113276989',doi,ev,'Título/año concordantes, pero archivo incluye Victor Lesser y Bryan Horling, mientras referencia identifica solo a B. Horling. No inferir autoría/advisor.')
ev,doi=p_source('W2144804481');add('W28160164',5,'PROBABLE_P_RESERVA','W2144804481',doi,ev,'Mismos autores y título relacionado, pero referencia indica TR 07-43, 2007; destino es artículo con DOI. No equivaler manifestaciones ni acreditar cita.')
# Comprueba explícitamente el criterio de los cuatro destinos P y los enlaces I;
# una puntuación de similitud no sustituye estas comprobaciones.
def norm(text):
    return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',text.lower()).encode('ascii','ignore').decode())
def surnames(authors):
    return [norm(a.strip().split()[-1]) for a in authors.split(';') if a.strip()]
ridx={(r['origin'],r['ordinal']):r for r in refs}
for key,m in matches.items():
    r=ridx[key]
    d=m['destino_w_o_clave']
    if m['resultado_cruce']=='IDENTIDAD_P':
        candidate=sidx[d][1]
        assert norm(r['title'])==norm(candidate['titulo_respuesta'])
        assert surnames(r['authors'])==surnames(candidate['autores_respuesta'])
        assert r['year']==candidate['fecha_publicacion_respuesta'][:4]
    elif m['resultado_cruce']=='IDENTIDAD_I' and d=='W28160164':
        candidate=cidx['SRC-0343'][1]
        assert norm(r['title'])==norm(candidate['title'].replace(' (Extended Abstract)',''))
        assert surnames(r['authors'])==surnames(candidate['authors'])
        assert r['year']==candidate['year']=='2009'
        assert '1329–1330' in r['locator'] and '1329–1330' in pidx[d][1]['motivo']
    elif m['resultado_cruce']=='IDENTIDAD_I':
        assert norm(r['title']) in norm(pidx[d][1]['motivo'])
        assert r['year']=='2004' and '2004' in pidx[d][1]['motivo']
assert ridx[('W2183829215','9')]['year']=='2005'
assert ridx[('W2183829215','17')]['year']!=sidx['W2144804481'][1]['fecha_publicacion_respuesta'][:4]
assert surnames(ridx[('W28160164','2')]['authors'])!=surnames(sidx['W113276989'][1]['autores_respuesta'])
assert 'Technical Report 07-43' in ridx[('W28160164','5')]['locator']
assert sidx['W2144804481'][1]['tipo_respuesta']=='article'

out=[]
for r in refs:
    k=(r['origin'],r['ordinal'])
    if r['status']=='RESERVA_SEGURIDAD':
        found=dict(resultado_cruce='RESERVA_SEGURIDAD',destino_w_o_clave='',doi_destino_archivado='',fuente_destino='',criterio='Solo ordinal y página; metadatos específicos e investigación omitidos.',alternativa_reservada='')
    else:
        found=matches.get(k,dict(resultado_cruce='SIN_CLAVE_EXACTA',destino_w_o_clave='',doi_destino_archivado='',fuente_destino='',criterio='No se encontró identidad cotejable en los cuatro insumos; no prueba inexistencia ni falta de cita.',alternativa_reservada=''))
    r={k:v for k,v in r.items() if k!='status'}
    r.update(clave_impresa='TR 07-43' if k==('W28160164','5') else '',doi_impreso='',sha256_original=sources[r['origin']][1],**found)
    out.append(r)
assert Counter(r['resultado_cruce'] for r in out)=={'IDENTIDAD_I':3,'IDENTIDAD_P':4,'PROBABLE_I_RESERVA':1,'PROBABLE_P_RESERVA':3,'RESERVA_SEGURIDAD':3,'SIN_CLAVE_EXACTA':35}
# La comprobación es de solo lectura. Se genera en memoria y se compara byte a byte;
# no se toca el CSV publicado aunque haya diferencias.
buffer=io.StringIO(newline='')
w=csv.DictWriter(buffer,fieldnames=list(out[0]))
w.writeheader();w.writerows(out)
generated=buffer.getvalue().encode('utf-8')
expected=(P/'cruce-49-localizadores.csv').read_bytes()
assert sha(expected)=='7e296a45e2ba321c022e0a731584ddfd9687aa6064d45b181ca5c40ece02334e','CSV publicado difiere del resultado fijado.'
assert generated==expected,'El cruce regenerado no coincide byte a byte con el CSV publicado.'
assert len(rows_bytes(expected))==49
for r in out:
    if r['resultado_cruce']=='RESERVA_SEGURIDAD':
        assert r['title']=='[reservado]' and not r['authors'] and not r['year'] and not r['locator']
        assert not r['destino_w_o_clave'] and not r['doi_destino_archivado'] and not r['alternativa_reservada']
print('OK: cuatro artefactos base exactos, TSV exacto, 49 localizadores, CSV regenerado byte a byte.')
print('Disposición:',dict(Counter(r['resultado_cruce'] for r in out)))
print('Originales comprobados opcionalmente:',', '.join(verified_originals) if verified_originals else 'ninguno; no requeridos para reproducir el cruce de metadatos.')
