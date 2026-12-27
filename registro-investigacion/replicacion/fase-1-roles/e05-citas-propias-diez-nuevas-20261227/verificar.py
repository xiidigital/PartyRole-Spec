#!/usr/bin/env python3
"""Verificación offline del cotejo de diez I; no usa red ni credenciales."""
import argparse,csv,hashlib,io,json,pathlib,re,subprocess,collections
P=pathlib.Path(__file__).resolve().parent
BASE='826783a76a406978c77278b7c9c72c1c0920b987'
MAP={'W2268617385':'W2268617385','W1997077913':'SRC-007','W3138187926':'W3138187926','W2912402120':'W2912402120','W2793890341':'W2793890341','W2572491855':'W2572491855','W2048180810':'W2048180810','W2696953578':'W2696953578','W2303689427':'W2303689427','W4213418540':'SRC-S-1071'}
EXPECTED={'W2268617385':(8,2),'W1997077913':(42,40),'W3138187926':(38,10),'W2912402120':(43,17),'W2793890341':(42,47),'W2572491855':(30,16),'W2048180810':(85,25),'W2696953578':(209,1),'W2303689427':(57,1),'W4213418540':(0,704)}
sha=lambda data:hashlib.sha256(data).hexdigest()
blob=lambda b:hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
canonical=lambda x:(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode()
def wid(url):
 assert isinstance(url,str) and re.fullmatch(r'https://openalex.org/W[0-9]+',url), url
 return url.rsplit('/',1)[1]
def readl(path):return [json.loads(s) for s in path.read_text().splitlines() if s]
def history(insumos,readblob):
 hs=collections.defaultdict(list)
 expected_cols={0:('citante','citado'),1:('citing_openalex_id','seed_id'),3:('citante','semilla'),4:('citante','semilla'),5:('origen','destino'),6:('origen','destino'),7:('origen','destino'),10:('origen','destino'),11:('W_origen','W_destino'),12:('origen_W','destino_W'),13:('citante','semilla')}
 for item in insumos:
  i=item['i']; raw=readblob(item); assert blob(raw)==item['sha'],item['path']; txt=raw.decode('utf8'); n=0
  def add(a,b,loc):
   nonlocal n
   assert re.fullmatch(r'W\d+',a) and re.fullmatch(r'W\d+',b),(i,a,b)
   hs[(a,b)].append((i,loc)); n+=1
  if i==2:
   for j,o in enumerate(json.loads(txt),1):add(o['w'],o['seed'],f"fila JSON {j}; {o['raw']}#{o['ordinal']}")
  elif i in (8,9):
   for k,vs in json.loads(txt).items():
    m=re.fullmatch(r'(W\d+)-(\d+)\.json',k); assert m
    for j,w in enumerate(vs,1):
     a,b=(m[1],w) if m[2]=='0' else (w,m[1]);add(a,b,f'{k}#{j}')
  else:
   c=csv.DictReader(io.StringIO(txt,newline='')); next_line=2
   for o in c:
    x,y=expected_cols[i];add(o[x],o[y],f'L{next_line}');next_line=c.line_num+1
  assert n==item['rows'],(i,n,item['rows'])
 assert len(hs)==22365,len(hs)
 return hs

def derive(captures,receipts,hs):
 cc={o['archivo']:o['contenido'] for o in captures};assert len(cc)==len(captures)==27
 assert len(receipts)==27 and {r['archivo'] for r in receipts}==set(cc)
 seen=set(); out_rows=[]; cover=[]; overlaps=[]
 for r in receipts:
  assert r['http']==200 and r['w'] in MAP and sha(canonical(cc[r['archivo']]))==r['sha256_custodia']
  assert re.fullmatch(r'[0-9a-f]{64}',r['sha256_original']) and re.fullmatch(r'[0-9a-f]{64}',r['peticion_sha256'])
 for w,key in MAP.items():
  sal=[r for r in receipts if r['w']==w and r['tipo']=='saliente']; ent=sorted([r for r in receipts if r['w']==w and r['tipo']=='entrante'],key=lambda x:x['pagina']); assert len(sal)==1 and ent
  s=sal[0]; o=cc[s['archivo']]; assert s['estado']=='LISTA' and s['consulta']['select']=='id,doi,title,publication_year,referenced_works' and wid(o['id'])==w and isinstance(o['referenced_works'],list)
  rr=list(map(wid,o['referenced_works']));assert len(rr)==len(set(rr))==s['observadas']==EXPECTED[w][0]
  er=[]; cursor='*'; count=None
  for j,r in enumerate(ent,1):
   assert r['pagina']==j and r['consulta']=={'filter':f'cites:{w},to_publication_date:2026-12-12','select':'id,doi,publication_year','per_page':100,'cursor':cursor}
   x=cc[r['archivo']]; m=x['meta']; rs=x['results']; ids=[wid(z['id']) for z in rs];assert r['observadas']==len(ids) and m['count']==r['total_declarado'] and m['next_cursor']==r['cursor_siguiente']
   if count is None:count=m['count']
   assert count==m['count'] and len(set(ids))==len(ids) and not set(er).intersection(ids)
   er.extend(ids);cursor=m['next_cursor']
   if j<len(ent):assert cursor and r['estado']=='PAGINA'
   else:assert cursor is None and r['estado']=='TERMINAL_TOTAL_COTEJADO' and r['total_unicos']==len(er)==count==EXPECTED[w][1]
   for ordinal,a in enumerate(ids,1):out_rows.append([a,w,w,'entrante',j,ordinal,int((a,w) in hs)])
  for ordinal,b in enumerate(rr,1):out_rows.append([w,b,w,'saliente',1,ordinal,int((w,b) in hs)])
  cover.append([key,w,len(rr),len(er),len(ent),'LISTA_VACIA' if not rr else 'LISTA_NO_VACIA','TERMINAL'])
 for a,b,w,t,p,j,h in out_rows:
  assert (a,b) not in seen;seen.add((a,b))
  for i,loc in hs.get((a,b),[]):overlaps.append([a,b,t,i,loc])
 assert len(seen)==1417 and sum(r[6] for r in out_rows)==13
 assert sum(r[2] for r in cover)==554 and sum(r[3] for r in cover)==863 and sum(r[4] for r in cover)==17
 assert sum(r[6] for r in out_rows if r[3]=='saliente')==9 and sum(r[6] for r in out_rows if r[3]=='entrante')==4
 return sorted(out_rows),cover,sorted(overlaps)
HEADERS=[('pares.csv',['origen','destino','semilla_W','sentido','pagina','ordinal','par_previo_en_14_insumos']),('cobertura.csv',['clave_cohorte','W_indice','referencias_indexadas','citantes_unicos','paginas_entrantes','lista_saliente','recibo_entrante']),('coincidencias-previas.csv',['origen','destino','sentido','insumo','localizador'])]
def tab(path,head,rows,generate):
 b=io.StringIO(newline=''); cw=csv.writer(b,lineterminator='\n');cw.writerow(head);cw.writerows(rows); wanted=b.getvalue().encode()
 if generate:path.write_bytes(wanted)
 else:assert path.read_bytes()==wanted,path.name

def main():
 a=argparse.ArgumentParser();g=a.add_mutually_exclusive_group(required=True);g.add_argument('--repo',type=pathlib.Path);g.add_argument('--historicos',type=pathlib.Path);a.add_argument('--generar',action='store_true');a.add_argument('--pruebas',action='store_true');args=a.parse_args()
 ins=json.loads((P/'insumos-historicos.json').read_text()); assert len(ins)==14 and {o['i'] for o in ins}==set(range(14))
 def rb(x):
  if args.historicos:return (args.historicos/f"{x['i']}.blob").read_bytes()
  return subprocess.check_output(['git','-C',str(args.repo),'show',BASE+':'+x['path']])
 hs=history(ins,rb); caps=readl(P/'capturas.jsonl'); rec=readl(P/'recibos.jsonl'); res=derive(caps,rec,hs)
 for h,rows in zip(HEADERS,res):tab(P/h[0],h[1],rows,args.generar)
 if args.pruebas:
  import copy
  cases=[]
  x=copy.deepcopy(rec);x.append(x[0]);cases.append((caps,x,'duplicado'))
  x=copy.deepcopy(rec);r=next(z for z in x if z['estado']=='TERMINAL_TOTAL_COTEJADO');r['cursor_siguiente']='cursor-simulado';cases.append((caps,x,'terminal-falsa'))
  x=copy.deepcopy(caps);x[0]['contenido']['meta']={'invalido':True};cases.append((x,rec,'cuerpo-alterado'))
  for cc,rr,name in cases:
   try:derive(cc,rr,hs)
   except AssertionError:print('negativo correcto:',name)
   else:raise AssertionError('no detectado: '+name)
 print('OK: 10 listas, 10 recibos terminales, 17 páginas entrantes, 554+863=1417 pares; 13 coincidencias en 14 insumos; 1404 no localizadas en ese conjunto, no novedad global.')
if __name__=='__main__':main()
