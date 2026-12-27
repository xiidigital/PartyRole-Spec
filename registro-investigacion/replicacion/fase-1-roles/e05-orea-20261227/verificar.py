#!/usr/bin/env python3
import pathlib,csv,io,json,hashlib,argparse,re
H=pathlib.Path(__file__).resolve().parent;m=json.loads((H/'manifest.json').read_text())
p=argparse.ArgumentParser();p.add_argument('--base',type=pathlib.Path,required=True);p.add_argument('--combined',action='store_true');p.add_argument('--session',type=pathlib.Path);p.add_argument('--externas',type=pathlib.Path);p.add_argument('--candidate',type=pathlib.Path);p.add_argument('--raw',type=pathlib.Path);p.add_argument('--original',type=pathlib.Path);p.add_argument('--recibo',type=pathlib.Path);a=p.parse_args()
sha=lambda b:hashlib.sha256(b).hexdigest()
blob=lambda b:hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def rows(b):return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig'),newline='')))
def read(k):
 x=m['insumos_git'][k];b=(a.base/x['path']).read_bytes();assert sha(b)==x['sha256'] and blob(b)==x['blob'],k;return b
def check(x,expected):assert sha(x)==expected;return x
for line in (H/'SHA256SUMS').read_text().splitlines():
 h,n=line.split('  ',1);assert sha((H/n).read_bytes())==h,n
bp=read('piloto');bc=read('catalogo');P=rows(bp);C=rows(bc);I=rows(read('inventario'));S=rows(read('saldo'));F=rows(read('frozen379'))
w='W3006834538';related='W1666452064'
assert len(P)==872 and len(C)==394 and sum(x['etapa2']=='I' for x in P)==289
assert not any(x['id'] in (w,related) for x in P)
assert not any(x['id'] in ('SRC-0412','SRC-0413','SRC-0414','SRC-0415') for x in C)
assert not any(w in x['notes'] or x['title'].casefold().startswith('a conceptual model for multipoints of view analysis of complex systems') for x in C)
q=[x for x in I if x['identidad']==w];assert len(q)==1 and q[0]['id_openalex']==w and q[0]['doi']=='' and q[0]['decision_actual']=='P'
q2=[x for x in I if x['identidad']==related];assert len(q2)==1 and q2[0]['doi']=='10.1007/978-3-642-00487-2_58' and q2[0]['decision_actual']=='P'
ids={x['identidad'] for x in S};assert len(ids)==1653 and w in ids and related in ids
norm=lambda x:re.sub(r'^https?://(?:dx\.)?doi\.org/','',(x or '').lower().strip()).removeprefix('doi:')
universe={x['id_openalex'].strip() or 'doi:'+norm(x['doi']) for x in I}|{x['id'] for x in F};assert len(universe)==2346
D=lambda x:x['etapa1'] in ('E1','D') or x['etapa2'] in ('I','E1','E2','D')
def fixed(p):
 n=len(ids&{x['id'] for x in p if D(x)});return (2346-1653+n,1653-n)
assert fixed(P)==(796,1550)
pr=rows((H/'pilot-addendum.csv').read_bytes());cr=rows((H/'catalog-addendum.csv').read_bytes());l=rows((H/'ledger-1.csv').read_bytes());assert len(l)==len(pr)==len(cr)==1;l=l[0]
assert (pr[0]['id'],pr[0]['etapa1'],pr[0]['etapa2'],pr[0]['duplicado_de'])==(w,'P','I','')
assert cr[0]['id']=='SRC-0415' and cr[0]['doi']=='' and cr[0]['authors']=='Mahamadou Belem' and cr[0]['year']=='2009'
assert cr[0]['title']==q[0]['titulo'] and l['W']==w and l['SRC_condicional']=='SRC-0415' and l['DOI']=='' and l['cotejo']=='DOBLE_COTEJO_RATIFICADO'
assert l['sha256']==m['original']['sha256'] and l['sha256'] in pr[0]['motivo'] and l['sha256'] in cr[0]['notes']
def check_proj(p,c,k):
 z=m[k];assert len(p)==z['piloto']==len({x['id'] for x in p});assert len(c)==z['catalogo']==len({x['id'] for x in c});assert sum(x['etapa2']=='I' for x in p)==z['I'];assert fixed(p)==(z['fijo_definitivas'],z['fijo_P_A'])
check_proj(P+pr,C+cr,'individual')
expected_p=P+pr;expected_c=C+cr
if a.combined:
 assert a.session and a.externas,'requiere adendas previas exactas'
 h=m['prior_adendas'];s=rows(check(a.session.read_bytes(),h['SESsION_catalogo_hipotetico']));assert len(s)==1 and s[0]['id']=='SRC-PENDIENTE' and s[0]['status']=='Documental complementaria fuera E-05';s[0]['id']='SRC-0412'
 # La nota de alta definitiva de #417 reemplaza la instrucción provisional de la propuesta.
 s[0]['notes']=s[0]['notes'].replace('Alta condicional; asignar siguiente SRC libre en base de publicación.', 'ref/pub/SRC-0412_SESsION-1.0-2024/ (propuesta de alta original conservada).',1)
 linea=io.StringIO(newline='')
 csv.DictWriter(linea,fieldnames=list(C[0]),lineterminator='\n').writerow(s[0])
 assert blob(bc+linea.getvalue().encode())=='9ee1f9927e08fe7eaa6447b858cbbdf9375893db'
 ep=rows(check((a.externas/'pilot-addendum.csv').read_bytes(),h['externas_0413_0414_pilot']));ec=rows(check((a.externas/'catalog-addendum.csv').read_bytes(),h['externas_0413_0414_catalog']))
 assert [x['id'] for x in ec]==['SRC-0413','SRC-0414'] and [x['id'] for x in ep]==['W2042468128','W2128189640']
 expected_p=P+ep+pr;expected_c=C+s+ec+cr;check_proj(expected_p,expected_c,'combinado')
else:assert not(a.session or a.externas),'usar --combined explícitamente'
if a.candidate:
 p=(a.candidate/m['insumos_git']['piloto']['path']).read_bytes();c=(a.candidate/m['insumos_git']['catalogo']['path']).read_bytes();assert p.startswith(bp) and c.startswith(bc)
 assert rows(p)==expected_p and rows(c)==expected_c
if a.raw:
 b=check(a.raw.read_bytes(),m['raw']['sha256']);o=json.loads(b)['results'][92];assert o['id'].endswith('/'+w) and o['doi'] is None and o['title']==cr[0]['title'] and o['publication_date']=='2009-01-01'
 assert [x['author']['display_name'] for x in o['authorships']]==['Mahamadou Belem']
 assert o['locations'][0]['pdf_url']==m['original']['url'] and o['locations'][0]['license']=='other-oa'
if a.original:
 b=check(a.original.read_bytes(),m['original']['sha256']);assert len(b)==m['original']['bytes'] and b.startswith(b'%PDF')
if a.recibo:
 x=json.loads(check(a.recibo.read_bytes(),m['recibo_sha256']));assert x['identity']==w and x['http']==200 and not x['retry'] and x['url']==x['final_url']==m['original']['url'] and x['sha256']==m['original']['sha256']
print('OK: I fija W3006834538; proyección '+('combinada piloto875/I292/cat398' if a.combined else 'individual piloto873/I290/cat395, SRC-0415 condicionado')+'; 797/2346 y 1549 P/A, capítulo relacionado P; no publicación.')
