#!/usr/bin/env python3
import argparse,csv,hashlib,importlib.util,io,json,pathlib,subprocess,re
P=pathlib.Path(__file__).resolve().parent; BASE='358a373b0007765f880dd4712eac818c17c7587a';OLD='826783a76a406978c77278b7c9c72c1c0920b987';PREV='registro-investigacion/replicacion/fase-1-roles/e05-citas-propias-diez-nuevas-20261227';P441='registro-investigacion/replicacion/fase-1-roles/e05-citas-propias-obaapp-20261227/pares.csv'
EXPECTED={'W4360617840':(22,1,'10.1093/oso/9780192843562.003.0010',2023),'W1991237325':(22,77,'10.1109/tpds.2012.213',2013)};sha=lambda b:hashlib.sha256(b).hexdigest();blob=lambda b:hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest();canon=lambda x:(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode()
def readl(p):return [json.loads(l) for l in p.read_text().splitlines() if l]
def wid(u):assert re.fullmatch(r'https://openalex.org/W\d+',u);return u.rsplit('/',1)[-1]
def derive(caps,rec,old,prev):
 assert len(caps)==len(rec)==4; d={x['archivo']:x['contenido'] for x in caps};assert len(d)==4 and set(d)=={x['archivo'] for x in rec}
 for r in rec:assert r['w'] in EXPECTED and r['http']==200 and sha(canon(d[r['archivo']]))==r['sha256_custodia']
 result=[]
 for W,(n,m,doi,year) in EXPECTED.items():
  ss=[r for r in rec if r['w']==W and r['tipo']=='saliente'];ee=[r for r in rec if r['w']==W and r['tipo']=='entrante'];assert len(ss)==len(ee)==1;s,e=ss[0],ee[0];o,v=d[s['archivo']],d[e['archivo']];assert s['estado']=='LISTA' and s['observadas']==n and wid(o['id'])==W and o['doi']=='https://doi.org/'+doi and o['publication_year']==year
  refs=list(map(wid,o['referenced_works']));assert len(refs)==len(set(refs))==n
  assert e['pagina']==1 and e['consulta']=={'filter':f'cites:{W},to_publication_date:2026-12-12','select':'id,doi,publication_year','per_page':100,'cursor':'*'} and e['estado']=='TERMINAL_TOTAL_COTEJADO' and e['observadas']==e['total_unicos']==e['total_declarado']==v['meta']['count']==m and e['cursor_siguiente'] is None and v['meta']['next_cursor'] is None
  inc=[wid(z['id']) for z in v['results']];assert len(inc)==len(set(inc))==m
  for i,t in enumerate(refs,1):result.append([W,t,W,'saliente',1,i,int((W,t) in old or (W,t) in prev)])
  for i,t in enumerate(inc,1):result.append([t,W,W,'entrante',1,i,int((t,W) in old or (t,W) in prev)])
 assert len(result)==len({(x[0],x[1]) for x in result})==122
 hits={tuple(x[:2]) for x in result if x[-1]};assert hits=={('W4360617840','W4213418540'),('W3138187926','W1991237325')} and hits<=prev and not hits&set(old)
 return sorted(result)
def main():
 a=argparse.ArgumentParser();g=a.add_mutually_exclusive_group(required=True);g.add_argument('--repo',type=pathlib.Path);g.add_argument('--historicos',type=pathlib.Path);a.add_argument('--anterior',type=pathlib.Path);a.add_argument('--generar',action='store_true');a.add_argument('--pruebas',action='store_true');z=a.parse_args();pv=z.anterior if z.anterior else z.repo/PREV
 vp=pv/'verificar.py';assert blob(vp.read_bytes())=='b4f4ef7e4acb37a0ec952c6a1b7549ff91e7af19' and blob((pv/'insumos-historicos.json').read_bytes())=='967aaa05684869be9e5316cdfb57931343b8c4b5' and blob((pv/'pares.csv').read_bytes())=='f5c8336b795750be97cb377b568ac758e3c6ad4c';spec=importlib.util.spec_from_file_location('v439',vp);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 def rb(x):return (z.historicos/f"{x['i']}.blob").read_bytes() if z.historicos else subprocess.check_output(['git','-C',str(z.repo),'show',OLD+':'+x['path']])
 hs=mod.history(json.loads((pv/'insumos-historicos.json').read_text()),rb)
 raw441=(pv/'pares-441.csv').read_bytes() if z.historicos else subprocess.check_output(['git','-C',str(z.repo),'show',BASE+':'+P441]);assert blob(raw441)=='06527ab867cabbc8301337e8b5b5b80c11043792'
 prev={(x['origen'],x['destino']) for x in csv.DictReader((pv/'pares.csv').open())}|{(x['origen'],x['destino']) for x in csv.DictReader(io.StringIO(raw441.decode()))};assert len(set(hs)|prev)==23776
 cap=readl(P/'capturas.jsonl');rec=readl(P/'recibos.jsonl');rows=derive(cap,rec,hs,prev);o=io.StringIO(newline='');w=csv.writer(o,lineterminator='\n');w.writerow(['origen','destino','semilla','sentido','pagina','ordinal','par_previo_en_subconjunto']);w.writerows(rows);b=o.getvalue().encode()
 if z.generar:(P/'pares.csv').write_bytes(b)
 else:assert (P/'pares.csv').read_bytes()==b
 if z.pruebas:
  import copy
  r=copy.deepcopy(rec);next(x for x in r if x['tipo']=='entrante')['cursor_siguiente']='fake'
  for rr,label in [(r,'terminal falsa'),(rec+[rec[0]],'duplicado')]:
   try:derive(cap,rr,hs,prev)
   except AssertionError:print('negativo correcto',label)
   else:raise AssertionError(label)
 print('OK: 44 salientes, 78 citantes, 122 pares distintos; 2 repetidos en subconjunto.')
if __name__=='__main__':main()
