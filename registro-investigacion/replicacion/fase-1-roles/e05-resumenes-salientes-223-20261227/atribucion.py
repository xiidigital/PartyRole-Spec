from plan import *
import subprocess,sys
def walk(v,p):
 if isinstance(v,dict):
  for key,x in v.items():walk(x,p+[key])
 elif isinstance(v,list):
  for x in v:walk(x,p+['[]'])
 elif isinstance(v,str):
  for k in re.findall(r'[Ww]\d+',v):
   if k.upper() in base:counts['.'.join(p)]+=1
counts=collections.Counter()
for r in rows(Path('public/historia.csv').read_bytes()):
 if r['W']:
  if r['ruta'].endswith('.json'):walk(json.loads(subprocess.check_output(['git','-C',sys.argv[1],'cat-file','blob',r['objeto']])),[])
  else:counts[Path(r['ruta']).name]+=1
print(counts)
