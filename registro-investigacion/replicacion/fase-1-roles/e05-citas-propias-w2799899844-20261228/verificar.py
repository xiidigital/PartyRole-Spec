#!/usr/bin/env python3
import argparse,csv,hashlib,importlib.util,io,json,pathlib,subprocess,re
P=pathlib.Path(__file__).resolve().parent; BASE='02b3d7d5e8a68e646a65168107bba8144c5a3a70';OLD='826783a76a406978c77278b7c9c72c1c0920b987';PREV='registro-investigacion/replicacion/fase-1-roles/e05-citas-propias-diez-nuevas-20261227';P441='registro-investigacion/replicacion/fase-1-roles/e05-citas-propias-obaapp-20261227/pares.csv';P444='registro-investigacion/replicacion/fase-1-roles/e05-citas-propias-dos-443-20261228/pares.csv';P446='registro-investigacion/replicacion/fase-1-roles/e05-citas-propias-tres-445-20261228/pares.csv';P449='registro-investigacion/replicacion/fase-1-roles/e05-citas-propias-dos-448-20261228/pares.csv';SALDO='registro-investigacion/replicacion/fase-1-roles/e05-saldo-1534-prioridad-17-20261228/saldo-1534.csv'
EXPECTED={'W2799899844':(154,1478,'10.1109/access.2018.2831228',2018)};sha=lambda b:hashlib.sha256(b).hexdigest();blob=lambda b:hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest();canon=lambda x:(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode()
def readl(p):return [json.loads(l) for l in p.read_text().splitlines() if l]
def wid(u):assert re.fullmatch(r'https://openalex.org/W\d+',u);return u.rsplit('/',1)[-1]
def derive(caps,rec,old,prev):
 assert len(caps)==len(rec)==16;d={x['archivo']:x['contenido'] for x in caps};assert len(d)==16 and set(d)=={x['archivo'] for x in rec}
 for r in rec:assert r['w'] in EXPECTED and r['http']==200 and sha(canon(d[r['archivo']]))==r['sha256_custodia']
 W='W2799899844';n,m,doi,year=EXPECTED[W]
 ss=[r for r in rec if r['tipo']=='saliente'];ee=sorted([r for r in rec if r['tipo']=='entrante'],key=lambda r:r['pagina']);assert len(ss)==1 and len(ee)==15
 s=ss[0];o=d[s['archivo']];assert s['estado']=='LISTA' and s['observadas']==n and wid(o['id'])==W and o['doi']=='https://doi.org/'+doi and o['publication_year']==year
 refs=list(map(wid,o['referenced_works']));assert len(refs)==len(set(refs))==n
 result=[[W,t,W,'saliente',1,i,int((W,t) in old or (W,t) in prev)] for i,t in enumerate(refs,1)]
 seen=set();cursor='*'
 for i,e in enumerate(ee,1):
  v=d[e['archivo']];assert e['pagina']==i and e['consulta']=={'filter':f'cites:{W},to_publication_date:2026-12-12','select':'id,doi,publication_year','per_page':100,'cursor':cursor}
  ids=[wid(x['id']) for x in v['results']];assert len(ids)==len(set(ids))==e['observadas'] and not (seen&set(ids)) and e['total_declarado']==v['meta']['count']==m
  assert e['cursor_siguiente']==v['meta']['next_cursor'];seen.update(ids)
  for j,t in enumerate(ids,1):result.append([t,W,W,'entrante',i,j,int((t,W) in old or (t,W) in prev)])
  if i<15:assert e['estado']=='PAGINA' and len(ids)==100 and e['cursor_siguiente'] and e['cursor_siguiente']!=cursor;cursor=e['cursor_siguiente']
  else:assert len(ids)==78 and e['estado']=='TERMINAL_TOTAL_COTEJADO' and e['total_unicos']==len(seen)==m and e['cursor_siguiente'] is None
 assert len(result)==len({tuple(x[:2]) for x in result})==1632
 hits={tuple(x[:2]) for x in result if x[-1]};assert hits=={('W2799899844','W2039048406'),('W3129065358','W2799899844'),('W4389000967','W2799899844'),('W7166687330','W2799899844'),('W7212292950','W2799899844')}
 return sorted(result)
def pending(rows,raw):
 assert blob(raw)=='d1ef34f553cbcb7729ec2a6017d307f2000ceb18';sal=[r for r in csv.DictReader(io.StringIO(raw.decode(),newline='')) if r['clave'] not in {'W4389000967','W2282664606','W2799899844'}];assert len(sal)==len({r['clave'] for r in sal})==1531 and sum(r['estado_414']=='P' for r in sal)==1520
 ends={w for r in rows for w in r[:2]};selected=sorted([r for r in sal if r['clave'] in ends],key=lambda r:r['clave']);assert len(selected)==25 and all(r['estado_414']=='P' for r in selected)
 fields=['clave','estado_414','motivo_cientifico_actual','estado_auditoria_base','cierre_acceso_heredado_419','registros_gestion_cotejados','disposiciones_gestion_cotejadas','restriccion_operativa']
 out=io.StringIO(newline='');wr=csv.DictWriter(out,fieldnames=fields,lineterminator='\n',extrasaction='ignore');wr.writeheader();wr.writerows(selected);return out.getvalue().encode()
def main():
 a=argparse.ArgumentParser();g=a.add_mutually_exclusive_group(required=True);g.add_argument('--repo',type=pathlib.Path);g.add_argument('--historicos',type=pathlib.Path);a.add_argument('--anterior',type=pathlib.Path);a.add_argument('--anterior444',type=pathlib.Path);a.add_argument('--anterior446',type=pathlib.Path);a.add_argument('--anterior449',type=pathlib.Path);a.add_argument('--saldo',type=pathlib.Path);a.add_argument('--generar',action='store_true');a.add_argument('--pruebas',action='store_true');z=a.parse_args();pv=z.anterior if z.anterior else z.repo/PREV
 vp=pv/'verificar.py';assert blob(vp.read_bytes())=='b4f4ef7e4acb37a0ec952c6a1b7549ff91e7af19' and blob((pv/'insumos-historicos.json').read_bytes())=='967aaa05684869be9e5316cdfb57931343b8c4b5' and blob((pv/'pares.csv').read_bytes())=='f5c8336b795750be97cb377b568ac758e3c6ad4c';spec=importlib.util.spec_from_file_location('v439',vp);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 def rb(x):return (z.historicos/f"{x['i']}.blob").read_bytes() if z.historicos else subprocess.check_output(['git','-C',str(z.repo),'show',OLD+':'+x['path']])
 hs=mod.history(json.loads((pv/'insumos-historicos.json').read_text()),rb)
 raw441=(pv/'pares-441.csv').read_bytes() if z.historicos else subprocess.check_output(['git','-C',str(z.repo),'show',BASE+':'+P441]);assert blob(raw441)=='06527ab867cabbc8301337e8b5b5b80c11043792'
 raw444=z.anterior444.read_bytes() if z.historicos else subprocess.check_output(['git','-C',str(z.repo),'show',BASE+':'+P444]);assert blob(raw444)=='9c02acf38f1692f2ab5c01e5261f85ffc54892c6'
 raw446=z.anterior446.read_bytes() if z.historicos else subprocess.check_output(['git','-C',str(z.repo),'show',BASE+':'+P446]);assert blob(raw446)=='7d80d8fc38030f94d0069cac416098bc62fb09e0'
 raw449=z.anterior449.read_bytes() if z.historicos else subprocess.check_output(['git','-C',str(z.repo),'show',BASE+':'+P449]);assert blob(raw449)=='d60022d3597baa2a3507c05857d552735535672d'
 prev={(x['origen'],x['destino']) for f in [(pv/'pares.csv').read_bytes(),raw441,raw444,raw446,raw449] for x in csv.DictReader(io.StringIO(f.decode()))};assert len(set(hs)|prev)==24219
 cap=readl(P/'capturas.jsonl');rec=readl(P/'recibos.jsonl');rows=derive(cap,rec,hs,prev);o=io.StringIO(newline='');w=csv.writer(o,lineterminator='\n');w.writerow(['origen','destino','semilla','sentido','pagina','ordinal','par_previo_en_subconjunto']);w.writerows(rows);b=o.getvalue().encode()
 rawsaldo=z.saldo.read_bytes() if z.historicos else subprocess.check_output(['git','-C',str(z.repo),'show',BASE+':'+SALDO]);b25=pending(rows,rawsaldo)
 if z.generar:(P/'pares.csv').write_bytes(b);(P/'pendientes-25.csv').write_bytes(b25)
 else:assert (P/'pares.csv').read_bytes()==b and (P/'pendientes-25.csv').read_bytes()==b25
 if z.pruebas:
  import copy
  r=copy.deepcopy(rec);next(x for x in r if x['tipo']=='entrante' and x['pagina']==15)['cursor_siguiente']='fake'
  bad=copy.deepcopy(rec);next(x for x in bad if x['tipo']=='entrante' and x['pagina']==2)['consulta']['cursor']='transicion-falsa'
  for rr,label in [(r,'terminal falsa'),(rec+[rec[0]],'duplicado'),(bad,'transicion de cursor falsa')]:
   try:derive(cap,rr,hs,prev)
   except AssertionError:print('negativo correcto',label)
   else:raise AssertionError(label)
 print('OK: 154 salientes, 1478 citantes, 15 páginas, 1632 pares distintos; 5 repetidos, 25 P fijas identificadas sin dictamen.')
if __name__=='__main__':main()
