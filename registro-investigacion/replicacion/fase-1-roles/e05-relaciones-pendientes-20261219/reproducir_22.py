#!/usr/bin/env python3
"""Two clean offline rebuilds; compare matrix and crosswalk bytes."""
import hashlib,json,pathlib,shutil,subprocess,tempfile
R=pathlib.Path(__file__).parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
with tempfile.TemporaryDirectory(prefix='e05-22-repro-') as td:
 root=pathlib.Path(td); copies=[]
 for n in ('run-a','run-b'):
  dst=root/n;shutil.copytree(R,dst,ignore=shutil.ignore_patterns('__pycache__','reproduction_22.json'))
  subprocess.run(['python3','-B','conciliar_22.py'],cwd=dst,check=True,stdout=subprocess.DEVNULL)
  subprocess.run(['python3','-B','verificar_22.py'],cwd=dst,check=True,stdout=subprocess.DEVNULL)
  copies.append({name:sha(dst/name) for name in ('matriz-22-combinaciones.csv','cruce-filas-validas-22.csv','auditoria-etiquetas-por-pagina.csv','registro-segunda-lectura.csv')})
if copies[0]!=copies[1]:raise SystemExit('FALLO: dos reconstrucciones difieren byte a byte')
out={'modo':'offline; dos copias temporales limpias; sin llamadas de red','corridas':copies,'iguales_byte_a_byte':True}
(R/'reproduction_22.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('REPRODUCCIÓN DOBLE VERIFICADA: matriz, cruce y auditoría idénticos; cada copia pasó el verificador.')
