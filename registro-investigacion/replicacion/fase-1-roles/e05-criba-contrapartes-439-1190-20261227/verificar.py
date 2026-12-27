#!/usr/bin/env python3
import argparse,csv,hashlib,io,importlib.util,json,pathlib,re,shutil,subprocess,tempfile,collections
P=pathlib.Path(__file__).resolve().parent;BASE='8f79325a7524238e4a220cfb21f89d2986cfe179';PREV='registro-investigacion/replicacion/fase-1-roles/e05-citas-propias-diez-nuevas-20261227';COHORT='registro-investigacion/replicacion/fase-1-roles/e05-cruce-5757-adenda52-20261227/salida/cohorte.csv'
sha=lambda b:hashlib.sha256(b).hexdigest();blob=lambda b:hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest();canon=lambda o:(json.dumps(o,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode()
def readl(p):return [json.loads(l) for l in p.read_text().splitlines() if l]
def validate_metas(seed,rec,proj):
 assert len(seed)==len(set(seed))==1190 and len(rec)==len(proj)==12
 expected=[];missing=[];allrows=[]
 for n,(r,o) in enumerate(zip(rec,proj),1):
  s=seed[100*(n-1):100*n];assert r['lote']==o['lote']==n and r['estado']=='TERMINAL' and r['http']==200 and r['solicitados']==s
  assert sha(canon(o))==r['sha256_proyeccion'];rr=o['results'];ww=[z['id'].rsplit('/',1)[-1] for z in rr];assert len(ww)==len(set(ww))==r['devueltos'];assert set(ww)<=set(s);assert sorted(set(s)-set(ww))==o['no_devueltos'] and len(o['no_devueltos'])==r['no_devueltos'];allrows.extend(rr);expected.extend(ww);missing.extend(o['no_devueltos'])
 assert len(expected)==len(set(expected))==1176 and len(missing)==14 and set(expected)|set(missing)==set(seed) and not set(expected)&set(missing)
 return allrows

def main():
 ap=argparse.ArgumentParser();q=ap.add_mutually_exclusive_group(required=True);q.add_argument('--repo',type=pathlib.Path);q.add_argument('--hist-local',type=pathlib.Path);ap.add_argument('--anterior',type=pathlib.Path);ap.add_argument('--insumos-local',type=pathlib.Path);ap.add_argument('--cohorte-local',type=pathlib.Path);ap.add_argument('--pruebas',action='store_true');ap.add_argument('--abstractos-local',type=pathlib.Path);a=ap.parse_args();prevdir=a.anterior if a.anterior else a.repo/PREV;vp=prevdir/'verificar.py'
 assert blob(vp.read_bytes())=='b4f4ef7e4acb37a0ec952c6a1b7549ff91e7af19';assert blob((prevdir/'insumos-historicos.json').read_bytes())=='967aaa05684869be9e5316cdfb57931343b8c4b5';assert blob((prevdir/'pares.csv').read_bytes())=='f5c8336b795750be97cb377b568ac758e3c6ad4c';spec=importlib.util.spec_from_file_location('p439',vp);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 def git(ref,path):return subprocess.check_output(['git','-C',str(a.repo),'show',ref+':'+path])
 def old(x):return (a.hist_local/f"{x['i']}.blob").read_bytes() if a.hist_local else git('826783a76a406978c77278b7c9c72c1c0920b987',x['path'])
 hs=mod.history(json.loads((prevdir/'insumos-historicos.json').read_text()),old);endpoint=set(y for p in hs for y in p);qrows=list(csv.DictReader((prevdir/'pares.csv').open()));assert len(qrows)==1417;cp={x['destino'] if x['sentido']=='saliente' else x['origen'] for x in qrows};assert len(cp)==1406
 raw=a.cohorte_local.read_bytes() if a.cohorte_local else git(BASE,COHORT);assert blob(raw)=='ac24b233a437b583fae6a0570648c9b300e6c3c5';cr=list(csv.DictReader(io.StringIO(raw.decode())));assert len(cr)==2346;fixed={w for x in cr for w in [x['identidad'],x['W_directa']] if re.fullmatch(r'W\d+',w)};assert len(cp&endpoint)==216 and len(cp&fixed)==20 and cp&fixed<=endpoint
 seed=(P/'semillas.txt').read_text().splitlines();assert seed==sorted(cp-endpoint-fixed) and len(seed)==1190
 ins=json.loads((P/'insumos-previos.json').read_text());assert len(ins)==12
 for n in ins:
  raw=(a.insumos_local/f"{n['i']}.blob").read_bytes() if a.insumos_local else git(BASE,n['path']);assert blob(raw)==n['sha']
  if n['kind']=='proyeccion': prior={z['id'].rsplit('/',1)[-1] for o in map(json.loads,raw.decode().splitlines()) for z in o.get('results',[])}
  else:prior=set(re.findall(r'W\d+',raw.decode()))
  assert not prior.intersection(seed),n['path']
 rec=readl(P/'recibos.jsonl');proj=readl(P/'proyecciones.jsonl');rows=validate_metas(seed,rec,proj)
 with tempfile.TemporaryDirectory() as temp:
  t=pathlib.Path(temp)
  for n in ['consolidar.py','criba4.py','codigos-bloques-1-3.json']:shutil.copyfile(P/n,t/n)
  for i in range(4): (t/f'criba-entrada-{i+1}.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False,sort_keys=True)+'\n' for x in rows[i*294:(i+1)*294]))
  subprocess.run(['python3',str(t/'criba4.py')],check=True);subprocess.run(['python3',str(t/'consolidar.py')],check=True);assert (t/'criba-consolidada.csv').read_bytes()==(P/'criba-consolidada.csv').read_bytes()
 # Revisión separada de las 28 candidatas directas, sin reproducir abstracts.
 triage=list(csv.DictReader((P/'criba-consolidada.csv').open())); direct=sorted(x['W'] for x in triage if x['clase_titular_provisional']=='DIRECTA'); assert direct==(P/'directas-28-semillas.txt').read_text().splitlines() and len(direct)==28
 summ=list(csv.DictReader((P/'directas-28-resumenes.csv').open())); assert sorted(x['W'] for x in summ)==direct and len(summ)==28
 assert sum(x['abstract_indexado']=='DISPONIBLE' for x in summ)==16 and sum(x['abstract_indexado']=='NULO' for x in summ)==12
 assert all((bool(re.fullmatch(r'[0-9a-f]{64}',x['sha256_indice_canonico_si_presente'])) if x['abstract_indexado']=='DISPONIBLE' else x['sha256_indice_canonico_si_presente']=='') and x['alcance']=='PRIORIZACION_NO_E05' for x in summ)
 ar=json.loads((P/'directas-28-recibo.json').read_text()); assert ar['estado']=='TERMINAL' and ar['http']==200 and ar['solicitados']==direct and ar['devueltos']==28 and ar['no_devueltos']==0
 alias={x['W']:x for x in summ};assert alias['W2576232503']['sha256_indice_canonico_si_presente']==alias['W7124132117']['sha256_indice_canonico_si_presente'] and alias['W7124132117']['recomendacion']=='RESERVA_IDENTIDAD'
 if a.abstractos_local:
  pr=readl(a.abstractos_local); assert len(pr)==1 and sha(canon(pr[0]))==ar['sha256_proyeccion']; raw={x['id'].rsplit('/',1)[-1]:x for x in pr[0]['results']};assert set(raw)==set(direct)
  for x in summ:
   ix=raw[x['W']].get('abstract_inverted_index'); h=sha(json.dumps(ix,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()) if isinstance(ix,dict) and ix else ''; assert h==x['sha256_indice_canonico_si_presente']
 if a.pruebas:
  import copy
  rr=copy.deepcopy(rec);rr[0]['solicitados'][1]=rr[0]['solicitados'][0]
  pp=copy.deepcopy(proj);pp[0]['results'][1]['id']=pp[0]['results'][0]['id']
  for r,p,n in [(rr,proj,'semilla repetida'),(rec,pp,'resultado alterado')]:
   try:validate_metas(seed,r,p)
   except AssertionError:print('negativo correcto:',n)
   else:raise AssertionError(n)
 print('OK: 1190 semillas derivadas, sin solape de reservas cotejadas, 1176 W exactas, 14 no devueltas, criba provisional reproducida.')
if __name__=='__main__':main()
