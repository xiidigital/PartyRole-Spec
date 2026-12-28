import argparse,csv,hashlib,io,json,pathlib,subprocess
BASE='3aa2db2a6b5848cde1e6af646985f146d6a9cd18'; P=pathlib.Path(__file__).resolve().parent
EXT='W2139056146'; RES='W2795096336'; FIX={'W2908020756','W3013986085'}; NEW={EXT}|FIX; IDS={'SRC-0435','SRC-0436','SRC-0437'}
INPUTS={'piloto.csv':('registro-investigacion/piloto.csv','38674ace08501cb9179744df8588e0b5e14ea7c9'),'fuentes.csv':('02-bibliografia/fuentes.csv','14dbb40098d8046f30017aac7298c8538a7c16c7'),'cohorte.csv':('registro-investigacion/replicacion/fase-1-roles/e05-cruce-5757-adenda52-20261227/salida/cohorte.csv','ac24b233a437b583fae6a0570648c9b300e6c3c5'),'directas-28-resumenes.csv':('registro-investigacion/replicacion/fase-1-roles/e05-criba-contrapartes-439-1190-20261227/directas-28-resumenes.csv','7e2bf576ff5baaac242e290f2d151569475b888b'),'proyecciones.jsonl':('registro-investigacion/replicacion/fase-1-roles/e05-criba-contrapartes-439-1190-20261227/proyecciones.jsonl','04a5cfbfcd968810e6b3c1e3a3b901ccf11838cc')}
def blob(b):return hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
def rows(b):return list(csv.DictReader(io.StringIO(b.decode(),newline='')))
def verify(raw,can):
 for n,(_,h) in INPUTS.items():assert blob(raw[n])==h,n
 for n in ('cohorte.csv','directas-28-resumenes.csv','proyecciones.jsonl'):assert raw[n]==can[n],n
 c=rows(raw['cohorte.csv']); keys={x['identidad'] for x in c};assert len(c)==len(keys)==2346 and FIX<=keys and not {EXT,RES}&keys
 d=rows(raw['directas-28-resumenes.csv']);assert len(d)==28 and {x['W'] for x in d if x['recomendacion']=='LECTURA_TITULO'}>={EXT,RES}
 m={x['id'].split('/')[-1]:x for line in raw['proyecciones.jsonl'].decode().splitlines() for x in json.loads(line)['results']};assert m[EXT]['doi']=='https://doi.org/10.1007/978-3-642-13338-1_8' and m[RES]['doi'] is None
 pp=rows(raw['piloto.csv']);ff=rows(raw['fuentes.csv']);assert len(pp)==889 and sum(x['etapa2']=='I' for x in pp)==305 and len(ff)==417
 assert not (NEW|{RES})&{x['id'] for x in pp} and not IDS&{x['id'] for x in ff}
 assert all(w.encode() not in raw['fuentes.csv'] for w in NEW|{RES})
 assert sum(x['id']=='W3138187926' and x['etapa2']=='I' for x in pp)==1
 for n in ('piloto.csv','fuentes.csv'):assert can[n].startswith(raw[n])
 p=rows(can['piloto.csv']);f=rows(can['fuentes.csv']);assert p[:-3]==pp and f[:-3]==ff and len(p)==892 and len(f)==420 and sum(x['etapa2']=='I' for x in p)==308
 assert {x['id'] for x in p[-3:]}==NEW and {x['id'] for x in f[-3:]}==IDS and all(x['etapa1']=='P' and x['etapa2']=='I' and not x['duplicado_de'] for x in p[-3:])
 assert sum(x['id'] in keys for x in p[-3:])==2
 assert all(x['doi']=='' and x['status']=='I parcial etapa 2' for x in f[-3:])
 assert '10.1007/978-3-642-13338-1_8' in f[-3]['notes'] and '10.15168/11572_368603' in f[-2]['notes'] and '10.1007/978-3-030-66412-1_38' in f[-1]['notes'] and 'W3138187926' in f[-1]['notes']
 j=json.loads((P/'decision.json').read_text());assert set(j['decisiones_fijas'])==FIX and j['decision_externa']==EXT and j['reserva']==RES and j['cohorte_fija']==2346 and j['delta_fijo']==2 and j['delta_I_global']==3 and j['cohorte_definitivas_propuesta']==j['cohorte_definitivas_base']+2==812 and j['saldo_propuesta']==2346-812==1534
 for n,r in [('piloto.csv',p[-3:]),('fuentes.csv',f[-3:])]:
  h=j['archivos'][n];assert h['filas_nuevas']==r and h['sha256']==hashlib.sha256(can[n]).hexdigest() and h['git_blob']==blob(can[n]) and h['base_blob']==blob(raw[n])
def main():
 ap=argparse.ArgumentParser();g=ap.add_mutually_exclusive_group(required=True);g.add_argument('--repo',type=pathlib.Path);g.add_argument('--base-dir',type=pathlib.Path);ap.add_argument('--candidate-dir',required=True,type=pathlib.Path);ap.add_argument('--pruebas',action='store_true');a=ap.parse_args()
 raw={n:(a.base_dir/n).read_bytes() if a.base_dir else subprocess.check_output(['git','-C',str(a.repo),'show',BASE+':'+path]) for n,(path,h) in INPUTS.items()}
 can={n:((a.candidate_dir/path).read_bytes() if (a.candidate_dir/path).is_file() else (a.candidate_dir/n).read_bytes()) for n,(path,h) in INPUTS.items()};verify(raw,can)
 if a.pruebas:
  x=can.copy();x['piloto.csv']+=x['piloto.csv'][len(raw['piloto.csv']):];cases=[(x,'duplicado')]
  x=can.copy();x['piloto.csv']=x['piloto.csv'].replace(b'C\xc3\xa9sar',b'X\xc3\xa9sar',1);cases.append((x,'fila previa alterada'))
  x=can.copy();x['cohorte.csv']+=b'W2139056146,P,,\n';cases.append((x,'cohorte extendida'))
  x=can.copy();x['piloto.csv']=x['piloto.csv'].replace(b'W2139056146,P',b'W2795096336,P');cases.append((x,'reserva como inclusion'))
  x=can.copy();x['fuentes.csv']=x['fuentes.csv'].replace(b'(copia de autora),,https://',b'(copia de autora),10.15168/11572_368603,https://');assert x['fuentes.csv']!=can['fuentes.csv'];cases.append((x,'DOI trasladado'))
  for cc,n in cases:
   try:verify(raw,cc)
   except AssertionError:print('negativo correcto:',n)
   else:raise AssertionError(n)
 print('OK: dos I fijas, una externa y una reserva; 889→892 piloto, 305→308 I global, 417→420 fuentes.')
if __name__=='__main__':main()
