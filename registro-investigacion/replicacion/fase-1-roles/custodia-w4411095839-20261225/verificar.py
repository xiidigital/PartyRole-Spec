#!/usr/bin/env python3
import argparse,hashlib,json,csv
from pathlib import Path
a=argparse.ArgumentParser();a.add_argument('--raiz',type=Path,default=Path('.'));r=a.parse_args().raiz
m=json.loads((r/'registro-investigacion/replicacion/fase-1-roles/custodia-w4411095839-20261225/manifiesto.json').read_text())
v=m['record']
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
b=(r/v['path']).read_bytes()
assert v['id']=='W4411095839' and v['licencia']=='CC BY 4.0' and not v['modified']
assert b.startswith(b'%PDF') and len(b)==v['bytes'] and hashlib.sha256(b).hexdigest()==v['sha256'] and blob(b)==v['git_blob']
p=(r/'registro-investigacion/piloto.csv').read_bytes()
assert blob(p)==m['pilot'] and blob((r/'02-bibliografia/fuentes.csv').read_bytes())==m['sources']
with (r/'registro-investigacion/piloto.csv').open() as f:
 matches=[x for x in csv.DictReader(f) if x['id']==v['id']]
assert len(matches)==1 and matches[0]['etapa2']=='E1'
i=m['inventory'];assert i['matches_ref_pub']+i['match_other_repo_path']+i['new_public_preservation']+i['not_published']==41
print('OK: original exacto CC BY, E1 histórico preservado, piloto y fuentes intactos.')
