import argparse, datetime as dt, getpass, hashlib, json, pathlib, time, urllib.parse, urllib.request, urllib.error
from decimal import Decimal
SRC=pathlib.Path(__file__).resolve().parent
W=['W2908020756','W3013986085','W2139056146']
BASE='https://api.openalex.org'
parser=argparse.ArgumentParser(description='Procedimiento histórico; no repetir sin nueva autorización.')
parser.add_argument('--verificar-plan',action='store_true');parser.add_argument('--salida-privada',type=pathlib.Path)
a=parser.parse_args()
if a.verificar_plan: print('PLAN sin red: 3 W exactas',W);raise SystemExit(0)
if not a.salida_privada:parser.error('requiere salida privada nueva fuera del repositorio')
ROOT=a.salida_privada.resolve();checkout=next((p for p in (SRC,*SRC.parents) if (p/'.git').exists()),None)
if ROOT.exists() or ROOT.is_relative_to(SRC) or (checkout and ROOT.is_relative_to(checkout)):parser.error('directorio privado nuevo fuera del expediente/checkout requerido')
ROOT.mkdir(mode=0o700,parents=False,exist_ok=False)
KEY=getpass.getpass('OpenAlex API key (no echo): ')
assert KEY and len(KEY)<200
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs): return None
opener=urllib.request.build_opener(NoRedirect())
digest=lambda b:hashlib.sha256(b).hexdigest()
now=lambda:dt.datetime.now(dt.timezone.utc).isoformat()
receipts=[]; global_budget=Decimal('0.005'); incoming_cap=50; stop=False; used=Decimal('0'); nreq=0
safe_headers=['X-RateLimit-Cost-USD','X-RateLimit-Remaining-USD','X-RateLimit-Reset']
def save_json(path,obj):
    data=(json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode(); assert KEY.encode() not in data; path.write_bytes(data); return digest(data)
def request(path,p,kind,w=None,page=None):
    global stop,used,nreq
    if stop: return None
    if nreq>=80 or used>=global_budget: stop=True; print('BUDGET_OR_REQUEST_LIMIT',flush=True);return None
    time.sleep(1.1); nreq+=1; start=now(); url=BASE+path+'?'+urllib.parse.urlencode({**p,'api_key':KEY}); safe=BASE+path+'?'+urllib.parse.urlencode(p)
    rec={'tipo':kind,'w':w,'pagina':page,'consulta':p,'peticion_sha256':digest(safe.encode()),'inicio_utc':start}
    try:
        with opener.open(urllib.request.Request(url,headers={'Accept':'application/json','User-Agent':'PartyRole research reproducibility'}),timeout=25) as rsp:
            raw=rsp.read(); status=rsp.status; headers={k:rsp.headers.get(k) for k in safe_headers if rsp.headers.get(k) is not None}
    except urllib.error.HTTPError as exc:
        status=exc.code; rec.update({'http':status,'fin_utc':now(),'estado':'HTTP_ERROR_NO_RETRY'}); receipts.append(rec); checkpoint(); print(w,kind,'HTTP',status,flush=True)
        if status in (401,403,429) or kind=='cuota': stop=True
        return None
    except Exception as exc:
        rec.update({'http':None,'fin_utc':now(),'estado':type(exc).__name__+'_NO_RETRY'});receipts.append(rec);checkpoint();stop=True;print(w,kind,'NETWORK_ERROR',type(exc).__name__,flush=True);return None
    rec.update(headers);rec.update({'http':status,'fin_utc':now(),'bytes_original':len(raw),'sha256_original':digest(raw)})
    # Never store the rate-limit raw response (it contains the credential).
    try: obj=json.loads(raw)
    except (ValueError,UnicodeError): rec['estado']='INVALID_JSON';receipts.append(rec);checkpoint();stop=True;return None
    try:
        remaining=Decimal(headers.get('X-RateLimit-Remaining-USD','-1')); cost=Decimal(headers.get('X-RateLimit-Cost-USD','0'));used+=cost
    except Exception: remaining=Decimal('-1')
    if kind=='cuota':
        q=obj.get('rate_limit',{}); allowed={k:q.get(k) for k in ['daily_budget_usd','daily_remaining_usd','resets_at','resets_in_seconds','endpoint_costs_usd']}
        try: available=Decimal(str(allowed['daily_remaining_usd']))
        except Exception: available=Decimal('-1')
        rec['estado']='CUOTA_VERIFICADA' if available>global_budget else 'CUOTA_INSUFICIENTE';rec['sha256_custodia']=save_json(ROOT/'capacidad.json',allowed);receipts.append(rec);checkpoint()
        print('QUOTA',rec['estado'],flush=True)
        if available<=global_budget: stop=True
        return obj if not stop else None
    if remaining<Decimal('0.01') or used>=global_budget: stop=True
    if kind=='saliente':
        fields={k:obj.get(k) for k in ['id','doi','title','publication_year','referenced_works']}
        refs=fields['referenced_works']; exact=(fields['id']=='https://openalex.org/'+w and isinstance(refs,list) and len(set(refs))==len(refs) and all(isinstance(x,str) and x.startswith('https://openalex.org/W') for x in refs)); rec['estado']='LISTA' if exact else 'RESERVA_IDENTIDAD_O_LISTA';rec['observadas']=len(refs) if isinstance(refs,list) else None; rec['archivo']=f'{w}-saliente.json'; rec['sha256_custodia']=save_json(ROOT/rec['archivo'],fields)
    else:
        meta=obj.get('meta',{}); results=obj.get('results'); valid=isinstance(results,list) and all(isinstance(x,dict) and isinstance(x.get('id'),str) and x['id'].startswith('https://openalex.org/W') for x in results)
        fields={'meta':{k:meta.get(k) for k in ['count','next_cursor','per_page','cost_usd']},'results':[ {k:x.get(k) for k in ['id','doi','publication_year']} for x in results] if valid else None}
        rec.update({'estado':'PAGINA' if valid else 'RESERVA_PAGINA','observadas':len(results) if valid else None,'total_declarado':meta.get('count'),'cursor_siguiente':meta.get('next_cursor'),'archivo':f'{w}-entrante-{page}.json'});rec['sha256_custodia']=save_json(ROOT/rec['archivo'],fields)
    receipts.append(rec);checkpoint(); print(w,kind,page,rec['estado'],rec.get('observadas'),flush=True);return obj

def checkpoint():
    data=''.join(json.dumps(r,ensure_ascii=False,sort_keys=True)+'\n' for r in receipts).encode();assert KEY.encode() not in data;(ROOT/'recibos.jsonl').write_bytes(data)

if request('/rate-limit',{},'cuota') is not None:
    for w in W:
        if stop: break
        request('/works/'+w,{'select':'id,doi,title,publication_year,referenced_works'},'saliente',w,1)
        if stop: break
        cursor='*'; seen=set(); count=None; pages=0
        while pages<incoming_cap:
            if stop:break
            pages+=1
            o=request('/works',{'filter':f'cites:{w},to_publication_date:2026-12-12','select':'id,doi,publication_year','per_page':100,'cursor':cursor},'entrante',w,pages)
            if o is None:break
            m=o.get('meta',{}); rows=o.get('results',[]); total=m.get('count'); nxt=m.get('next_cursor'); ids=[x.get('id') for x in rows if isinstance(x,dict)]
            if (not isinstance(total,int) or (count is not None and total!=count) or len(ids)!=len(rows) or len(ids)!=len(set(ids)) or seen.intersection(ids) or not all(isinstance(x,str) and x.startswith('https://openalex.org/W') for x in ids)):
                receipts[-1]['estado']='RESERVA_PAGINACION';checkpoint();break
            count=total;seen.update(ids)
            if len(seen)==count:
                receipts[-1]['estado']='TERMINAL_TOTAL_COTEJADO';receipts[-1]['total_unicos']=len(seen);checkpoint();break
            if len(seen)>count or not nxt or nxt==cursor or not rows:
                receipts[-1]['estado']='RESERVA_PAGINACION';checkpoint();break
            cursor=nxt
print('FIN',nreq,'coste',str(used),'detenido_control',stop,flush=True)
