#!/usr/bin/env python3
"""Proyección bibliográfica por lista blanca; no publica afiliaciones ni contactos."""
import argparse,json,hashlib,pathlib,re
ROOT=pathlib.Path(__file__).resolve().parent
CONTACTO=re.compile(r'(?i)[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}|\b(?:tel(?:ephone)?|fax|phone|e-mail|email|correspond(?:ence|ing))\s*[:.]?\s*[+\d]')
def proyectar(body):
 r=json.loads(body);m=r['meta'];ret={'meta':{k:m[k] for k in ('count','page','per_page')},'results':[]}
 for w in r['results']:
  # Solo los campos precisos para reconstruir la arista y la cita bibliográfica.
  x={k:w.get(k) for k in ('id','doi','title','publication_year')}
  x['authorships']=[{'author':{'display_name':(a.get('author') or {}).get('display_name','')}} for a in w.get('authorships',[])]
  assert not CONTACTO.search(json.dumps(x,ensure_ascii=False))
  ret['results'].append(x)
 return (json.dumps(ret,ensure_ascii=False,indent=2)+'\n').encode()
def sha(b):return hashlib.sha256(b).hexdigest()
def comprobar(privado):
 r=json.loads((ROOT/'run.json').read_text())
 for q in r['queries']:
  b=(privado/q['original_file']).read_bytes()
  assert sha(b)==q['original_sha256'] and len(b)==q['original_bytes']
  y=proyectar(b);assert y==(ROOT/q['projection_file']).read_bytes()
 print('Cinco proyecciones por lista blanca coinciden con la custodia privada autorizada.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--private-originals-dir',required=True,type=pathlib.Path);comprobar(p.parse_args().private_originals_dir)
