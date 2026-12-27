"""Controles negativos en copias temporales, sin alterar la custodia."""
import tempfile, shutil
import verificar as v
from pathlib import Path
import sys
root=Path(sys.argv[1])
old=v.D
for archivo,antes,despues in [
 ('peticiones.jsonl','"salida": null','"salida": "continua"'),
 ('peticiones.jsonl','"declaradas": 0','"declaradas": 1'),
 ('peticiones.jsonl','"estado": "LISTA"','"estado": "AUSENTE"'),
 ('peticiones.jsonl','2026-12-12','2026-12-13'),
 ('peticiones.jsonl','W2972375652','W2972375653'),
 ('proyeccion.json','W2092140509','W2092140510'),
 ('pares.csv','W2048180810','W2048180811')]:
    with tempfile.TemporaryDirectory() as tmp:
        v.D=Path(tmp)
        for f in old.iterdir():
            if f.is_file():shutil.copy(f,v.D)
        p=v.D/archivo
        s=p.read_text()
        assert antes in s
        p.write_text(s.replace(antes,despues,1))
        try:v.verificar(root)
        except AssertionError:print('Alteración detectada',archivo,antes)
        else:raise RuntimeError('Alteración no detectada')
