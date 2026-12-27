from pathlib import Path
import hashlib,csv,json,collections,re,argparse
from generar import rows,sha,minimal,priority,CODES
D=Path(__file__).resolve().parent
def validar(a,q,m,priv=None,raw=None,aristas=None):
 assert m['universo_posible']==6079 and len(a)==len({r['W'] for r in a})==m['con_multiples_origenes']==513
 assert [int(r['ordinal']) for r in a]==list(range(1,514))
 assert len(q)==len({r['W'] for r in q})==m['cola_condicional']==5
 assert {r['W'] for r in q}=={r['W'] for r in a if r['disposicion']=='PRIORIDAD_CONDICIONAL'}
 assert dict(collections.Counter(x['disposicion'] for x in a))==m['disposiciones']
 assert sum(r['doi_presente']=='1' for r in a)==m['con_doi']==499
 assert sum(int(r['origenes_cotejados'])>=2 for r in a)==m['con_ge2_origenes_verificados']==235
 assert sum(int(r['pares_bibliograficos'])>0 for r in a)==m['con_par_biblio']==107
 assert sum(int(r['pares_bibliograficos'])>0 and r['doi_presente']=='1' for r in a)==m['con_par_biblio_y_doi']==104
 for r in a:
  assert re.fullmatch(r'W\d+',r['W']) and r['doi_presente'] in ('0','1') and r['disposicion'] in CODES.values()
  assert re.fullmatch(r'69-terminales/\d{3}\.json#\$\.results\[\d+\]',r['ancla']) and re.fullmatch(r'[a-f0-9]{64}',r['sha256_raw'])
  assert 2<=int(r['origenes']) and 0<=int(r['origenes_cotejados'])<=int(r['origenes'])
  assert 0<=int(r['pares_bibliograficos'])<=int(r['origenes_cotejados'])*(int(r['origenes_cotejados'])-1)//2
  for field in ('otras_W_titulo','otras_W_DOI'):
   assert all(re.fullmatch(r'W\d+',w) for w in r[field].split('|') if w)
  assert int(r['antecedentes_localizados'])==0
  if r['disposicion']=='RESERVA_SIN_DOI':assert r['doi_presente']=='0'
  if r['disposicion']=='RESERVA_VARIANTE':assert r['otras_W_titulo'] or r['otras_W_DOI']
  if r['disposicion']=='POSIBLE_SIN_PAREJA_DOCUMENTAL_COTEJADA':assert int(r['pares_bibliograficos'])==0
 b={x['W']:x for x in a}
 for r in q:
  x=b[r['W']]
  assert x['doi_presente']=='1' and x['anio']==r['anio'] and x['ancla']==r['ancla'] and x['sha256_raw']==r['sha256_raw']
  assert int(x['pares_bibliograficos'])>0 and not x['otras_W_titulo'] and not x['otras_W_DOI']
  assert r['origen_1']!=r['origen_2'] and r['DOI_origen_1']!=r['DOI_origen_2'] and r['DOI_origen_1'].split('/')[0]!=r['DOI_origen_2'].split('/')[0]
  assert r['linea_titular_1']!=r['linea_titular_2'] and r['disposicion']=='CONDICIONADA_A_HISTORIAL_Y_ALCANCE'
 assert m['historial']['colas']=={'COLA868':868,'GESTION58':58,'CAPTURA_POSTERIOR':96} and m['historial']['n_cruces']==0
 assert all(m[x]==0 for x in ('decisiones_e05','delta_universo_fijo','consultas_en_esta_auditoria'))
 if priv:
  for n,h in m['respaldo_sha256'].items():assert sha(priv/n)==h
  def stringify(r):return {k:str(v) for k,v in r.items()}
  assert [stringify(minimal(x)) for x in rows(priv/'ledger-513.csv')]==a
  assert [stringify(priority(x)) for x in rows(priv/'cola-estricta-5.csv')]==q
  proof=json.loads((priv/'privado-prueba-pares-5.json').read_text())
  assert {x['W'] for x in proof}=={x['W'] for x in q}
  for x in proof:
   u,v=x['origen_1'],x['origen_2'];assert set(u['surnames']).isdisjoint(v['surnames'])
 if raw:
  cache={};qW={r['W']:r for r in q}
  for r in a:
   f,i=r['ancla'].split('#$.results[');f=f.split('/')[-1];i=int(i[:-1])
   if f not in cache:
    p=raw/f;cache[f]=(sha(p),json.loads(p.read_text()))
   h,j=cache[f];x=j['results'][i]
   assert h==r['sha256_raw'] and x['id'].rsplit('/',1)[-1]==r['W'] and bool(x.get('doi'))==(r['doi_presente']=='1')
   assert 'abstract_inverted_index' not in x and 'abstract' not in x
   if r['W'] in qW:assert x['doi'].removeprefix('https://doi.org/').casefold()==qW[r['W']]['DOI']
 if aristas:
  assert sha(aristas)==m['insumos_sha256']['aristas.csv'];rr=rows(aristas)
  for r in q:
   for n in (1,2):
    for idx in r[f'arista_{n}'].split('|'):
     edge=rr[int(idx)-2];assert edge['origen']==r[f'origen_{n}'] and edge['destino']==r['W']
 return True
def main():
 p=argparse.ArgumentParser();p.add_argument('--privado',type=Path);p.add_argument('--raw',type=Path);p.add_argument('--aristas',type=Path);v=p.parse_args()
 for l in (D/'SHA256SUMS').read_text().splitlines():
  h,n=l.split('  ',1);assert sha(D/n)==h
 assert validar(rows(D/'ledger-513.csv'),rows(D/'prioridades-5.csv'),json.loads((D/'resumen.json').read_text()),v.privado,v.raw,v.aristas)
 print('OK 513 múltiples orígenes, 5 prioridades condicionadas; sin adjudicación ni consultas.')
if __name__=='__main__':main()
