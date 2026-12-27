import verificar as v
from pathlib import Path
import shutil,tempfile,sys
root=Path(sys.argv[1])
old=v.D
v.comprobar(root)
for archivo,a,b in [('recibos.jsonl','PRIVACIDAD','TERMINAL'),('recibos.jsonl','"lote": 4','"lote": 5'),('recibos.jsonl','"http": 200','"http": 429'),('estado.csv','NINGUNA','I'),('estado.csv','RESERVA_IDENTIDAD','SIN_CONSULTA'),('estado.csv','SIN_CONSULTA','RETENIDO_PRIVACIDAD'),('estado.csv','RETENIDO_PRIVACIDAD','NULO')]:
    with tempfile.TemporaryDirectory() as tmp:
        v.D=Path(tmp)
        for f in old.iterdir():
            if f.is_file():shutil.copy(f,v.D)
        p=v.D/archivo;s=p.read_text();assert a in s;p.write_text(s.replace(a,b,1))
        try:v.comprobar(root)
        except AssertionError:print('Detectado',a)
        else:raise RuntimeError(a)
