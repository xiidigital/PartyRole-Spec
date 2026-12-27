from pathlib import Path
import csv,json,hashlib,shutil,argparse
D=Path(__file__).resolve().parent
FIELDS='id,doi,title,publication_date,publication_date_precision,type,is_pulled,is_retracted,is_xpac'
UNSEEN='doi,title,publication_date,publication_date_precision,type,is_pulled,is_retracted,is_xpac'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):return list(csv.DictReader(p.open()))
def write(p,a,fields=None):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields or list(a[0]),lineterminator='\n');w.writeheader();w.writerows(a)
def plan(row,n):
 return dict(ordinal=n,W=row['W'],anclas_salida=row['anclas_salida'],sha256_insumos_salida=row['sha256_insumos_salida'],id_observado='SOLO_REFERENCIA_SALIENTE',campos_no_observados_en_insumos=UNSEEN,campos_solicitud_maximos=FIELDS,estado='CONDICIONAL_HISTORIA_GIT_INTEGRAL',accion='NO_EJECUTADA_EN_ESTA_AUDITORIA')
def main():
 p=argparse.ArgumentParser();p.add_argument('--respaldo',required=True,type=Path);a=p.parse_args();R=a.respaldo
 names=['ledger-novedad-160.csv','reservas-comparativas-2.csv','cola-condicional-vacia.csv','censo-sin-titulo-106.csv']
 for n in names:shutil.copyfile(R/n,D/n)
 q=[plan(r,n) for n,r in enumerate(rows(R/'cola-metadata-minima-105-CONDICIONAL.csv'),1)]
 assert len(q)==105
 write(D/'plan-metadata-minima-105-CONDICIONAL.csv',q)
 m1=json.loads((R/'manifest-novedad.json').read_text());m2=json.loads((R/'manifest-sin-titulo.json').read_text())
 m={'novedad':{k:v for k,v in m1.items() if k!='insumos_sha256'},'censo_sin_titulo':{k:v for k,v in m2.items() if k!='insumos_previos_sha256'},'plan_sha256':sha(D/'plan-metadata-minima-105-CONDICIONAL.csv'),'campos_solicitud_maximos':FIELDS,'campos_no_observados_en_insumos':UNSEEN,'respaldo_sha256':{n:sha(R/n) for n in names+['cola-metadata-minima-105-CONDICIONAL.csv','manifest-novedad.json','manifest-sin-titulo.json']},'alcance':'Una posible consulta por W solo tras cotejo íntegro de historia, autorización, ausencia de alias y reserva; no reintentar ante no retorno, privacidad o anomalía. No solicitar authors/abstract/locations/contactos. No adjudicar por título o ausencia. No ejecutar aquí.'}
 # Las huellas de raws actuales usan únicamente nombres de W, no rutas privadas.
 (D/'resumen.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
 print(m['plan_sha256'])
if __name__=='__main__':main()
