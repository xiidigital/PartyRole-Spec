from pathlib import Path
import csv,json,hashlib,argparse,shutil
D=Path(__file__).resolve().parent
NAMES={
'saldo-1552.csv':'cohorte_base_1552',
'gestiones-4.csv':'cuatro_recibos_editoriales',
'recibos-2.csv':'dos_recibos_autor',
'recibos-2.json':'dos_recibos_otra',
'rutas-3.csv':'tres_busquedas_institucionales_A',
'ledger.csv':'tres_busquedas_institucionales_B',
'recibo.json':'recibo_version_relacionada',
'segundo-cotejo.csv':'segundo_cotejo_version_relacionada',
}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):return list(csv.DictReader(p.open()))
def write(p,rr):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rr[0]),lineterminator='\n');w.writeheader();w.writerows(rr)
def dictamen_projection(r):
 x=dict(r)
 x['archivo_piloto']='PILOTO_CANDIDATO_419' if x['estado_integracion']=='SOLO_PROYECCION_CONDICIONADA_419' else 'PILOTO_BASE_INTEGRADO_414'
 return x
def main():
 p=argparse.ArgumentParser();p.add_argument('--respaldo',required=True,type=Path);a=p.parse_args();P=a.respaldo
 files=('ledger-base-1552-reconciliado.csv','saldo-1550-414.csv','proyeccion-1549-SOLO-SI-419.csv','cambios-ruta-15.csv','acciones-y-carencias.csv')
 for n in files:shutil.copyfile(P/n,D/n)
 name='dictamenes-2-integrados-1-condicionado.csv'
 write(D/name,[dictamen_projection(r) for r in rows(P/name)])
 m=json.loads((P/'balance.json').read_text())
 exact={}
 for path,h in m['insumos_sha256'].items():
  name=Path(path).name
  k=('piloto_candidato_419' if 'test-candidate' in path else 'piloto_base_integrado_414') if name=='piloto.csv' else NAMES[name]
  exact[k]=h
 m['insumos_sha256']=exact
 m['respaldo_local_sha256']={n:sha(P/n) for n in (*files,'dictamenes-2-integrados-1-condicionado.csv','balance.json')}
 (D/'balance.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':main()
