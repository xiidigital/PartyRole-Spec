import argparse,csv,io,hashlib,json,pathlib,re,subprocess
BASE='3a153f412637a9cd051f688439e93a7e94ded2c4';P=pathlib.Path(__file__).resolve().parent;W={'W4360617840','W1991237325'};S={'SRC-0433','SRC-0434'}
inputs={'piloto.csv':('registro-investigacion/piloto.csv','d84d31dccf6cb426a9cf88d25ebb04c89786ebe4'),'fuentes.csv':('02-bibliografia/fuentes.csv','62ea9fb2c4710aba87f44143c365c4902ae9f93d'),'cohorte.csv':('registro-investigacion/replicacion/fase-1-roles/e05-cruce-5757-adenda52-20261227/salida/cohorte.csv','ac24b233a437b583fae6a0570648c9b300e6c3c5'),'directas-28-resumenes.csv':('registro-investigacion/replicacion/fase-1-roles/e05-criba-contrapartes-439-1190-20261227/directas-28-resumenes.csv','7e2bf576ff5baaac242e290f2d151569475b888b'),'proyecciones.jsonl':('registro-investigacion/replicacion/fase-1-roles/e05-criba-contrapartes-439-1190-20261227/proyecciones.jsonl','04a5cfbfcd968810e6b3c1e3a3b901ccf11838cc')}
blob=lambda b:hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest();sha=lambda b:hashlib.sha256(b).hexdigest();rows=lambda b:list(csv.DictReader(io.StringIO(b.decode(),newline='')))
def verify(raw,can):
 for n,(_,h) in inputs.items():assert blob(raw[n])==h,n
 for n in ['cohorte.csv','directas-28-resumenes.csv','proyecciones.jsonl']:assert raw[n]==can[n],n
 co=rows(raw['cohorte.csv']);assert len(co)==2346 and not any(w in raw['cohorte.csv'].decode() for w in W)
 d=rows(raw['directas-28-resumenes.csv']);assert len(d)==28 and {x['W'] for x in d if x['recomendacion']=='LECTURA_TEXTO_ALTA'}>=W
 m={x['id'].split('/')[-1]:x for r in raw['proyecciones.jsonl'].decode().splitlines() for x in json.loads(r)['results']};assert m['W4360617840']['doi']=='https://doi.org/10.1093/oso/9780192843562.003.0010' and m['W1991237325']['doi']=='https://doi.org/10.1109/tpds.2012.213'
 pp=rows(raw['piloto.csv']);ff=rows(raw['fuentes.csv']);assert len(pp)==887 and sum(x['etapa2']=='I' for x in pp)==303 and len(ff)==415 and not W&{x['id'] for x in pp} and not S&{x['id'] for x in ff} and not any(w in raw['fuentes.csv'].decode() for w in W)
 for n in ('piloto.csv','fuentes.csv'):assert can[n].startswith(raw[n])
 p=rows(can['piloto.csv']);f=rows(can['fuentes.csv']);assert p[:-2]==pp and f[:-2]==ff and len(p)==889 and len(f)==417 and sum(x['etapa2']=='I' for x in p)==305
 assert {x['id'] for x in p[-2:]}==W and {x['id'] for x in f[-2:]}==S and all(x['etapa1']=='P' and x['etapa2']=='I' and not x['duplicado_de'] for x in p[-2:])
 assert f[-2]['doi']=='' and '10.1093/oso/9780192843562.003.0010' in f[-2]['notes'] and f[-1]['doi']=='10.1109/tpds.2012.213' and all(x['status']=='I parcial etapa 2' for x in f[-2:])
 d=json.loads((P/'decision.json').read_text());assert set(d['identidades_externas'])==W and d['cohorte_fija']==2346 and d['delta_fijo']==0 and d['delta_I_global']==2
 for n,r in [('piloto.csv',p[-2:]),('fuentes.csv',f[-2:])]:h=d['archivos'][n];assert h['filas_nuevas']==r and h['sha256']==sha(can[n]) and h['git_blob']==blob(can[n])
def main():
 ap=argparse.ArgumentParser();g=ap.add_mutually_exclusive_group(required=True);g.add_argument('--repo',type=pathlib.Path);g.add_argument('--base-dir',type=pathlib.Path);ap.add_argument('--candidate-dir',required=True,type=pathlib.Path);ap.add_argument('--pruebas',action='store_true');a=ap.parse_args()
 raw={n:(a.base_dir/n).read_bytes() if a.base_dir else subprocess.check_output(['git','-C',str(a.repo),'show',BASE+':'+path]) for n,(path,h) in inputs.items()};can={n:((a.candidate_dir/path).read_bytes() if (a.candidate_dir/path).is_file() else (a.candidate_dir/n).read_bytes()) for n,(path,h) in inputs.items()};verify(raw,can)
 if a.pruebas:
  x=can.copy();x['piloto.csv']+=x['piloto.csv'][len(raw['piloto.csv']):];cases=[(x,'duplicado')];x=can.copy();x['piloto.csv']=x['piloto.csv'].replace(b'C\xc3\xa9sar',b'X\xc3\xa9sar',1);cases.append((x,'fila historica alterada'));x=can.copy();x['fuentes.csv']=x['fuentes.csv'].replace(b'borrador final de autor),,https://',b'borrador final de autor),10.1093/oso/9780192843562.003.0010,https://');assert x['fuentes.csv']!=can['fuentes.csv'];cases.append((x,'DOI trasladado'));x=can.copy();x['cohorte.csv']+=b'W4360617840,P,,\n';cases.append((x,'cohorte cambiada'));x=can.copy();x['directas-28-resumenes.csv']+=b'\n';cases.append((x,'priorizacion cambiada'))
  for cc,n in cases:
   try:verify(raw,cc)
   except AssertionError:print('negativo correcto:',n)
   else:raise AssertionError(n)
 print('OK: 2 I externas, 887→889 piloto; 303→305 I global, 415→417 fuentes. Cohorte fija intacta.')
if __name__=='__main__':main()
