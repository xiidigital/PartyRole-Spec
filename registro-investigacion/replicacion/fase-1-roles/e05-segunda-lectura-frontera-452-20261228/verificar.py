#!/usr/bin/env python3
import argparse,csv,hashlib,io,json,pathlib,subprocess
P=pathlib.Path(__file__).resolve().parent
ROOT='registro-investigacion/replicacion/fase-1-roles/'
BASE='df72f7ecc51e6052d7b49d534cd9ad8c614cd7f0'
paths={'piloto.csv':'registro-investigacion/piloto.csv','fuentes.csv':'02-bibliografia/fuentes.csv','cohorte.csv':ROOT+'e05-cruce-5757-adenda52-20261227/salida/cohorte.csv','criba-titular.csv':ROOT+'e05-frontera-451-1573-20261228/criba-titular.csv'}
blob=lambda b:hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
sha=lambda b:hashlib.sha256(b).hexdigest()
rows=lambda b:list(csv.DictReader(io.StringIO(b.decode(),newline='')))
a=argparse.ArgumentParser();g=a.add_mutually_exclusive_group(required=True);g.add_argument('--repo',type=pathlib.Path);g.add_argument('--base-dir',type=pathlib.Path);z=a.parse_args()
old={n:((z.base_dir/n).read_bytes() if z.base_dir else subprocess.check_output(['git','-C',str(z.repo),'show',BASE+':'+path])) for n,path in paths.items()}
assert blob(old['cohorte.csv'])=='ac24b233a437b583fae6a0570648c9b300e6c3c5' and blob(old['criba-titular.csv'])=='3b5eabd63b8219e2f1b15f543921320f7977d26d'
co=rows(old['cohorte.csv']);assert len(co)==len({r['identidad'] for r in co})==2346
criba=rows(old['criba-titular.csv']);possible={r['W'] for r in criba if r['categoria_titular']=='POSIBLE_TITULAR'};assert len(possible)==979
pr=rows((P/'prioridades-secundarias.csv').read_bytes());w={r['W'] for r in pr};assert len(w)==len(pr)==27 and w<=possible
assert [sum(int(r[k]) for r in pr) for k in ['identidad','rol_organizacion','compromisos_relaciones','revision_raiz','resultado_en_11']]==[1,12,22,2,11]
assert all(all(i.encode() not in old[n] for n in ('cohorte.csv','piloto.csv','fuentes.csv')) for i in w)
res=rows((P/'resultados-11.csv').read_bytes());assert len(res)==len({r['W'] for r in res})==11 and {r['W'] for r in res}=={r['W'] for r in pr if r['resultado_en_11']=='1'}
assert [r['W'] for r in res if r['disposicion']=='I_PARCIAL']==['W4407248674'] and sum(r['disposicion']=='P' for r in res)==10
assert all(not r['fuente_publica'] for r in res if r['evidencia']=='RESERVA_ALCANCE')
d=json.loads((P/'decision.json').read_text());assert d['base']==BASE and d['delta_fijo']==0 and d['delta_I_global']==1 and d['definitivas_fijas']==815 and d['saldo_fijo']==1531 and d['cohorte_fija']==2346
for n,m in d['archivos'].items():
 b=old[n];new=(P/n).read_bytes() if z.base_dir else (z.repo/paths[n]).read_bytes()
 assert blob(b)==m['base_blob'] and new==b+m['fila_csv'].encode()
 assert blob(new)==m['git_blob'] and sha(new)==m['sha256'] and len(rows(new))==len(rows(b))+1
 assert rows(new)[:-1]==rows(b)
 if n=='piloto.csv':
  assert rows(new)[-1]['id']=='W4407248674' and rows(new)[-1]['etapa2']=='I'
 else:
  assert rows(new)[-1]['id']=='SRC-0443' and 'no impreso' in rows(new)[-1]['notes']
print('OK: 979 posibles, 27 prioridades trianguladas, 11 gestiones, una I externa, 10 P; maestros por apéndice y cohorte intacta.')
