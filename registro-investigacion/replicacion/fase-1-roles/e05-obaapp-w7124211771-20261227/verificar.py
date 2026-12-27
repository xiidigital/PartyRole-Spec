#!/usr/bin/env python3
from pathlib import Path
import argparse,csv,io,hashlib,collections,subprocess,json
BASE='826783a76a406978c77278b7c9c72c1c0920b987'; W='W7124211771'; SRC='SRC-0431'
INPUTS={'piloto.csv':('registro-investigacion/piloto.csv','b9cec9388b9f1fd491eee5c2c94998d00f408dd6'),'fuentes.csv':('02-bibliografia/fuentes.csv','7d180af02fb0f8f976d6d050477c11c28967393b'),'seis-prioridades.csv':('registro-investigacion/replicacion/fase-1-roles/adenda-seleccion-y-recibos-20261224/seis-prioridades.csv','8e33ba099d379b615665202095068b2412075a0a'),'cohorte.csv':('registro-investigacion/replicacion/fase-1-roles/e05-cruce-5757-adenda52-20261227/salida/cohorte.csv','ac24b233a437b583fae6a0570648c9b300e6c3c5')}
def rows(x):return list(csv.DictReader(io.StringIO(x.decode(),newline='')))
def blob(x):return hashlib.sha1(f'blob {len(x)}\0'.encode()+x).hexdigest()
def verify(raw,cand):
 for n,(_,sha) in INPUTS.items(): assert blob(raw[n])==sha,n
 for n in ('cohorte.csv','seis-prioridades.csv'): assert cand[n]==raw[n],f'antecedente histórico modificado en candidato: {n}'
 p=rows(raw['piloto.csv']); f=rows(raw['fuentes.csv']); co=rows(raw['cohorte.csv']); hi=rows(raw['seis-prioridades.csv']);assert len(co)==2346 and [x['estado'] for x in co if x['identidad']==W]==['P'];assert [x['dictamen'] for x in hi if x['id_openalex']==W]==['P']
 assert len(p)==885 and len(f)==413 and sum(x['etapa2']=='I' for x in p)==302
 assert not any(x['id']==W for x in p) and not any(x['id']==SRC or W in x['notes'] for x in f)
 for n in ('piloto.csv','fuentes.csv'):assert cand[n].startswith(raw[n]),n
 pp=rows(cand['piloto.csv']); ff=rows(cand['fuentes.csv']); assert len(pp)==886 and len(ff)==414 and pp[:-1]==p and ff[:-1]==f
 r=pp[-1]; s=ff[-1]; assert r['id']==W and r['etapa1']=='P' and r['etapa2']=='I' and not r['duplicado_de'] and not r['pendiente']
 assert s['id']==SRC and s['doi']=='' and s['status']=='I parcial etapa 2' and s['url']=='https://people.cs.ksu.edu/~sdeloach/publications/Conference/aamas2014_twopage.pdf' and 'DOI de índice 10.65109/ahjm1476' in s['notes'] and 'sin equivalencia binaria acreditada' in s['notes']
 assert 'dos lecturas independientes' in r['motivo_etapa2'] and 'RQ-03;RQ-04;RQ-05' in r['motivo_etapa2'] and '604f82b7edca6caa4ad37b0f7696291dd2163926d2c6f2f6a18e8ff1f197e908' in s['notes']
 assert sum(x['etapa2']=='I' for x in pp)==303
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
  x=cand.copy();x['fuentes.csv']=x['fuentes.csv'].replace(b'copia de autor),,https://',b'copia de autor),10.65109/ahjm1476,https://');cases.append((raw,x,'doi-trasladado'))
  x=cand.copy();x['cohorte.csv']=x['cohorte.csv'].replace(b'W7124211771,P,,',b'W7124211771,D,,');assert x['cohorte.csv']!=cand['cohorte.csv'];cases.append((raw,x,'cohorte-candidata-alterada'))
  x=cand.copy();x['seis-prioridades.csv']+=b'\n';cases.append((raw,x,'prioridades-candidatas-alteradas'))
  for rr,cc,name in cases:
   try:verify(rr,cc)
   except AssertionError:print('negativo correcto:',name)
   else:raise AssertionError('sin deteccion: '+name)
 print('OK: 885→886 piloto, 302→303 I, 413→414 fuentes, antecedente P exacto, única alta propuesta.')
if __name__=='__main__':main()
