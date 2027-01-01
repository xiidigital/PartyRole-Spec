#!/usr/bin/env python3
import argparse, hashlib, html.parser, json, subprocess
from pathlib import Path
DOCKER=["env","-u","DOCKER_HOST","-u","DOCKER_CONTEXT","-u","DOCKER_TLS","-u","DOCKER_TLS_VERIFY","-u","DOCKER_CERT_PATH","docker","--host=unix:///var/run/docker.sock"]
BASE="https://127.0.0.1:8443"
ENDPOINT="/webtools/control/scheduleServiceSync"
class VisibleText(html.parser.HTMLParser):
 def __init__(self): super().__init__();self.parts=[]
 def handle_data(self,d):
  value=' '.join(d.split())
  if value:self.parts.append(value)
def outcome(body):
 p=VisibleText();p.feed(body.decode('utf-8','replace'))
 try:value=p.parts[p.parts.index('responseMessage')+1]
 except (ValueError,IndexError):value='unknown'
 return value if value in {'success','error','fail'} else 'unknown'
def main():
 ap=argparse.ArgumentParser()
 ap.add_argument('--container',required=True);ap.add_argument('--root',required=True);ap.add_argument('--id',required=True);ap.add_argument('--service',required=True);ap.add_argument('--parameters',required=True);ap.add_argument('--cookie-path',required=True)
 a=ap.parse_args(); root=Path(a.root); raw=root/'raw';raw.mkdir(mode=0o700,parents=True,exist_ok=True)
 parameters=json.loads(a.parameters)
 request={'endpoint':ENDPOINT,'transport':{'SERVICE_NAME':a.service,'_RUN_SYNC_':'Y','POOL_NAME':'','submitButton':'Submit'},'service_parameters':parameters}
 (root/(a.id+'-request.json')).write_text(json.dumps(request,ensure_ascii=False,sort_keys=True)+'\n');(root/(a.id+'-request.json')).chmod(0o600)
 inside='/tmp/ofbiz-'+a.id
 args=DOCKER+['exec',a.container,'curl','-k','-sS','--max-time','60','-b',a.cookie_path,'-c',a.cookie_path,'-D',inside+'.headers','-o',inside+'.html','-w','%{http_code}','-X','POST']
 for k,v in request['transport'].items():args += ['--data-urlencode',f'{k}={v}']
 for k,v in parameters.items():args += ['--data-urlencode',f'{k}={v}']
 args += [BASE+ENDPOINT]
 proc=subprocess.run(args,capture_output=True,text=True)
 if proc.returncode: raise SystemExit('curl transport failed; no retry performed')
 body=subprocess.run(DOCKER+['exec',a.container,'cat',inside+'.html'],capture_output=True,check=True).stdout
 headers=subprocess.run(DOCKER+['exec',a.container,'cat',inside+'.headers'],capture_output=True,check=True).stdout
 (raw/(a.id+'.html')).write_bytes(body);(raw/(a.id+'.headers')).write_bytes(headers)
 (raw/(a.id+'.html')).chmod(0o600);(raw/(a.id+'.headers')).chmod(0o600)
 record={'id':a.id,'service':a.service,'http_status':proc.stdout.strip(),'response_message':outcome(body),'source_html':{'filename':a.id+'.html','bytes':len(body),'sha256':hashlib.sha256(body).hexdigest(),'retained_private':True}}
 with (root/'calls.jsonl').open('a') as f:f.write(json.dumps(record,sort_keys=True)+'\n')
 print(json.dumps(record,sort_keys=True))
 if record['http_status']!='200' or record['response_message']!='success':raise SystemExit('non-success; inspect saved response before any retry')
if __name__=='__main__':main()
