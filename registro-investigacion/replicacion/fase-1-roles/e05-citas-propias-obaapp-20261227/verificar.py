#!/usr/bin/env python3
import argparse,csv,hashlib,importlib.util,io,json,pathlib,subprocess
P=pathlib.Path(__file__).resolve().parent; W='W7124211771'; BASE='25d079ac12bd16956472e3efd43dae10abd229a8';PREV='registro-investigacion/replicacion/fase-1-roles/e05-citas-propias-diez-nuevas-20261227'
sha=lambda b:hashlib.sha256(b).hexdigest(); blob=lambda b:hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest(); canon=lambda x:(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode()
def readl(p):return [json.loads(l) for l in p.read_text().splitlines() if l]
def derive(caps,rec,hs,prev):
 assert len(caps)==len(rec)==2
 d={x['archivo']:x['contenido'] for x in caps};assert len(d)==2 and set(d)=={x['archivo'] for x in rec}
 for r in rec:assert r['w']==W and r['http']==200 and sha(canon(d[r['archivo']]))==r['sha256_custodia']
 s=next(x for x in rec if x['tipo']=='saliente');e=next(x for x in rec if x['tipo']=='entrante');o=d[s['archivo']];v=d[e['archivo']];assert s['estado']=='LISTA' and s['observadas']==8 and o['id']=='https://openalex.org/'+W and o['doi']=='https://doi.org/10.65109/ahjm1476' and o['publication_year']==2014
 refs=[x.rsplit('/',1)[-1] for x in o['referenced_works']];assert len(refs)==len(set(refs))==8 and all(x.startswith('W') and x[1:].isdigit() for x in refs)
 assert e['consulta']=={'filter':'cites:W7124211771,to_publication_date:2026-12-12','select':'id,doi,publication_year','per_page':100,'cursor':'*'} and e['estado']=='TERMINAL_TOTAL_COTEJADO' and e['pagina']==1 and e['observadas']==e['total_unicos']==e['total_declarado']==0 and e['cursor_siguiente'] is None and v['meta']['count']==0 and v['meta']['next_cursor'] is None and v['results']==[]
 pairs=[[W,r,i,int((W,r) in hs or (W,r) in prev)] for i,r in enumerate(refs,1)]; assert sum(x[3] for x in pairs)==1 and (W,'W2039048406') in hs and (W,'W2039048406') not in prev
 return pairs

def main():
 ap=argparse.ArgumentParser();q=ap.add_mutually_exclusive_group(required=True);q.add_argument('--repo',type=pathlib.Path);q.add_argument('--historicos',type=pathlib.Path);ap.add_argument('--anterior',type=pathlib.Path);ap.add_argument('--generar',action='store_true');ap.add_argument('--pruebas',action='store_true');a=ap.parse_args();prevdir=a.anterior if a.anterior else a.repo/PREV
 vp=prevdir/'verificar.py'; assert blob(vp.read_bytes())=='b4f4ef7e4acb37a0ec952c6a1b7549ff91e7af19'; assert blob((prevdir/'insumos-historicos.json').read_bytes())=='967aaa05684869be9e5316cdfb57931343b8c4b5'; assert blob((prevdir/'pares.csv').read_bytes())=='f5c8336b795750be97cb377b568ac758e3c6ad4c'
 spec=importlib.util.spec_from_file_location('prev439',vp);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);ins=json.loads((prevdir/'insumos-historicos.json').read_text())
 def rb(x):return (a.historicos/f"{x['i']}.blob").read_bytes() if a.historicos else subprocess.check_output(['git','-C',str(a.repo),'show','826783a76a406978c77278b7c9c72c1c0920b987:'+x['path']])
 hs=mod.history(ins,rb);prev={(x['origen'],x['destino']) for x in csv.DictReader((prevdir/'pares.csv').open())};assert len(prev)==1417
 cap=readl(P/'capturas.jsonl');rec=readl(P/'recibos.jsonl');rows=derive(cap,rec,hs,prev);out=io.StringIO(newline='');w=csv.writer(out,lineterminator='\n');w.writerow(['origen','destino','ordinal','par_previo_en_14_insumos_o_439']);w.writerows(rows);b=out.getvalue().encode()
 if a.generar:(P/'pares.csv').write_bytes(b)
 else:assert (P/'pares.csv').read_bytes()==b
 if a.pruebas:
  import copy
  bad=copy.deepcopy(rec);next(x for x in bad if x['tipo']=='entrante')['cursor_siguiente']='no-terminal'
  for cc,rr,label in [(cap,bad,'cero no terminal'),(cap,rec+[rec[0]],'duplicado')]:
   try:derive(cc,rr,hs,prev)
   except AssertionError:print('negativo correcto:',label)
   else:raise AssertionError(label)
 print('OK: 8 salientes, 0 citantes terminales, 1 par previo exacto en subconjunto.')
if __name__=='__main__':main()
