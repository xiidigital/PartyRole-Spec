#!/usr/bin/env python3
import argparse,csv,hashlib,importlib.util,io,json,pathlib,subprocess,re
P=pathlib.Path(__file__).resolve().parent; BASE='7f1e78bbf23bcba59dd9f78e390cc46035b02076';OLD='826783a76a406978c77278b7c9c72c1c0920b987';PREV='registro-investigacion/replicacion/fase-1-roles/e05-citas-propias-diez-nuevas-20261227';P441='registro-investigacion/replicacion/fase-1-roles/e05-citas-propias-obaapp-20261227/pares.csv';P444='registro-investigacion/replicacion/fase-1-roles/e05-citas-propias-dos-443-20261228/pares.csv';P446='registro-investigacion/replicacion/fase-1-roles/e05-citas-propias-tres-445-20261228/pares.csv'
EXPECTED={'W4389000967':(39,3,'10.1007/978-3-031-48539-8_11',2023),'W2282664606':(20,13,'10.1109/wi-iat.2015.45',2015)};sha=lambda b:hashlib.sha256(b).hexdigest();blob=lambda b:hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest();canon=lambda x:(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode()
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
 assert len(result)==len({(x[0],x[1]) for x in result})==75
 hits={tuple(x[:2]) for x in result if x[-1]};assert hits=={('W2282664606','W2039048406'),('W2282664606','W2144804481'),('W4389000967','W2039048406'),('W4389000967','W2144804481')}
 return sorted(result)
def main():
 a=argparse.ArgumentParser();g=a.add_mutually_exclusive_group(required=True);g.add_argument('--repo',type=pathlib.Path);g.add_argument('--historicos',type=pathlib.Path);a.add_argument('--anterior',type=pathlib.Path);a.add_argument('--anterior444',type=pathlib.Path);a.add_argument('--anterior446',type=pathlib.Path);a.add_argument('--generar',action='store_true');a.add_argument('--pruebas',action='store_true');z=a.parse_args();pv=z.anterior if z.anterior else z.repo/PREV
 vp=pv/'verificar.py';assert blob(vp.read_bytes())=='b4f4ef7e4acb37a0ec952c6a1b7549ff91e7af19' and blob((pv/'insumos-historicos.json').read_bytes())=='967aaa05684869be9e5316cdfb57931343b8c4b5' and blob((pv/'pares.csv').read_bytes())=='f5c8336b795750be97cb377b568ac758e3c6ad4c';spec=importlib.util.spec_from_file_location('v439',vp);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 def rb(x):return (z.historicos/f"{x['i']}.blob").read_bytes() if z.historicos else subprocess.check_output(['git','-C',str(z.repo),'show',OLD+':'+x['path']])
 hs=mod.history(json.loads((pv/'insumos-historicos.json').read_text()),rb)
 raw441=(pv/'pares-441.csv').read_bytes() if z.historicos else subprocess.check_output(['git','-C',str(z.repo),'show',BASE+':'+P441]);assert blob(raw441)=='06527ab867cabbc8301337e8b5b5b80c11043792'
 raw444=z.anterior444.read_bytes() if z.historicos else subprocess.check_output(['git','-C',str(z.repo),'show',BASE+':'+P444]);assert blob(raw444)=='9c02acf38f1692f2ab5c01e5261f85ffc54892c6'
 raw446=z.anterior446.read_bytes() if z.historicos else subprocess.check_output(['git','-C',str(z.repo),'show',BASE+':'+P446]);assert blob(raw446)=='7d80d8fc38030f94d0069cac416098bc62fb09e0'
 prev={(x['origen'],x['destino']) for f in [(pv/'pares.csv').read_bytes(),raw441,raw444,raw446] for x in csv.DictReader(io.StringIO(f.decode()))};assert len(set(hs)|prev)==24148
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
 print('OK: 59 salientes, 16 citantes, 75 pares distintos; 4 repetidos en subconjunto.')
if __name__=='__main__':main()
