import argparse,datetime as dt,getpass,hashlib,json,pathlib,time,urllib.error,urllib.parse,urllib.request,re
from decimal import Decimal
SRC=pathlib.Path(__file__).resolve().parent
parser=argparse.ArgumentParser(description='Procedimiento histórico, no repetir sin nueva autorización.')
parser.add_argument('--verificar-plan',action='store_true',help='Valida la lista sin red, clave ni escritura.')
parser.add_argument('--salida-privada',type=pathlib.Path,help='Directorio nuevo, fuera del expediente y de cualquier checkout del repositorio.')
args=parser.parse_args()
seed=(SRC/'directas-28-semillas.txt').read_bytes(); assert hashlib.sha256(seed).hexdigest()=='5c265a461d12813bec7059b7f18d6a8ba105b35f5456357560e838d51ae3180d'
ids=seed.decode().splitlines();assert len(ids)==len(set(ids))==28 and all(re.fullmatch(r'W\d+',w) for w in ids)
if args.verificar_plan:
 print('PLAN SIN RED: resumenes, 28 W, fuente directas-28-semillas.txt; salida recibos-resumenes.jsonl y proyecciones-resumenes.jsonl')
 raise SystemExit(0)
if args.salida_privada is None:parser.error('se requiere --salida-privada en un directorio nuevo')
P=args.salida_privada.resolve()
checkout=next((p for p in (SRC,*SRC.parents) if (p/'.git').exists()),None)
if P.exists() or P.is_relative_to(SRC) or (checkout is not None and P.is_relative_to(checkout)):
 parser.error('la salida debe ser nueva y quedar fuera del expediente y checkout; no se sobrescribe nada')
P.mkdir(mode=0o700,parents=False,exist_ok=False)
key=getpass.getpass('OpenAlex API key (no echo): '); assert key
class NC(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*args,**kwargs):return None
op=urllib.request.build_opener(NC());sha=lambda b:hashlib.sha256(b).hexdigest();now=lambda:dt.datetime.now(dt.timezone.utc).isoformat();spent=Decimal(0);receipts=[];projections=[]
def checkpoint():
 for f,rows in [('recibos-resumenes.jsonl',receipts),('proyecciones-resumenes.jsonl',projections)]:
  b=''.join(json.dumps(x,ensure_ascii=False,sort_keys=True)+'\n' for x in rows).encode();assert key.encode() not in b;(P/f).write_bytes(b)
def req(path,params):
 global spent
 safe='https://api.openalex.org'+path+'?'+urllib.parse.urlencode(params);url='https://api.openalex.org'+path+'?'+urllib.parse.urlencode({**params,'api_key':key});start=now();time.sleep(1.1)
 try:
  with op.open(urllib.request.Request(url,headers={'Accept':'application/json','User-Agent':'PartyRole research bibliographic metadata'}),timeout=35) as r:
   raw=r.read();heads={n:r.headers.get(n) for n in ['X-RateLimit-Remaining-USD','X-RateLimit-Cost-USD']};status=r.status
 except urllib.error.HTTPError as e: return None,{'http':e.code,'estado':'HTTP_ERROR_NO_RETRY','inicio_utc':start,'fin_utc':now(),'sha256_peticion':sha(safe.encode())}
 except Exception as e:return None,{'http':None,'estado':type(e).__name__+'_NO_RETRY','inicio_utc':start,'fin_utc':now(),'sha256_peticion':sha(safe.encode())}
 try: o=json.loads(raw);spent+=Decimal(heads.get('X-RateLimit-Cost-USD') or '0')
 except Exception:return None,{'http':status,'estado':'RESERVA_JSON_O_CUOTA','inicio_utc':start,'fin_utc':now(),'sha256_peticion':sha(safe.encode())}
 return o,{'http':status,'estado':'HTTP200','inicio_utc':start,'fin_utc':now(),'sha256_peticion':sha(safe.encode()),'sha256_original':sha(raw),'bytes_original':len(raw),'remaining':heads.get('X-RateLimit-Remaining-USD')}
q,meta=req('/rate-limit',{});cap=q.get('rate_limit',{}) if q else {}; avail=Decimal(str(cap.get('daily_remaining_usd',-1))); print('QUOTA', 'OK' if avail>Decimal('0.005') else 'STOP',flush=True)
if avail<=Decimal('0.005'): raise SystemExit(1)
fields=['id','doi','title','publication_year','abstract_inverted_index']
for off in range(0,len(ids),100):
 batch=ids[off:off+100];index=off//100+1
 if spent>=Decimal('0.005'):break
 o,rec=req('/works',{'filter':'ids.openalex:'+'|'.join(batch),'per_page':100,'page':1,'corpus':'core','select':','.join(fields)});rec.update(lote=index,solicitados=batch)
 if o is None:
  receipts.append(rec);checkpoint();print('lote',index,rec['estado'],rec['http'],flush=True)
  if rec['http'] in (401,403,429,None):break
  continue
 m=o.get('meta',{});rs=o.get('results',[]);ret=[str(x.get('id','')).rsplit('/',1)[-1] for x in rs];valid=m.get('count')==len(rs)<=len(batch) and m.get('page')==1 and len(ret)==len(set(ret)) and set(ret)<=set(batch)
 if not valid:rec['estado']='RESERVA_IDENTIDAD_O_PAGINA';receipts.append(rec);checkpoint();print('lote',index,rec['estado'],flush=True);break
 proj={'lote':index,'results':[{k:x.get(k) for k in fields} for x in rs],'no_devueltos':sorted(set(batch)-set(ret))};data=(json.dumps(proj,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode();assert key.encode() not in data;rec.update(estado='TERMINAL',devueltos=len(rs),no_devueltos=len(proj['no_devueltos']),sha256_proyeccion=sha(data));projections.append(proj);receipts.append(rec);checkpoint();print('lote',index,'exactos',len(rs),'ausentes',len(proj['no_devueltos']),flush=True)
 try:remain=Decimal(rec.get('remaining') or '-1')
 except:remain=Decimal(-1)
 if remain<Decimal('0.01'):break
print('FIN',len(receipts),sum(len(x['results']) for x in projections),'coste cuota',spent,flush=True)
