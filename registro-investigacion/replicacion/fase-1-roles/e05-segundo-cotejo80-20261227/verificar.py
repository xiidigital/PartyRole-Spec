from pathlib import Path
import csv,json,hashlib,collections,argparse
D=Path(__file__).resolve().parent
def rows(p):return list(csv.DictReader(p.open()))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--ledger105',type=Path);p.add_argument('--raw',type=Path);p.add_argument('--alias105',type=Path);a=p.parse_args()
 for line in (D/'SHA256SUMS').read_text().splitlines():
  h,n=line.split('  ',1);assert sha(D/n)==h
 l=rows(D/'ledger-80.csv');m=json.loads((D/'manifest.json').read_text())
 assert len(l)==len({x['W'] for x in l})==80
 assert all(x['categoria_anterior']==x['categoria_conservada'] and x['dictamen']=='NINGUNO' and x['accion']=='NO_CONSULTAR_EN_ESTE_COTEJO' for x in l)
 assert dict(collections.Counter(x['categoria_conservada'] for x in l))==m['categoria_conservada']=={'POSIBLE':36,'AJENA_PROVISIONAL':44}
 assert m['disposicion_cotejo']==dict(collections.Counter(x['disposicion_cotejo'] for x in l))
 assert m['corte']==dict(collections.Counter(x['corte'] for x in l))
 assert not rows(D/'cola-directa-vacia.csv') and m['nueva_directa']==m['consultas']==m['dictamenes']==m['delta_fijo']==0
 assert m['filas_fuera_alcance_no_inspeccionadas']=={'DIRECTA_BLOQUEADA':12,'RESERVA':11,'SIN_DEVOLUCION':2}
 assert rows(D/'comparadores-no-promover.csv')==[x for x in l if x['disposicion_cotejo']=='COMPARADOR_POSIBLE_NO_PROMOVER']
 h=rows(D/'indicios-previos.csv');assert len(h)==4 and all(x['W']=='W1775967664' and x['indicio']=='DOI_LITERAL' and x['estado']=='INDICIO_NO_EQUIVALENCIA' for x in h)
 assert next(x for x in l if x['W']=='W1775967664')['disposicion_cotejo']=='ANTECEDENTE_NO_PROMOVER'
 if a.ledger105:
  assert sha(a.ledger105)==m['ledger105_sha256']
  prior=[x for x in rows(a.ledger105) if x['categoria'] in ('POSIBLE','AJENA_PROVISIONAL')]
  assert len(prior)==len(l) and all(x['W']==y['W'] and x['categoria_conservada']==y['categoria'] and x['titulo_sha256']==y['titulo_sha256'] for x,y in zip(l,prior))
 if a.alias105:
  assert sha(a.alias105)==m['alias105_sha256']
  rr=rows(a.alias105)
  for x in h:
   z=rr[int(x['ancla'].split(':L')[1])-2];assert all(x[k]==z[k] for k in ('W','indicio','objeto'))
 if a.raw:
  cache={}
  # Solo se inspeccionan los objetos indexados por las 80 filas autorizadas.
  for x in l:
   n,i=x['raw_ancla'].split('#$.results[');i=int(i[:-1])
   if n not in cache:
    p=a.raw/n;assert sha(p)==m['raw_sha256'][n]==x['raw_sha256'];cache[n]=json.loads(p.read_text())
   z=cache[n]['results'][i]
   assert z['id'].rsplit('/',1)[-1]==x['W'] and hashlib.sha256(z['title'].encode()).hexdigest()==x['titulo_sha256'] and (z.get('doi') or '').removeprefix('https://doi.org/')==x['DOI']
 print('OK 80 autorizadas, 36+44 conservadas, 0 nuevas directas, indicio sin equivalencia.')
if __name__=='__main__':main()
