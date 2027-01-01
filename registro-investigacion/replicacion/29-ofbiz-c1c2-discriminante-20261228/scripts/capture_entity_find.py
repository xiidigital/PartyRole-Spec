#!/usr/bin/env python3
import argparse, hashlib, html.parser, json, subprocess
from pathlib import Path
DOCKER=["env","-u","DOCKER_HOST","-u","DOCKER_CONTEXT","-u","DOCKER_TLS","-u","DOCKER_TLS_VERIFY","-u","DOCKER_CERT_PATH","docker","--host=unix:///var/run/docker.sock"]
BASE="https://127.0.0.1:8443/webtools/control/entity/find/"
FIELDS=['partyIdFrom','partyIdTo','roleTypeIdFrom','roleTypeIdTo','fromDate','thruDate','statusId','relationshipName','securityGroupId','priorityTypeId','partyRelationshipTypeId','permissionsEnumId','positionTitle','comments','lastUpdatedStamp','lastUpdatedTxStamp','createdStamp','createdTxStamp']
class Tables(html.parser.HTMLParser):
 def __init__(self): super().__init__();self.tables=[];self.table=None;self.row=None;self.cell=False
 def handle_starttag(self,t,a):
  if t=='table': self.table=[];self.tables.append(self.table)
  elif t=='tr' and self.table is not None: self.row=[];self.table.append(self.row)
  elif t in ('td','th') and self.row is not None: self.cell=True;self.row.append('')
 def handle_endtag(self,t):
  if t in ('td','th'): self.cell=False
  elif t=='tr': self.row=None
  elif t=='table': self.table=None
 def handle_data(self,d):
  if self.cell and self.row:self.row[-1]+=' '.join(d.split())
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--container',required=True);ap.add_argument('--root',required=True);ap.add_argument('--cookie-path',required=True);ap.add_argument('--id',required=True);ap.add_argument('--entity',required=True);ap.add_argument('--filters',required=True)
 a=ap.parse_args();root=Path(a.root);raw=root/'raw';raw.mkdir(mode=0o700,parents=True,exist_ok=True);filters=json.loads(a.filters)
 request={'method':'GET','path':'/webtools/control/entity/find/'+a.entity,'entity':a.entity,'filters':filters}
 (root/(a.id+'-request.json')).write_text(json.dumps(request,ensure_ascii=False,sort_keys=True)+'\n');(root/(a.id+'-request.json')).chmod(0o600)
 inside='/tmp/ofbiz-read-'+a.id
 args=DOCKER+['exec',a.container,'curl','-k','-sS','--max-time','30','-b',a.cookie_path,'-c',a.cookie_path,'-G']
 for k,v in filters.items():args += ['--data-urlencode',f'{k}={v}']
 args += ['-D',inside+'.headers','-o',inside+'.html','-w','%{http_code}',BASE+a.entity]
 proc=subprocess.run(args,capture_output=True,text=True)
 if proc.returncode:raise SystemExit('curl read failed; no retry performed')
 body=subprocess.run(DOCKER+['exec',a.container,'cat',inside+'.html'],capture_output=True,check=True).stdout
 headers=subprocess.run(DOCKER+['exec',a.container,'cat',inside+'.headers'],capture_output=True,check=True).stdout
 (raw/(a.id+'.html')).write_bytes(body);(raw/(a.id+'.headers')).write_bytes(headers);(raw/(a.id+'.html')).chmod(0o600);(raw/(a.id+'.headers')).chmod(0o600)
 text=body.decode('utf-8','replace');parsed=Tables();parsed.feed(text);rows=[]
 for table in parsed.tables:
  for row in table:
   if len(row)>=len(FIELDS)+1 and row[0].strip().lower() in {'view','edit',''} and row[1] and (row[0].lower() in {'view','edit'} or row[1].startswith('ZZZPRT_')):
    values=row[-len(FIELDS):]
    if len(values)==len(FIELDS):rows.append(dict(zip(FIELDS,values)))
 record={'id':a.id,'http_status':proc.stdout.strip(),'entity':a.entity,'filters':filters,'no_records':'No Records Found' in text,'rows':rows,'source_html':{'filename':a.id+'.html','bytes':len(body),'sha256':hashlib.sha256(body).hexdigest(),'retained_private':True}}
 (root/(a.id+'.json')).write_text(json.dumps(record,ensure_ascii=False,sort_keys=True,indent=2)+'\n');(root/(a.id+'.json')).chmod(0o600)
 print(json.dumps({'id':a.id,'http_status':record['http_status'],'entity':a.entity,'rows':len(rows),'no_records':record['no_records'],'bytes':len(body),'sha256':record['source_html']['sha256']}))
if __name__=='__main__':main()
