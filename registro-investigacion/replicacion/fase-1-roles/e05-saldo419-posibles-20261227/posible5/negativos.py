from verificar import *
import tempfile,shutil,subprocess,sys
for key,value in [('nulos',5),('delta_fijo',1),('peticion_sha256','0'*64)]:
 with tempfile.TemporaryDirectory() as d:
  dest=Path(d)
  for p in H.iterdir():
   if p.is_file():shutil.copy(p,dest)
  m=read(dest/'manifest.json')
  (m['recibo'] if key=='peticion_sha256' else m)[key]=value
  (dest/'manifest.json').write_text(json.dumps(m))
  (dest/'SHA256SUMS').write_text(''.join(sha(p.read_bytes())+'  '+p.name+'\n' for p in dest.iterdir() if p.name!='SHA256SUMS'))
  r=subprocess.run([sys.executable,'-B',str(dest/'verificar.py')],capture_output=True)
  assert r.returncode and b'AssertionError' in r.stderr
  print('Rechazado',key)
