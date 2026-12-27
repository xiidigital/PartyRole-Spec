from pathlib import Path
import csv,json,hashlib,re,collections,argparse
D=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):return list(csv.DictReader(p.open()))
p=argparse.ArgumentParser();p.add_argument('--base',type=Path);args=p.parse_args()
for l in (D/'SHA256SUMS').read_text().splitlines():
 h,n=l.split('  ',1);assert sha(D/n)==h
m=json.loads((D/'resumen.json').read_text());a=rows(D/'criba-consolidada.csv')
fields={'W','ordinal','ancla','categoria_logistica','alerta_corte','senal_directa_condicionada','senal_comparar_condicionada','bloque','sha_insumo'}
assert set(a[0])==fields and m['n']==len(a)==len({r['W'] for r in a})==5548
assert [int(r['ordinal']) for r in a]==list(range(1,5549))
assert [r['W'] for r in a]==sorted(r['W'] for r in a)
assert all(re.fullmatch(r'W[0-9]+',r['W']) and r['categoria_logistica'] in {'DIRECTA','POSIBLE','AJENA_PROVISIONAL','RESERVA','SIN_TITULO'} and all(r[k] in {'0','1'} for k in ('alerta_corte','senal_directa_condicionada','senal_comparar_condicionada')) and all(re.fullmatch(r'W\d+-\d+\.json#\d+',x) for x in r['ancla'].split('|')) and re.fullmatch(r'[a-f0-9]{64}',r['sha_insumo']) for r in a)
assert all(r['categoria_logistica'] in {'RESERVA','SIN_TITULO'} for r in a if r['alerta_corte']=='1')
assert m['categorias']==dict(collections.Counter(r['categoria_logistica'] for r in a))
assert m['alerta_corte']==sum(r['alerta_corte']=='1' for r in a)==2096
assert m['senales_directas']=={c:sum(r['senal_directa_condicionada']=='1' for r in a if r['categoria_logistica']==c) for c in sorted(m['categorias'])}
assert m['senal_comparar_condicionada']==sum(r['senal_comparar_condicionada']=='1' for r in a)==7
assert all(r['categoria_logistica']=='RESERVA' for r in a if r['senal_comparar_condicionada']=='1')
assert all(r['senal_directa_condicionada']=='1' for r in a if r['categoria_logistica']=='DIRECTA')
blocks=m['bloques'];assert len(blocks)==6
for b in blocks:
 start,end=map(int,b['bloque'].split('-'));rr=a[start-1:end]
 assert len(rr)==b['n'] and all(r['bloque']==b['bloque'] and r['sha_insumo']==b['sha_insumo'] for r in rr)
 assert dict(collections.Counter(r['categoria_logistica'] for r in rr))==b['categorias']
 assert sum(r['alerta_corte']=='1' for r in rr)==b['alerta_corte']
 assert {c:sum(r['senal_directa_condicionada']=='1' for r in rr if r['categoria_logistica']==c) for c in b['categorias']}==b['senales_directas']
assert m['directa_doi_alerta_vacia']==sum(b['directa_doi_alerta_vacia'] for b in blocks)==88
assert m['cola63_preexistente_exacta']==63 and m['cola25_primer_bloque_no_ejecutada']==25
assert all(m[k]==0 for k in ('dictamenes','consultas','cambio_universo_fijo'))
if args.base:
 assert sha(args.base)==m['base_identidades_sha256']
 ref=[r for r in rows(args.base) if r['clase']=='SIN_ANTECEDENTE_W'];assert len(ref)==len(a)
 for r,j in zip(a,ref):
  assert r['W']==j['W'] and all(x in j['anclas'].split('|') for x in r['ancla'].split('|'))
  assert (r['alerta_corte']=='1')==('SOLO_ANIO_CORTE' in j['alertas'].split('|'))
 clean=[r for r,j in zip(a,ref) if r['categoria_logistica']=='DIRECTA' and not j['alertas']]
 assert len(clean)==88 and sum(int(r['ordinal'])<=1000 for r in clean)==25
print('OK: 5548 ordinales y recuentos. Corte temporal, señales y grupos conservados. Sin adjudicación.')
