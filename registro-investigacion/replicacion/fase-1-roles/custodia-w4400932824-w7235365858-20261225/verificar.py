#!/usr/bin/env python3
"""Verifica los originales públicos, sin red ni cambios en selección."""
import argparse,hashlib,json
from pathlib import Path
a=argparse.ArgumentParser();a.add_argument('--raiz',type=Path,default=Path('.'));a=a.parse_args()
r=a.raiz;d=r/'registro-investigacion/replicacion/fase-1-roles/custodia-w4400932824-w7235365858-20261225';m=json.loads((d/'manifiesto.json').read_text())
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
assert len(m['records'])==2 and {x['id'] for x in m['records']}=={'W4400932824','W7235365858'}
for v in m['records']:
 assert v['licencia']=='CC BY 4.0' and not v['modificado'] and v['estado'].startswith('P;')
 b=(r/v['path']).read_bytes()
 assert b.startswith(b'%PDF') and len(b)==v['bytes'] and hashlib.sha256(b).hexdigest()==v['sha256'] and blob(b)==v['git_blob']
assert blob((r/'registro-investigacion/piloto.csv').read_bytes())==m['pilot']
assert blob((r/'02-bibliografia/fuentes.csv').read_bytes())==m['sources']
print('OK: dos PDF exactos CC BY, tamaños, hashes y blobs verificados; piloto/fuentes intactos.')
