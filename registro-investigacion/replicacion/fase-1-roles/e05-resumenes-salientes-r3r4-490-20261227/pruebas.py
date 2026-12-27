"""Alteraciones sobre copias temporales. Sin acceso de red."""
import tempfile,shutil,sys
from pathlib import Path
import verificar as v
m=Path(sys.argv[1])/'registro-investigacion/replicacion/fase-1-roles/e05-metadatos-salientes-69-terminales-20261227'
original=v.D
v.cotejar(m)
for f,a,b in [('criba.csv','NINGUNA','I'),('criba.csv','RETENIDO','NULO'),('criba.csv','RESERVA','COTEJADO'),('criba.csv','SIN_CONSULTA','NULO'),('recibos.jsonl','PRIVACIDAD','TERMINAL'),('recibos.jsonl','"n_alias": 0','"n_alias": 1'),('cola-490-W.txt','W2012280568','W2484876523')]:
    with tempfile.TemporaryDirectory() as tmp:
        v.D=Path(tmp)
        for p in original.iterdir():
            if p.is_file():shutil.copy(p,v.D)
        p=v.D/f;s=p.read_text();assert a in s;p.write_text(s.replace(a,b,1))
        try:v.cotejar(m)
        except AssertionError:print('Detectado',a)
        else:raise RuntimeError(f)
