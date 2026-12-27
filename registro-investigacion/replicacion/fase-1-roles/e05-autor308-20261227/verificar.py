import argparse,collections,csv,hashlib,json,pathlib
H=pathlib.Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--routes',type=pathlib.Path);p.add_argument('--saldo',type=pathlib.Path);p.add_argument('--receipts',type=pathlib.Path);a=p.parse_args()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return list(csv.DictReader(p.open()))
m=json.loads((H/'manifest.json').read_text())
for x in (H/'SHA256SUMS').read_text().splitlines():
 h,n=x.split('  ',1);assert sha(H/n)==h,n
r=read(H/'ledger-308.csv');accepted=read(H/'accepted-20.csv');receipts=read(H/'recibos-2.csv')
assert len(r)==308 and len({x['clave'] for x in r})==264
assert [int(x['ordinal']) for x in r]==list(range(1,309))
assert collections.Counter(x['version'] for x in r)=={'submittedVersion':288,'acceptedVersion':20}
assert collections.Counter(x['disposicion'] for x in r)==m['disposiciones']
assert accepted==[x for x in r if x['version']=='acceptedVersion']
assert len(receipts)==2 and {x['clave']:x['HTTP'] for x in receipts}=={'SRC-S-0849':'307','W2152587002':'404'}
for x in receipts:
 q=[z for z in accepted if z['clave']==x['clave'] and z['url_sha256']==x['url_sha256']]
 assert len(q)==1 and q[0]['estado_fijo']=='P' and q[0]['disposicion']=='CANDIDATO_NUEVA_RUTA_AAM_CONDICIONAL'
 assert all(q[0][f]==x[f] for f in ('W','DOI','raw_sha256','puntero'))
 assert x['intentos']=='1' and x['pdf_recuperado']=='NO' and x['redireccion_seguida']=='NO' and x['resultado']=='P_SIN_REINTENTO'
assert m['originales_recuperados']==m['nuevas_decisiones']==0 and m['consultas']==2
if a.routes:
 assert sha(a.routes)==m['insumos_sha256']['rutas-oa.csv']
 orig=[x for x in read(a.routes) if x['tipo']=='AUTOR'];assert len(orig)==308
 for x,y in zip(r,orig):
  assert all(x[f]==y[f] for f in ('clave','W','DOI','version','coincidencia_estricta','raw','git_blob','raw_sha256','puntero','url_sha256','estado_clave'))
if a.saldo:
 assert sha(a.saldo)==m['insumos_sha256']['saldo-1552.csv'];s={x['clave']:x for x in read(a.saldo)}
 assert all(s[x['clave']]['estado']==x['estado_fijo'] for x in r)
if a.receipts:
 assert sha(a.receipts)==m['recibos_privados_sha256']
 rr=json.loads(a.receipts.read_text());assert len(rr)==2
 for x,y in zip(receipts,rr):
  assert x['clave']==y['clave'] and x['timestamp_utc']==y['timestamp'] and x['HTTP']==str(y['http'])
  assert hashlib.sha256(y['url'].encode()).hexdigest()==x['url_sha256']
print('OK: 308 rutas/264 identidades, 288 submitted/20 accepted; dos GET terminales 307/404, cero PDF y cero decisiones; P conservadas.')
