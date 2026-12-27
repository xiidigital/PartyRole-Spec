"""Reproducción de la proyección y el cotejo documental sin consultas."""
from alcance import *
import collections
from captura import canon,validar,lotes,campos,solicitud
from datetime import date,datetime
import calendar,unicodedata
from decimal import Decimal
def wid(u):
 assert re.fullmatch(r'https://openalex\.org/W[0-9]+',u)
 return u.split('/')[-1]
def doi(s):
 return re.sub(r'^https?://(?:dx\.)?doi\.org/', '', (s or '').strip().casefold())
def normal(t):
 return ' '.join(re.findall(r'\w+',unicodedata.normalize('NFKC',t or '').casefold()))
def lista(it):return '|'.join(sorted(set(it)-{''}))
def tabla(path):return list(csv.DictReader(io.StringIO(git('show',B+':'+path).decode('utf-8-sig'))))
def indices():
 fase='registro-investigacion/replicacion/fase-1-roles/'
 inv=tabla(fase+'campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv')
 fr=tabla(fase+'e05-salientes-indexadas-198-20261226/piloto-congelado-572.csv')
 posteriores={'W3154360074','W4415532933','W7152552949','W7225742120'}
 fijos=({r['id'] for r in fr}-posteriores)|{r['identidad'] for r in inv}
 piloto={r['id']:r['etapa2'] or r['etapa1'] for r in tabla('registro-investigacion/piloto.csv')}
 saldo={r['identidad'] for r in tabla(fase+'conciliacion-saldo1653-20261226/saldo-1653.csv')}
 pendientes=saldo-{w for w,v in piloto.items() if v in ('I','D','E1','E2')}
 assert len(piloto)==862 and len(fijos)==2346 and len(pendientes)==1552 and pendientes<=fijos
 por_doi=collections.defaultdict(set);tit=collections.defaultdict(set)
 for r in inv+tabla('02-bibliografia/fuentes.csv'):
  k=r.get('identidad') or r['id']
  if r['doi']:por_doi[doi(r['doi'])].add(k)
  t=normal(r.get('titulo') or r.get('title'))
  if t:tit[t].add(k)
 def enlace(d,t):
  claves={d}|por_doi[d] if d else set()
  return [lista(por_doi[d]),lista(claves&fijos),lista(claves&pendientes),lista(k+'='+piloto[k] for k in claves&piloto.keys()),lista(tit[normal(t)])]
 return enlace
def corte(r):
 p=r['publication_date_precision'];s=r['publication_date']
 if not s or p not in ('day','month','year'):return 'SIN_PRECISION'
 x=date.fromisoformat(s);lo=hi=x
 if p=='year':lo=x.replace(month=1,day=1);hi=x.replace(month=12,day=31)
 if p=='month':lo=x.replace(day=1);hi=x.replace(day=calendar.monthrange(x.year,x.month)[1])
 c=date(2026,12,12)
 return 'POSTCORTE' if lo>c else 'CRUZA_CORTE' if hi>c else 'HASTA_CORTE'
def senales(t):
 t=normal(t)
 def hit(p):return bool(re.search(r'\b(?:'+p+r')\b',t))
 roles=hit('roles?|rôles?|rollen?|papel|papéis|ruol[oi]|r[oó]is')
 rel=hit('agents?|multiagent|actors?|actores|parties|party|participants?|participation|relationships?|relations?|organisations?|organizations?|organizational|organisational|institutions?|institutional|social|responsibilit(?:y|ies)|delegation|actors?|stakeholders?|commitments?|agentes?|organizaciones?|responsabilidad|relaciones|relationships')
 mod=hit(r'ontolog\w*|metamodel\w*|model\w*|conceptual|identity|identidad|schema|semantics?|frameworks?|patterns?|formal\w*|uml|specification|representation|taxonomy|representaci[oó]n|classifica\w*')
 return lista(['ROL' if roles else '', 'PARTICIPACION' if rel else '', 'MODELADO' if mod else ''])
def antes(t,i,ids,ruta):
 assert t['lote']==i and t['ids']==ids and t['sha256_peticion']==solicitud(ruta)
 assert t['terminal'] is True and t['http']==200 and t['siguiente'] is None and t['campo_cursor'] is False
 assert t['coste']==.0001 and t['X-RateLimit-Cost-USD']=='0.0001'
 assert re.fullmatch('[0-9a-f]{64}',t['sha256_original']) and t['bytes_original']>0
def lotedata(t,data):
 validar(data)
 assert t['alias']==data['meta'].get('merged_ids',[]) and t['n']==len(data['results'])
 assert all(set(r)==set(campos.split(',')) for r in data['results'])
 assert data['meta']['cost_usd']==t['coste'] and ('next_cursor' in data['meta'])==t['campo_cursor']
 alias={wid(z['id']):wid(z['merge_into_id']) for z in t['alias']}
 assert len(alias)==len(t['alias']) and set(alias)<=set(t['ids'])
 idx={wid(x['id']):x for x in data['results']}
 assert not set(alias)&idx.keys()
 return alias,idx
def leer(privado=None):
 ts=list(map(json.loads,(D/'recibos.jsonl').read_text().splitlines()))
 assert len(ts)==25
 c=json.loads((D/'capacidad.json').read_bytes())
 assert c['autenticada'] and c['daily_budget_usd']==1 and c['lista_usd']==.0001 and c['daily_remaining_usd']>=.0025
 fin=datetime.fromisoformat(c['fin_utc'])
 proy=[];resultados={};extras=[];res=[]
 for i,ids,ruta in lotes():
  t=ts[i-71]
  assert t['fase']=='TERMINAL'
  antes(t,i,ids,ruta)
  inicio=datetime.fromisoformat(t['inicio_utc'])
  assert (inicio-fin).total_seconds()>=.5
  fin=datetime.fromisoformat(t['fin_utc']);assert fin>=inicio
  if privado:
   assert sha((privado/('%03d.request'%i)).read_bytes())==t['sha256_peticion']
   raw=(privado/('%03d.json'%i)).read_bytes()
   assert sha(raw)==t['sha256_original'] and len(raw)==t['bytes_original']
   data=json.loads(raw)
   proy.append(canon(dict(lote=i,results=data['results'])))
  else:
   if i==71:fuente=(D/'proyeccion.jsonl').read_bytes().splitlines()
   assert len(fuente)==25
   z=json.loads(fuente[i-71]);assert z['lote']==i
   data=dict(results=z['results'],meta=dict(count=t['n'],page=1,per_page=100,cost_usd=t['coste'],merged_ids=t['alias']))
  alias,idx=lotedata(t,data)
  for k in ids:
   assert k not in resultados
   resultados[k]=(i,alias.get(k,''),idx.get(k))
  for k in sorted(idx.keys()-set(ids)):extras.append([i,k,lista(a for a,v in alias.items() if v==k)])
  res.append([i,len(ids),len(idx),len(set(ids)&idx.keys()),len(alias),len(set(ids)-idx.keys()-alias.keys()),len(idx.keys()-set(ids)),'TERMINAL',len(ids)])
 assert len(resultados)==2476
 return resultados,extras,res,b''.join(proy)
def csvbytes(cabecera,filas):
 out=io.StringIO();w=csv.writer(out,lineterminator='\n')
 w.writerow(cabecera.split());w.writerows(filas)
 return out.getvalue().encode()
def generar(privado=None):
 assert control()==(D/'alcance.json').read_bytes()
 rows={r['destino']:r for r in tabla('registro-investigacion/replicacion/fase-1-roles/e05-salientes-231w-20261227/destinos.csv')}
 enlace=indices()
 rs,extras,res,proy=leer(privado)
 assert list(rs)==(D/'no-ejecutadas-71-95.txt').read_text().splitlines()
 por_doi=collections.defaultdict(set)
 for k,(_,_,r) in rs.items():
  if r and r['doi']:por_doi[doi(r['doi'])].add(k)
 por_titulo=collections.defaultdict(set)
 for z in map(json.loads,previo('proyeccion.jsonl').splitlines()):
  for r in z['results']:
   if r['doi']:por_doi[doi(r['doi'])].add(wid(r['id']))
   if r['title']:por_titulo[normal(r['title'])].add(wid(r['id']))
 salida=[];orden=[];cont=collections.defaultdict(collections.Counter)
 for k,(i,a,r) in rs.items():
  n=len(set(rows[k]['origenes'].split('|')))
  estado='ALIAS' if a else 'EXACTA' if r else 'NO_DEVUELTA_CORE'
  cont['estado'][estado]+=1
  cont['origenes']['multiple' if n>1 else 'unico']+=1
  vals=[k,i,n,estado,a]
  if not r:
   salida.append(vals+['']*16)
   continue
  d=doi(r['doi']);tit=r['title'] or '';fecha=corte(r);p=r['publication_date_precision']
  cruces=enlace(d,tit);cruces[-1]=lista([cruces[-1],lista(por_titulo[normal(tit)])]);grupo=lista(por_doi[d]-{k})
  nivel='DOI_LOCAL' if any(cruces[:4]) else 'TITULO_LOCAL' if cruces[-1] else 'DOI_COMPARTIDO_SERIE' if grupo else 'SIN_CRUCE_LOCAL'
  s=senales(tit)
  motivo='REVISAR_FLAG' if r['is_retracted'] or r['is_pulled'] or r['is_xpac'] else 'REVISAR_FECHA' if fecha!='HASTA_CORTE' else 'REVISAR_TITULO' if not tit.strip() else 'REVISAR_IDENTIDAD' if nivel!='SIN_CRUCE_LOCAL' else 'R1' if 'ROL' in s and '|' in s else 'R2' if 'ROL' in s or '|' in s else 'R3' if n>1 else 'R4'
  for tipo,v in [('corte',fecha),('precision',p or 'sin_precision'),('cruce',nivel),('cola',motivo),('DOI','presente' if d else 'ausente'),('tipo',r['type'] or 'sin_tipo')]:
   cont[tipo][v]+=1
  if cruces[1]:cont['con_enlace']['cohorte']+=1
  if cruces[2]:cont['con_enlace']['saldo']+=1
  if cruces[3]:cont['con_enlace']['piloto']+=1
  if motivo in ('R1','R2','R3','R4'):
   orden.append([motivo,-n,k,i,s,fecha,d])
  salida.append(vals+[d,r['publication_date'],p,fecha,r['type'],r['language'],grupo,*cruces,nivel,s,motivo,lista(k for k in ('is_pulled','is_retracted','is_xpac') if r[k])])
 assert all(len(r)==21 for r in salida)
 info=dict(base=B,expediente_previo=C,lotes_previstos=len(res),lotes_ejecutados=25,lotes_terminales=25,consultadas=sum(x[1] for x in res),plan_depurado=len(rs),previos_adicionales=0,otros_devueltos=len(extras),coste_cuota_usd=str(Decimal('0.0001')*25),recuentos=cont)
 return { 'no-devueltas-core.txt':''.join(k+'\n' for k,(i,a,r) in rs.items() if not a and not r).encode(),
 'cotejo.csv':csvbytes('W lote origenes estado alias doi fecha precision corte tipo idioma otras_W_mismo_DOI claves_DOI cohorte pendientes piloto claves_titulo cruce senal prioridad alertas',salida),
 'otros.csv':csvbytes('lote W alias_de',extras),
 'lotes.csv':csvbytes('lote pedidos devueltos exactos alias faltantes otros estado previstos',res),
 'priorizacion.csv':csvbytes('prioridad origenes W lote senal corte doi',[[m,-n,*v] for m,n,*v in sorted(orden)]),
 'resumen.json':(json.dumps(info,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode(),**({'proyeccion.jsonl':proy} if privado else {})}
if __name__=='__main__':
 for f,b in generar(Path(sys.argv[2])).items():(D/f).write_bytes(b)
