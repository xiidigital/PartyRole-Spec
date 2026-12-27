#!/usr/bin/env python3
from pathlib import Path
import argparse,csv,io,hashlib,collections,subprocess,json
BASE='8f79325a7524238e4a220cfb21f89d2986cfe179'; W='W83426704'; SRC='SRC-0432'
INPUTS={'piloto.csv':('registro-investigacion/piloto.csv','2066b8c04f19b88ec76b4d0a8654bec8ec2ddc6d'),'fuentes.csv':('02-bibliografia/fuentes.csv','e11e3a5997e834c696e7f2def5a7a030926f1f22'),'proyeccion-1549-SOLO-SI-419.csv':('registro-investigacion/replicacion/fase-1-roles/e05-saldo419-posibles-20261227/saldo/proyeccion-1549-SOLO-SI-419.csv','4ee753396fff994c519b41a9954cbbe5cc910116'),'cohorte.csv':('registro-investigacion/replicacion/fase-1-roles/e05-cruce-5757-adenda52-20261227/salida/cohorte.csv','ac24b233a437b583fae6a0570648c9b300e6c3c5')}
def rows(x):return list(csv.DictReader(io.StringIO(x.decode(),newline='')))
def blob(x):return hashlib.sha1(f'blob {len(x)}\0'.encode()+x).hexdigest()
def verify(raw,cand):
 for n,(_,sha) in INPUTS.items(): assert blob(raw[n])==sha,n
 for n in ('cohorte.csv','proyeccion-1549-SOLO-SI-419.csv'): assert cand[n]==raw[n],f'antecedente histórico modificado en candidato: {n}'
 p=rows(raw['piloto.csv']); f=rows(raw['fuentes.csv']); co=rows(raw['cohorte.csv']); hi=rows(raw['proyeccion-1549-SOLO-SI-419.csv']);assert len(co)==2346 and [x['estado'] for x in co if x['identidad']==W]==['P'];assert [x['estado_414'] for x in hi if x['clave']==W]==['P']
 assert len(p)==886 and len(f)==414 and sum(x['etapa2']=='I' for x in p)==303 and sum(x['etapa2']=='E1' for x in p)==47
 assert not any(x['id']==W for x in p) and not any(x['id']==SRC or W in x['notes'] for x in f)
 for n in ('piloto.csv','fuentes.csv'):assert cand[n].startswith(raw[n]),n
 pp=rows(cand['piloto.csv']); ff=rows(cand['fuentes.csv']); assert len(pp)==887 and len(ff)==415 and pp[:-1]==p and ff[:-1]==f
 r=pp[-1]; s=ff[-1]; assert r['id']==W and r['etapa1']=='P' and r['etapa2']=='E1' and not r['duplicado_de'] and not r['pendiente']
 assert s['id']==SRC and s['doi']=='' and s['status']=='E1 etapa 2' and s['url']=='https://u.cs.biu.ac.il/~kaminkg/publications/papers/aamas13challenge.pdf' and 'DOI de índice 10.5555/2484920.2485047' in s['notes'] 
 assert 'dos lecturas independientes' in r['motivo_etapa2'] and 'objeto de investigación fuera del alcance' in r['motivo_etapa2'] and 'aa70a3dac8cdc3ad4836d1a8e5dabc6a3cf96ee578c8fab0df761e85c79038e6' in s['notes']
 assert sum(x['etapa2']=='I' for x in pp)==303 and sum(x['etapa2']=='E1' for x in pp)==48
 manifest=json.loads((Path(__file__).parent/'decision.json').read_text())
 for n,row in [('piloto.csv',r),('fuentes.csv',s)]:
  item=manifest['archivos'][n]; assert row==item['fila_nueva'] and hashlib.sha256(cand[n]).hexdigest()==item['sha256'] and blob(cand[n])==item['git_blob']

def main():
 a=argparse.ArgumentParser();q=a.add_mutually_exclusive_group(required=True);q.add_argument('--repo',type=Path);q.add_argument('--base-dir',type=Path);a.add_argument('--candidate-dir',required=True,type=Path);a.add_argument('--pruebas',action='store_true');z=a.parse_args()
 raw={n:((z.base_dir/n).read_bytes() if z.base_dir else subprocess.check_output(['git','-C',str(z.repo),'show',BASE+':'+path])) for n,(path,_) in INPUTS.items()}
 cand={n:((z.candidate_dir/INPUTS[n][0]).read_bytes() if (z.candidate_dir/INPUTS[n][0]).is_file() else (z.candidate_dir/n).read_bytes()) for n in INPUTS};verify(raw,cand)
 if z.pruebas:
  # A duplicate, a rewrite of the previous row, a non-ratified historical D and a DOI assigned to the copy cannot pass.
  cases=[]
  x=cand.copy();x['piloto.csv']+=x['piloto.csv'][len(raw['piloto.csv']):];cases.append((raw,x,'duplicado'))
  x=cand.copy();x['piloto.csv']=x['piloto.csv'].replace(b'C\xc3\xa9sar',b'X\xc3\xa9sar',1);cases.append((raw,x,'alteracion-historica'))
  x=cand.copy();x['fuentes.csv']=x['fuentes.csv'].replace(b'copia alojada por autor),,https://',b'copia alojada por autor),10.5555/2484920.2485047,https://');cases.append((raw,x,'doi-trasladado'))
  x=cand.copy();x['cohorte.csv']=x['cohorte.csv'].replace(b'W83426704,P,,',b'W83426704,D,,');assert x['cohorte.csv']!=cand['cohorte.csv'];cases.append((raw,x,'cohorte-candidata-alterada'))
  x=cand.copy();x['proyeccion-1549-SOLO-SI-419.csv']+=b'\n';cases.append((raw,x,'saldo-candidato-alterado'))
  for rr,cc,name in cases:
   try:verify(rr,cc)
   except AssertionError:print('negativo correcto:',name)
   else:raise AssertionError('sin deteccion: '+name)
 print('OK: 886→887 piloto, 303 I sin cambio, 47→48 E1 etapa 2, 414→415 fuentes, antecedente P exacto, única alta propuesta.')
if __name__=='__main__':main()
