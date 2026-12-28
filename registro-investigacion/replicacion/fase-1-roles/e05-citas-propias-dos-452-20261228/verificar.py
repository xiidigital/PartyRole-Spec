#!/usr/bin/env python3
import argparse,csv,hashlib,importlib.util,io,json,pathlib,subprocess,re
P=pathlib.Path(__file__).resolve().parent
BASE='9d0d4497ecbf34b7d92902ce7352df25bc03f6d6'
OLD='826783a76a406978c77278b7c9c72c1c0920b987'
DIR='registro-investigacion/replicacion/fase-1-roles/'
PREV=DIR+'e05-citas-propias-diez-nuevas-20261227/'
SALDO=DIR+'e05-saldo-1534-prioridad-17-20261228/saldo-1534.csv'
PAIR_FILES=[
 (PREV+'pares.csv','f5c8336b795750be97cb377b568ac758e3c6ad4c'),
 (DIR+'e05-citas-propias-obaapp-20261227/pares.csv','06527ab867cabbc8301337e8b5b5b80c11043792'),
 (DIR+'e05-citas-propias-dos-443-20261228/pares.csv','9c02acf38f1692f2ab5c01e5261f85ffc54892c6'),
 (DIR+'e05-citas-propias-tres-445-20261228/pares.csv','7d80d8fc38030f94d0069cac416098bc62fb09e0'),
 (DIR+'e05-citas-propias-dos-448-20261228/pares.csv','d60022d3597baa2a3507c05857d552735535672d'),
 (DIR+'e05-citas-propias-w2799899844-20261228/pares.csv','8167632046a5155aa731828253cc3074b04be114')]
EXPECTED={'W4308856034':(15,1,'10.5121/csit.2022.121909',2022),'W7221748380':(27,0,'10.48550/arxiv.2610.17126',2026)}
sha=lambda b:hashlib.sha256(b).hexdigest()
blob=lambda b:hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
canon=lambda x:(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode()
def readl(p):return [json.loads(l) for l in p.read_text().splitlines() if l]
def wid(u):assert re.fullmatch(r'https://openalex.org/W\d+',u);return u.rsplit('/',1)[-1]
def derive(caps,rec,old):
 assert len(caps)==len(rec)==4;d={x['archivo']:x['contenido'] for x in caps}
 assert len(d)==4 and set(d)=={x['archivo'] for x in rec}
 for r in rec:assert r['w'] in EXPECTED and r['http']==200 and sha(canon(d[r['archivo']]))==r['sha256_custodia']
 result=[]
 for w,(n,m,doi,year) in EXPECTED.items():
  ss=[r for r in rec if r['w']==w and r['tipo']=='saliente'];ee=[r for r in rec if r['w']==w and r['tipo']=='entrante'];assert len(ss)==len(ee)==1
  s=ss[0];o=d[s['archivo']];assert s['estado']=='LISTA' and s['observadas']==n and s['pagina']==1 and wid(o['id'])==w and o['doi']=='https://doi.org/'+doi and o['publication_year']==year
  refs=list(map(wid,o['referenced_works']));assert len(refs)==len(set(refs))==n
  result.extend([[w,t,w,'saliente',1,i,int((w,t) in old)] for i,t in enumerate(refs,1)])
  e=ee[0];v=d[e['archivo']];assert e['pagina']==1 and e['consulta']=={'filter':f'cites:{w},to_publication_date:2026-12-12','select':'id,doi,publication_year','per_page':100,'cursor':'*'}
  ids=[wid(x['id']) for x in v['results']]
  assert len(ids)==len(set(ids))==m==e['observadas']==e['total_declarado']==v['meta']['count']==e['total_unicos']
  assert e['estado']=='TERMINAL_TOTAL_COTEJADO' and e['cursor_siguiente'] is None and v['meta']['next_cursor'] is None
  result.extend([[t,w,w,'entrante',1,i,int((t,w) in old)] for i,t in enumerate(ids,1)])
 assert len(result)==len({tuple(x[:2]) for x in result})==43
 assert {tuple(x[:2]) for x in result if x[-1]}=={('W4308856034','W2799899844'),('W7221748380','W2799899844')}
 return sorted(result)
def pending(rows,raw):
 assert blob(raw)=='d1ef34f553cbcb7729ec2a6017d307f2000ceb18'
 sal=[r for r in csv.DictReader(io.StringIO(raw.decode())) if r['clave'] not in {'W4389000967','W2282664606','W2799899844'}]
 assert len(sal)==len({r['clave'] for r in sal})==1531 and sum(r['estado_414']=='P' for r in sal)==1520
 ends={w for r in rows for w in r[:2]};selected=[r for r in sal if r['clave'] in ends]
 assert len(selected)==1 and selected[0]['clave']=='W2071644147' and selected[0]['estado_414']=='P' and selected[0]['estado_auditoria_base']=='CIERRE_NO_REABRIR'
 fields=['clave','estado_414','motivo_cientifico_actual','estado_auditoria_base','cierre_acceso_heredado_419','registros_gestion_cotejados','disposiciones_gestion_cotejadas','restriccion_operativa'];o=io.StringIO(newline='');wr=csv.DictWriter(o,fieldnames=fields,lineterminator='\n',extrasaction='ignore');wr.writeheader();wr.writerows(selected);return o.getvalue().encode()
def main():
 a=argparse.ArgumentParser();g=a.add_mutually_exclusive_group(required=True);g.add_argument('--repo',type=pathlib.Path);g.add_argument('--local',type=pathlib.Path);a.add_argument('--generar',action='store_true');a.add_argument('--pruebas',action='store_true');z=a.parse_args()
 if z.local:
  pv=z.local/'partyrole-443-citas-20261228/prev439';hist=pv.parent/'historicos'
  localpaths=[pv/'pares.csv',pv/'pares-441.csv',*(z.local/f'partyrole-{i}-citas-20261228/publico/pares.csv' for i in [443,445,448,450])]
  rawsaldo=(z.local/'partyrole-w2799899844-20261228/base/saldo-1534.csv').read_bytes()
 else:
  pv=z.repo/PREV
  rawsaldo=subprocess.check_output(['git','-C',str(z.repo),'show',BASE+':'+SALDO])
 vp=pv/'verificar.py';assert blob(vp.read_bytes())=='b4f4ef7e4acb37a0ec952c6a1b7549ff91e7af19' and blob((pv/'insumos-historicos.json').read_bytes())=='967aaa05684869be9e5316cdfb57931343b8c4b5'
 spec=importlib.util.spec_from_file_location('v439',vp);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 def rb(x):return (hist/f"{x['i']}.blob").read_bytes() if z.local else subprocess.check_output(['git','-C',str(z.repo),'show',OLD+':'+x['path']])
 old=set(mod.history(json.loads((pv/'insumos-historicos.json').read_text()),rb))
 for i,(path,expect) in enumerate(PAIR_FILES):
  raw=localpaths[i].read_bytes() if z.local else subprocess.check_output(['git','-C',str(z.repo),'show',BASE+':'+path]);assert blob(raw)==expect
  old|={(x['origen'],x['destino']) for x in csv.DictReader(io.StringIO(raw.decode()))}
 assert len(old)==25846
 cap=readl(P/'capturas.jsonl');rec=readl(P/'recibos.jsonl');rows=derive(cap,rec,old)
 o=io.StringIO(newline='');wr=csv.writer(o,lineterminator='\n');wr.writerow(['origen','destino','semilla','sentido','pagina','ordinal','par_previo_en_subconjunto']);wr.writerows(rows);b=o.getvalue().encode();b1=pending(rows,rawsaldo)
 if z.generar:(P/'pares.csv').write_bytes(b);(P/'pendiente-1.csv').write_bytes(b1)
 else:assert (P/'pares.csv').read_bytes()==b and (P/'pendiente-1.csv').read_bytes()==b1
 if z.pruebas:
  import copy
  rc=copy.deepcopy(rec);next(x for x in rc if x['tipo']=='entrante')['estado']='PAGINA'
  for test in [rc,rec+[rec[0]]]:
   try:derive(cap,test,old)
   except AssertionError:pass
   else:raise AssertionError('aceptó recibo falso')
 print('OK: 42 salientes, un citante, 43 pares, dos coincidencias históricas, un P no reabrir')
if __name__=='__main__':main()
