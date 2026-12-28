import argparse,csv,hashlib,io,json,pathlib,subprocess
BASE='6d10c76873c6688839b50ea673a1332f1d0039e3';P=pathlib.Path(__file__).resolve().parent;W='W2799899844';S='SRC-0440'
DIR='registro-investigacion/replicacion/fase-1-roles/'
INPUTS={'piloto.csv':('registro-investigacion/piloto.csv','8dfe141d37ac95972785503920418add299afb53'),'fuentes.csv':('02-bibliografia/fuentes.csv','d40d119040d718e11634114a2b2440020ca9203a'),'cohorte.csv':(DIR+'e05-cruce-5757-adenda52-20261227/salida/cohorte.csv','ac24b233a437b583fae6a0570648c9b300e6c3c5'),'saldo-1534.csv':(DIR+'e05-saldo-1534-prioridad-17-20261228/saldo-1534.csv','d1ef34f553cbcb7729ec2a6017d307f2000ceb18'),'pares-449.csv':(DIR+'e05-citas-propias-dos-448-20261228/pares.csv','d60022d3597baa2a3507c05857d552735535672d'),'gestiones-65.csv':(DIR+'e05-once-gestiones65-20261226/gestiones-65.csv','49d2f142d11f2336193d710ca47536ff3c1532e8')}
def rows(b):return list(csv.DictReader(io.StringIO(b.decode(),newline='')))
def blob(b):return hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
def verify(raw,can):
 for n,(_,h) in INPUTS.items():assert blob(raw[n])==h,n
 for n in ['cohorte.csv','saldo-1534.csv','pares-449.csv','gestiones-65.csv']:assert raw[n]==can[n],n
 co=rows(raw['cohorte.csv']);keys={x['identidad'] for x in co};assert len(co)==len(keys)==2346 and W in keys
 sal=[x for x in rows(raw['saldo-1534.csv']) if x['clave'] not in {'W4389000967','W2282664606'}];assert len(sal)==len({x['clave'] for x in sal})==1532 and sum(x['estado_414']=='P' for x in sal)==1521
 ps=rows(raw['pares-449.csv']);assert len(ps)==75;ends={x[k] for x in ps for k in ('origen','destino')};pending=ends&{x['clave'] for x in sal}
 assert pending=={'W133077321','W1758946657',W}
 assert any(x['origen']=='W4389000967' and x['destino']==W and x['sentido']=='saliente' for x in ps)
 g=[r for r in rows(raw['gestiones-65.csv']) if r['identidad']==W];assert len(g)==1 and 'no PDF recuperado' in g[0]['motivo_observado'] and g[0]['disposicion_posterior']=='P conservada'
 pp=rows(raw['piloto.csv']);ff=rows(raw['fuentes.csv']);assert len(pp)==894 and sum(x['etapa2']=='I' for x in pp)==310 and len(ff)==422
 assert W not in {x['id'] for x in pp} and S not in {x['id'] for x in ff} and W.encode() not in raw['fuentes.csv']
 for n in ('piloto.csv','fuentes.csv'):assert can[n].startswith(raw[n])
 p=rows(can['piloto.csv']);f=rows(can['fuentes.csv']);assert p[:-1]==pp and f[:-1]==ff and len(p)==895 and len(f)==423 and sum(x['etapa2']=='I' for x in p)==311
 assert p[-1]['id']==W and p[-1]['etapa1']=='P' and p[-1]['etapa2']=='I' and not p[-1]['duplicado_de'] and f[-1]['id']==S and f[-1]['doi']=='10.1109/access.2018.2831228'
 j=json.loads((P/'decision.json').read_text());assert j['base']==BASE and j['decision']==W and j['delta_fijo']==j['delta_I_global']==1 and j['definitivas_propuesta']==815 and j['saldo_propuesta']==1531 and set(j['conservar_P'])==pending-{W}
 for n,r in [('piloto.csv',p[-1]),('fuentes.csv',f[-1])]:
  h=j['archivos'][n];assert h['fila_nueva']==r and h['sha256']==hashlib.sha256(can[n]).hexdigest() and h['git_blob']==blob(can[n]) and h['base_blob']==blob(raw[n])
def main():
 ap=argparse.ArgumentParser();g=ap.add_mutually_exclusive_group(required=True);g.add_argument('--repo',type=pathlib.Path);g.add_argument('--base-dir',type=pathlib.Path);ap.add_argument('--candidate-dir',required=True,type=pathlib.Path);ap.add_argument('--pruebas',action='store_true');a=ap.parse_args()
 raw={n:(a.base_dir/n).read_bytes() if a.base_dir else subprocess.check_output(['git','-C',str(a.repo),'show',BASE+':'+path]) for n,(path,h) in INPUTS.items()}
 can={n:((a.candidate_dir/path).read_bytes() if (a.candidate_dir/path).is_file() else (a.candidate_dir/n).read_bytes()) for n,(path,h) in INPUTS.items()};verify(raw,can)
 if a.pruebas:
  tests=[];x=can.copy();x['piloto.csv']+=x['piloto.csv'][len(raw['piloto.csv']):];tests.append((x,'duplicado'))
  x=can.copy();x['piloto.csv']=x['piloto.csv'].replace(b'C\xc3\xa9sar',b'X\xc3\xa9sar',1);tests.append((x,'fila previa alterada'))
  x=can.copy();x['piloto.csv']=x['piloto.csv'].replace(b'W2799899844,P',b'W133077321,P');tests.append((x,'dictamen transferido a otra identidad'))
  for cc,n in tests:
   try:verify(raw,cc)
   except AssertionError:print('negativo correcto:',n)
   else:raise AssertionError(n)
 print('OK: 3 P del cruce, 1 I fija nueva, 2 P conservadas; 895 piloto, 423 fuentes.')
if __name__=='__main__':main()
