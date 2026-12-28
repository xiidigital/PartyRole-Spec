#!/usr/bin/env python3
# Aislar ensayos de corrupción, no modificar entradas.
import argparse,pathlib,json,tempfile,shutil,subprocess,sys
P=pathlib.Path(__file__).resolve().parent
a=argparse.ArgumentParser();a.add_argument('--inputs',type=pathlib.Path,required=True);z=a.parse_args()
cases=['piloto456.csv','saldo-v1.csv','saldo-447.csv','e05-citas-propias-w4407248674-20261228__recibos.jsonl']
for name in cases:
 with tempfile.TemporaryDirectory(prefix='partyrole-corte-v2-neg-') as d:
  q=pathlib.Path(d)/'ins';shutil.copytree(z.inputs,q)
  f=q/name;f.write_bytes(f.read_bytes()+b'\n')
  r=subprocess.run([sys.executable,str(P/'reproducir.py'),'--inputs',str(q)],capture_output=True,text=True)
  assert r.returncode!=0 and 'AssertionError' in r.stderr,name
print('OK: 4 alteraciones rechazadas por huella de objeto.')
