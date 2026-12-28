import argparse,csv,hashlib,io,json,pathlib,subprocess
BASE='4fff724e1ae4504d919e86fc6c4b0229e855d419';P=pathlib.Path(__file__).resolve().parent
DIR='registro-investigacion/replicacion/fase-1-roles/e05-saldo-1534-prioridad-17-20261228'
INPUTS={'piloto.csv':('registro-investigacion/piloto.csv','f9c804daeac2960e74ca3801b01f3ea75f228faf'),'fuentes.csv':('02-bibliografia/fuentes.csv','e335d12c905b8c31464245b6fc829cf01730f6ed'),'cohorte.csv':('registro-investigacion/replicacion/fase-1-roles/e05-cruce-5757-adenda52-20261227/salida/cohorte.csv','ac24b233a437b583fae6a0570648c9b300e6c3c5'),'prioridad-17.csv':(DIR+'/prioridad-17.csv','ccd6f27a01a77192e201f4c3cb40cca198486982'),'saldo-1534.csv':(DIR+'/saldo-1534.csv','d1ef34f553cbcb7729ec2a6017d307f2000ceb18'),'antecedentes-gestiones.csv':(DIR+'/antecedentes-gestiones.csv','591666c91393fc3c949662a1ca323556a0854a5d')}
NEW={'W4389000967','W2282664606'};ID={'SRC-0438','SRC-0439'}
def rows(b):return list(csv.DictReader(io.StringIO(b.decode(),newline='')))
def blob(b):return hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
def verify(raw,can,results):
 for n,(_,h) in INPUTS.items():assert blob(raw[n])==h,n
 for n in ['cohorte.csv','prioridad-17.csv','saldo-1534.csv','antecedentes-gestiones.csv']:assert raw[n]==can[n],n
 co=rows(raw['cohorte.csv']);assert len(co)==len({x['identidad'] for x in co})==2346
 saldo=rows(raw['saldo-1534.csv']);assert len(saldo)==len({x['clave'] for x in saldo})==1534 and sum(x['estado_414']=='P' for x in saldo)==1523
 q=rows(raw['prioridad-17.csv']);assert len(q)==len({x['clave'] for x in q})==17
 m={x['clave']:x for x in q};s={x['clave']:x for x in saldo}
 re=rows(results);assert len(re)==len({x['clave'] for x in re})==17 and {x['clave'] for x in re}==set(m);assert all(s[x['clave']]['estado_414']=='P' and x['registros_previos_cotejados']==m[x['clave']]['registros_gestion_cotejados'] and x['disposicion_previa']==m[x['clave']]['disposiciones_gestion_cotejadas'] for x in re)
 assert {x['clave'] for x in re if x['estado_propuesto']=='I_PROPUESTA'}==NEW and sum(x['estado_propuesto']=='P' for x in re)==15
 rr={x['clave']:x for x in re};assert rr['W4389000967']['resultado_ruta']=='CUSTODIA_HISTORICA_RELOCALIZADA_COTEJO' and 'CUSTODIA_PRIVADA_HISTORICA_REGISTRADA' in rr['W4389000967']['disposicion_previa'] and 'CIERRE_RUTA_ESPECIFICA_HTTP_403_NO_REINTENTO' in rr['W2145548735']['disposicion_previa']
 assert all(rr[w]['estado_propuesto']=='P' for w in ('W1512603003','W2487975772','W2145548735','W7124152923'))
 pp=rows(raw['piloto.csv']);ff=rows(raw['fuentes.csv']);assert len(pp)==892 and sum(x['etapa2']=='I' for x in pp)==308 and len(ff)==420
 assert not NEW&{x['id'] for x in pp} and not ID&{x['id'] for x in ff} and all(w.encode() not in raw['fuentes.csv'] for w in NEW)
 for n in ('piloto.csv','fuentes.csv'):assert can[n].startswith(raw[n])
 p=rows(can['piloto.csv']);f=rows(can['fuentes.csv']);assert p[:-2]==pp and f[:-2]==ff and len(p)==894 and len(f)==422 and sum(x['etapa2']=='I' for x in p)==310
 assert {x['id'] for x in p[-2:]}==NEW and {x['id'] for x in f[-2:]}==ID and all(x['etapa1']=='P' and x['etapa2']=='I' and not x['duplicado_de'] for x in p[-2:])
 assert f[-2]['doi']=='' and '10.1007/978-3-031-48539-8_11' in f[-2]['notes'] and f[-1]['doi']=='10.1109/wi-iat.2015.45'
 j=json.loads((P/'decision.json').read_text());assert j['base']==BASE and set(j['propuestas'])==NEW and j['delta_fijo']==j['delta_I_global']==2 and j['definitivas_propuesta']==814 and j['saldo_propuesta']==1532 and j['resultados_sha256']==hashlib.sha256(results).hexdigest()
 for n,r in [('piloto.csv',p[-2:]),('fuentes.csv',f[-2:])]:
  h=j['archivos'][n];assert h['filas_nuevas']==r and h['sha256']==hashlib.sha256(can[n]).hexdigest() and h['git_blob']==blob(can[n]) and h['base_blob']==blob(raw[n])
def main():
 ap=argparse.ArgumentParser();g=ap.add_mutually_exclusive_group(required=True);g.add_argument('--repo',type=pathlib.Path);g.add_argument('--base-dir',type=pathlib.Path);ap.add_argument('--candidate-dir',required=True,type=pathlib.Path);ap.add_argument('--pruebas',action='store_true');a=ap.parse_args()
 raw={n:(a.base_dir/n).read_bytes() if a.base_dir else subprocess.check_output(['git','-C',str(a.repo),'show',BASE+':'+path]) for n,(path,h) in INPUTS.items()}
 can={n:((a.candidate_dir/path).read_bytes() if (a.candidate_dir/path).is_file() else (a.candidate_dir/n).read_bytes()) for n,(path,h) in INPUTS.items()};rs=(P/'resultados-17.csv').read_bytes();verify(raw,can,rs)
 if a.pruebas:
  tests=[];x=can.copy();x['piloto.csv']+=x['piloto.csv'][len(raw['piloto.csv']):];tests.append((x,rs,'duplicado'))
  x=can.copy();x['piloto.csv']=x['piloto.csv'].replace(b'C\xc3\xa9sar',b'X\xc3\xa9sar',1);tests.append((x,rs,'fila previa alterada'))
  x=can.copy();x['fuentes.csv']=x['fuentes.csv'].replace(b'taller EMAS,,https://',b'taller EMAS,10.1007/978-3-031-48539-8_11,https://');assert x['fuentes.csv']!=can['fuentes.csv'];tests.append((x,rs,'DOI trasladado'))
  tests.append((can,rs.replace(b'W1512603003,P,',b'W1512603003,I_PROPUESTA,'),'reserva como inclusion'))
  for cc,rr,n in tests:
   try:verify(raw,cc,rr)
   except AssertionError:print('negativo correcto:',n)
   else:raise AssertionError(n)
 print('OK: 17 gestiones; 2 I fijas, 15 P, maestros anteriores intactos.')
if __name__=='__main__':main()
