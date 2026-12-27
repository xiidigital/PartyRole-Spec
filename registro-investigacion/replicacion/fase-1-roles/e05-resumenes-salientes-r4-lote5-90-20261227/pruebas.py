import tempfile,sys,shutil
from pathlib import Path
import verificar as v
root=Path(sys.argv[1])
old=v.D
v.verificar(root)
for archivo,a,b in [('recibos.jsonl','"lote": 5','"lote": 4'),('recibos.jsonl','"n_alias": 0','"n_alias": 1'),('recibos.jsonl','TERMINAL','PARCIAL'),('criba.csv','NINGUNA','I'),('criba.csv','RESERVA','COTEJADO'),('criba.csv','NULO','RESERVA'),('criba.csv',',A,1,',',A,2,'),('cola-90.txt',(old/'cola-90.txt').read_text().split()[0],'W1986429088')]:
    with tempfile.TemporaryDirectory() as tmp:
        v.D=Path(tmp)
        for f in old.iterdir():
            if f.is_file():shutil.copy(f,v.D)
        p=v.D/archivo;s=p.read_text();assert a in s;p.write_text(s.replace(a,b,1))
        try:v.verificar(root)
        except AssertionError:print('Detectado',a)
        else:raise RuntimeError(a)
