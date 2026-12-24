"""Controles no destructivos: solo en checkout aislado, restauración exacta incluso ante fallo."""
from pathlib import Path
import subprocess,sys,json
P=Path(__file__).resolve().parent
ROOT=P.parents[3]
cases=[('identidad_piloto',ROOT/'registro-investigacion/piloto.csv',b'W7223121227',b'W7223121228'),
('dictamen_E1',P/'dictamenes.csv',b'W2048559431',b'W2048559432'),
('falso_recibo_propio',P/'recibos-incidentales.csv',b',no,',b',si,'),
('saldo_incorrecto',P/'resultado-verificacion.json',b'"definitivas": 504',b'"definitivas": 505'),
('captura_r6_alterada_sin_actualizar_huella',P.parent/'salientes-43-nuevas-20261222/citas-entrantes-43/W2039048406-p1.json',b'Automated Multi-Agent Organization Design: From Architecture Search to Organizational Learning',b'Automated Multi-Agent Organization Design: Titulo alterado')]
out={}
for name,p,a,b in cases:
    original=p.read_bytes();assert a in original
    try:
        p.write_bytes(original.replace(a,b,1))
        r=subprocess.run([sys.executable,str(P/'verificar.py')],capture_output=True)
        assert r.returncode!=0,name
        out[name]='rechazado'
    finally:p.write_bytes(original)
assert subprocess.run([sys.executable,str(P/'verificar.py')],capture_output=True).returncode==0
print(json.dumps(out,ensure_ascii=False,sort_keys=True,indent=2))
