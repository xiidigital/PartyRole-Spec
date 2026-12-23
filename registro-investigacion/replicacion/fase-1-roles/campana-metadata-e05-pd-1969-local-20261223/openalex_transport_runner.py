#!/usr/bin/env python3
"""Opt-in OpenAlex transport runner; offline by default, never retries a call."""
from __future__ import annotations
import argparse,csv,hashlib,json,os,re,sys,time,urllib.error,urllib.parse,urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
PKG=Path(__file__).resolve().parent
CALLS=PKG/'transport-calls.csv'; MEMBERS=PKG/'transport-membership.csv'; MANIFEST=PKG/'transport-manifest.json'
RAW=PKG/'responses'/'raw'; LEDGER=PKG/'response-ledger.csv'; ATTEMPTS=PKG/'attempts.jsonl'
AUTH_SCOPE='OPENALEX_E05_1708_EXACT_REQUESTS'
LEDGER_FIELDS=['call_id','cohorte','identidad','id_openalex_solicitado','doi_esperado','id_openalex_respuesta','doi_respuesta','dois_locations_respuesta','doi_match_kind','dois_solicitados_convergentes','ids_solicitados_convergentes','alias_a_superviviente','estado','resumen_presente','resumen_asignable_a_edicion','http','inicio_cdmx','fin_cdmx','archivo_json','sha256_respuesta','error']

def read_csv(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def sha(b):return hashlib.sha256(b).hexdigest()
def now_cdmx():return datetime.now(ZoneInfo('America/Mexico_City')).isoformat(timespec='seconds')
def norm_id(value):
 m=re.search(r'W\d+',value or '')
 return m.group(0) if m else ''
def norm_doi(value):
 value=(value or '').strip().lower()
 return re.sub(r'^https?://(?:dx\.)?doi\.org/','',value).rstrip('/')
def validate_id_batch(ids):
 if len(ids)>100:raise ValueError('OpenAlex ID batch exceeds documented limit of 100')
 if len(ids)!=len(set(ids)):raise ValueError('duplicate OpenAlex IDs in transport batch')
 if not all(re.fullmatch(r'W\d+',x) for x in ids):raise ValueError('invalid OpenAlex ID in batch')
 return True

def validate_doi_batch(dois):
 if len(dois)>100:raise ValueError('OpenAlex DOI batch exceeds documented limit of 100')
 if len(dois)!=len(set(x.lower() for x in dois)):raise ValueError('duplicate DOI in transport batch')
 if not all(x and '|' not in x and x.strip()==x for x in dois):raise ValueError('invalid DOI delimiter or whitespace in batch')
 return True

def works_from_payload(payload):
 if isinstance(payload,dict) and isinstance(payload.get('results'),list):return [x for x in payload['results'] if isinstance(x,dict)]
 if isinstance(payload,dict) and payload.get('id'):return [payload]
 return []

def alias_map(payload):
 meta=payload.get('meta',{}) if isinstance(payload,dict) else {}
 records=meta.get('merged_ids',[]) if isinstance(meta,dict) else []
 result={}
 if isinstance(records,list):
  for rec in records:
   if isinstance(rec,dict):
    old,new=norm_id(rec.get('id','')),norm_id(rec.get('merge_into_id',''))
    if old and new:result[old]=new
 return result

def follow_alias(requested,mapping):
 cur=requested;seen=set()
 while cur in mapping:
  if cur in seen:return ''
  seen.add(cur);cur=mapping[cur]
 return cur if cur!=requested else ''

def summary_present(work):
 value=work.get('abstract_inverted_index')
 return isinstance(value,dict) and bool(value)

def location_dois(work):
 result=[]
 locations=work.get('locations',[])
 if isinstance(locations,list):
  for location in locations:
   if isinstance(location,dict):
    value=norm_doi(location.get('doi',''))
    if value and value not in result:result.append(value)
 return result

def ledger_row(member,call_id,status,http,started,finished,raw_path,raw_hash,work=None,alias='',error='',doi_match_kind='',convergent_dois='',assignable=''):
 work=work or {}
 return dict(call_id=call_id,cohorte=member['cohorte'],identidad=member['identidad'],
  id_openalex_solicitado=member['id_openalex'],doi_esperado=norm_doi(member['doi']),
  id_openalex_respuesta=norm_id(work.get('id','')),doi_respuesta=norm_doi(work.get('doi','')),
  dois_locations_respuesta='|'.join(location_dois(work)),doi_match_kind=doi_match_kind,
  dois_solicitados_convergentes='|'.join(sorted(set(convergent_dois.split('|'))-{''})),ids_solicitados_convergentes='',
  alias_a_superviviente=alias,estado=status,resumen_presente='si' if summary_present(work) else 'no',
  resumen_asignable_a_edicion=assignable,http=http,
  inicio_cdmx=started,fin_cdmx=finished,archivo_json=raw_path,sha256_respuesta=raw_hash,error=error)

def reconcile_member(member,call,payload,http,started='fixture',finished='fixture',raw_path='',raw_hash=''):
 if http==403:return ledger_row(member,call['call_id'],'HTTP_403',http,started,finished,raw_path,raw_hash)
 if http!=200:return ledger_row(member,call['call_id'],'HTTP_ERROR',http,started,finished,raw_path,raw_hash)
 if not isinstance(payload,dict):return ledger_row(member,call['call_id'],'INVALID_JSON_SHAPE',http,started,finished,raw_path,raw_hash)
 works=works_from_payload(payload);aliases=alias_map(payload);index={}
 for work in works:
  wid=norm_id(work.get('id',''))
  if wid:index.setdefault(wid,[]).append(work)
 if call['transport']=='OPENALEX_ID_LIST':
  requested=norm_id(member['id_openalex']);direct=index.get(requested,[]);alias=''
  if len(direct)>1:return ledger_row(member,call['call_id'],'AMBIGUOUS_DIRECT_ID',http,started,finished,raw_path,raw_hash)
  if direct:work=direct[0];status='MATCHED'
  else:
   survivor=follow_alias(requested,aliases)
   if not survivor:return ledger_row(member,call['call_id'],'MISSING',http,started,finished,raw_path,raw_hash)
   found=index.get(survivor,[])
   if len(found)!=1:return ledger_row(member,call['call_id'],'MERGED_SURVIVOR_MISSING' if not found else 'AMBIGUOUS_SURVIVOR',http,started,finished,raw_path,raw_hash,alias=survivor)
   work=found[0];alias=survivor;status='ALIAS_TO_SURVIVOR'
  expected=norm_doi(member['doi']);returned=norm_doi(work.get('doi',''));locations=location_dois(work)
  if expected and returned==expected:kind='PRIMARY_EXACT'
  elif expected and expected in locations:return ledger_row(member,call['call_id'],'DOI_LOCATION_ONLY_NOT_EQUIVALENT',http,started,finished,raw_path,raw_hash,work,alias,doi_match_kind='LOCATION_ONLY',assignable='no')
  elif expected and returned:return ledger_row(member,call['call_id'],'DOI_EDITION_DISCREPANCY',http,started,finished,raw_path,raw_hash,work,alias,doi_match_kind='PRIMARY_MISMATCH',assignable='no')
  elif expected:return ledger_row(member,call['call_id'],'DOI_ABSENT_IN_RESPONSE',http,started,finished,raw_path,raw_hash,work,alias,doi_match_kind='DOI_ABSENT',assignable='no')
  else:kind='ID_ONLY'
  if not summary_present(work):status='ALIAS_TO_SURVIVOR_NO_ABSTRACT' if alias else 'MATCHED_NO_ABSTRACT'
  return ledger_row(member,call['call_id'],status,http,started,finished,raw_path,raw_hash,work,alias,doi_match_kind=kind,assignable='si' if summary_present(work) else 'no')
 if call['transport']!='DOI_LIST':return ledger_row(member,call['call_id'],'UNKNOWN_TRANSPORT',http,started,finished,raw_path,raw_hash)
 # Match each requested DOI independently; result order and title are never keys.
 expected=norm_doi(member['doi'])
 primary=[w for w in works if norm_doi(w.get('doi',''))==expected]
 location=[w for w in works if expected in location_dois(w)]
 candidates={norm_id(w.get('id','')):w for w in primary+location}
 if len(candidates)>1:return ledger_row(member,call['call_id'],'AMBIGUOUS_DOI_MATCH',http,started,finished,raw_path,raw_hash,doi_match_kind='MULTIPLE_WORKS',assignable='no')
 if primary:
  work=primary[0];status='MATCHED' if summary_present(work) else 'MATCHED_NO_ABSTRACT'
  return ledger_row(member,call['call_id'],status,http,started,finished,raw_path,raw_hash,work,doi_match_kind='PRIMARY_EXACT',assignable='si' if summary_present(work) else 'no')
 if location:return ledger_row(member,call['call_id'],'DOI_LOCATION_ONLY_NOT_EQUIVALENT',http,started,finished,raw_path,raw_hash,location[0],doi_match_kind='LOCATION_ONLY',assignable='no')
 mismatches=[w for w in works if norm_doi(w.get('doi',''))]
 if len(works)==1 and mismatches:return ledger_row(member,call['call_id'],'DOI_EDITION_DISCREPANCY',http,started,finished,raw_path,raw_hash,mismatches[0],doi_match_kind='PRIMARY_MISMATCH',assignable='no')
 if works and not any(norm_doi(w.get('doi','')) or location_dois(w) for w in works):return ledger_row(member,call['call_id'],'DOI_ABSENT_IN_RESPONSE',http,started,finished,raw_path,raw_hash,doi_match_kind='DOI_ABSENT',assignable='no')
 return ledger_row(member,call['call_id'],'MISSING',http,started,finished,raw_path,raw_hash)

def reconcile_call_members(members,call,payload,http,started='fixture',finished='fixture',raw_path='',raw_hash=''):
 rows=[reconcile_member(m,call,payload,http,started,finished,raw_path,raw_hash) for m in members]
 if call['transport']=='DOI_LIST' and http==200 and isinstance(payload,dict):
  requested={norm_doi(m['doi']) for m in members}
  for row in rows:
   # A single result can be the match for another DOI in this OR batch. It is
   # not evidence of a mismatch for every other requested DOI.
   if row['estado']=='DOI_EDITION_DISCREPANCY' and row['doi_respuesta'] in requested:
    row['estado']='MISSING';row['doi_match_kind']='';row['resumen_asignable_a_edicion']='no'
 if call['transport']=='OPENALEX_ID_LIST' and http==200:
  by_survivor={}
  for row in rows:
   if row['id_openalex_respuesta']:by_survivor.setdefault(row['id_openalex_respuesta'],[]).append(row)
  for converged in by_survivor.values():
   if len(converged)>1:
    requested='|'.join(sorted({r['id_openalex_solicitado'] for r in converged}))
    for row in converged:row['ids_solicitados_convergentes']=requested
 if call['transport']=='DOI_LIST' and http==200 and isinstance(payload,dict):
  for work in works_from_payload(payload):
   matches=[]
   for member in members:
    expected=norm_doi(member['doi'])
    if expected and (norm_doi(work.get('doi',''))==expected or expected in location_dois(work)):matches.append(expected)
   matches=sorted(set(matches))
   if len(matches)>1:
    for row in rows:
     if row['doi_esperado'] in matches:row['dois_solicitados_convergentes']='|'.join(matches)
 return rows

def get_url(call):
 if call['transport']=='OPENALEX_ID_LIST':
  validate_id_batch(call['filter_value'].removeprefix('ids.openalex:').split('|'))
  query=urllib.parse.urlencode({'filter':call['filter_value'],'per_page':'100','select':call['select']})
  return call['endpoint']+'?'+query
 if call['transport']=='DOI_LIST':
  values=call['filter_value'].removeprefix('doi:').split('|')
  validate_doi_batch(values)
  query=urllib.parse.urlencode({'filter':call['filter_value'],'per_page':'100','select':call['select']})
  return call['endpoint']+'?'+query
 raise ValueError('unknown transport')

def authorization_ok(path,manifest):
 try:obj=json.loads(Path(path).read_text(encoding='utf-8'))
 except Exception:return False
 return obj.get('authorized') is True and obj.get('scope')==AUTH_SCOPE and obj.get('plan_sha256')==sha(MANIFEST.read_bytes())

def run_authorized(auth_path):
 from construir import verify as verify_inventory
 from plan_transporte import verify as verify_transport
 verify_inventory();verify_transport()
 if not authorization_ok(auth_path,json.loads(MANIFEST.read_text(encoding='utf-8'))):
  raise SystemExit('No network: authorization file missing or does not match frozen transport manifest.')
 calls=read_csv(CALLS);members=read_csv(MEMBERS)
 if LEDGER.exists() or ATTEMPTS.exists():raise SystemExit('Refusing execution: attempt/ledger already exists; no automatic retry or overwrite.')
 RAW.mkdir(parents=True,exist_ok=True)
 by_call={c['call_id']:[] for c in calls}
 for m in members:by_call[m['call_id']].append(m)
 with LEDGER.open('w',encoding='utf-8',newline='') as lf, ATTEMPTS.open('x',encoding='utf-8') as af:
  writer=csv.DictWriter(lf,fieldnames=LEDGER_FIELDS,lineterminator='\n');writer.writeheader();lf.flush();os.fsync(lf.fileno())
  for call in calls:
   started=now_cdmx(); af.write(json.dumps({'event':'started','call_id':call['call_id'],'at_cdmx':started})+'\n');af.flush();os.fsync(af.fileno())
   url=get_url(call);http=0;body=b'';error=''
   try:
    req=urllib.request.Request(url,headers={'Accept':'application/json','User-Agent':'PartyRole-Spec-E05-local-runner/1'})
    with urllib.request.urlopen(req,timeout=45) as resp:http=resp.status;body=resp.read()
   except urllib.error.HTTPError as e:
    http=e.code;body=e.read()
   except Exception as e:
    error=type(e).__name__;body=b''
   finished=now_cdmx();raw_hash=sha(body) if http else '';raw_rel=''
   if http:
    raw_file=RAW/(call['call_id']+'.json');raw_file.write_bytes(body);raw_rel=str(raw_file.relative_to(PKG))
   payload=None
   if body:
    try:payload=json.loads(body.decode('utf-8'))
    except Exception:payload=None
   call_members=by_call[call['call_id']]
   if error:rows=[ledger_row(member,call['call_id'],'NETWORK_ERROR',0,started,finished,raw_rel,raw_hash,error=error) for member in call_members]
   elif payload is None and http==200:rows=[ledger_row(member,call['call_id'],'INVALID_JSON',http,started,finished,raw_rel,raw_hash,error='invalid JSON') for member in call_members]
   else:rows=reconcile_call_members(call_members,call,payload,http,started,finished,raw_rel,raw_hash)
   for row in rows:writer.writerow(row)
   lf.flush();os.fsync(lf.fileno())
   af.write(json.dumps({'event':'completed','call_id':call['call_id'],'at_cdmx':finished,'http':http,'sha256_response':raw_hash,'error_type':error})+'\n');af.flush();os.fsync(af.fileno())
 print('Authorized transport complete; raw responses and per-identity ledger written locally. No credentials were logged.')

def main():
 p=argparse.ArgumentParser();p.add_argument('--plan',action='store_true');p.add_argument('--self-test',action='store_true');p.add_argument('--execute',action='store_true');p.add_argument('--authorization-file')
 a=p.parse_args()
 if a.self_test:
  from test_openalex_transport_offline import run_tests
  print(json.dumps(run_tests(),indent=2));return
 if a.plan:
  from construir import verify as verify_inventory
  from plan_transporte import verify as verify_transport
  verify_inventory();verify_transport()
  m=json.loads(MANIFEST.read_text(encoding='utf-8'));print(json.dumps({k:m[k] for k in ('original_requests','id_list_calls','id_call_sizes','doi_list_calls','doi_list_sizes','total_transport_calls')},indent=2));return
 if a.execute:
  if not a.authorization_file:raise SystemExit('No network: --authorization-file is required for explicit authorization.')
  run_authorized(a.authorization_file);return
 p.print_help()
if __name__=='__main__':main()
