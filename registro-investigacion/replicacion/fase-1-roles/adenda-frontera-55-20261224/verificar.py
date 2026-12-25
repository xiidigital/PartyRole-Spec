#!/usr/bin/env python3
import argparse,copy,csv,hashlib,io,json,re,unicodedata
from collections import Counter
from pathlib import Path
P=Path('registro-investigacion/replicacion/fase-1-roles');D=P/'adenda-frontera-55-20261224';PP=Path('registro-investigacion/piloto.csv');SP=Path('02-bibliografia/fuentes.csv');IP=P/'campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv';CR=P/'citas-propias-4i-20261224/cruce-55.csv'
ANCHORS={PP:'1cd2edb3651b25716472a8c68aed89e97d9da156',SP:'e4db8b86d41960ee8110134b3fd77bdd4e07a79e',IP:'f281d75879a8c94e7334468c3f952f7e4f6a0953',CR:'28c693cd4f1bf6a73602de6075361498549e0ff6',P/'adenda-recibos-r7-completa-20261224/cruce-candidatos-R7.json':'4707c32197148985a9252ef395f3ecd983a84eb9',P/'adenda-recibos-r8-dos-I-20261224/aristas-nuevas.json':'9df722581ddfa491a0139f42cb01dd8bebb0c1ba',P/'consolidado-907-propuestas-20261222/adjudicacion-final.csv':'e54e00f09ac2c5799a1ecf5f551a9ea28881f6c0',P/'rescate-r2-105-374-20261224/manifiesto.json':'4c307dda71c3f962cb4d6f2bca13256d9f7a1b06'}
E=set('W7166813572 W7148414631 W4380032412 W4210337524 W4306928718 W4391700469 W4318498992 W3182876323 W7196933365 W3132084880 W4408079106 W7163045176 W7166558478 W4411047825 W7171352511'.split());I='W3024064975'
def req(b,s):
 if not b:raise AssertionError(s)
def blob(b):return hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
def csv_data(b):return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig'),newline='')))
def norm(t):return ''.join(c for c in unicodedata.normalize('NFKD',t or '').casefold() if c.isalnum())
def w(x):return (x or '').strip().rstrip('/').rsplit('/',1)[-1]
def doi(x):return (x or '').strip().casefold().removeprefix('https://doi.org/').removeprefix('http://doi.org/')
def verify_matrix(m,cr,base):
 rows=m['filas'];req(len(rows)==len({x['w'] for x in rows})==55,'55 W exactas');req({x['w']:doi(x['doi']) for x in rows}=={x['citing_w']:doi(x['doi']) for x in cr},'propios de recibos55')
 req(Counter(x['estado'] for x in rows)=={'E1':15,'I':1,'P':39},'15/1/39');req({x['w'] for x in rows if x['estado']=='E1'}==E and {x['w'] for x in rows if x['estado']=='I'}=={I},'decisiones ratificadas')
 groups=m['lotes'];req([x['resultados'] for x in groups]==[11,15,15,14] and all(x['http']==200 for x in groups),'cuatro lotes exactos')
 req(len({w for g in groups for w in g['W']})==55,'lotes disjuntos')
 for x in rows:
  g=groups[x['lote']-1];req(g['W'][x['ordinal0']]==x['w'],'ordinal exacto')
  if x['estado']=='E1':req(x['resumen_en_indice'] and x['etapa1']=='E1' and not x['etapa2'] and not x['src'] and 'independiente' in x['segunda_lectura'],'E1 por resumen')
  if x['estado']=='I':req(x['etapa1']=='P' and x['etapa2']=='I' and x['src']=='SRC-0235','I parcial')
  if x['estado']=='P':req(x['etapa1']=='P' and not x['etapa2'] and not x['src'],'P conservada')
 inv=csv_data((base/IP).read_bytes());pil=csv_data((base/PP).read_bytes());src=csv_data((base/SP).read_bytes());other='\n'.join((base/k).read_text() for k in list(ANCHORS)[4:]).casefold()
 for x in rows:
  if x['estado']=='P':continue
  ww=x['w'];dd=doi(x['doi']);tt=norm(x['titulo']);req(bool(dd),'DOI exacto decisión')
  req(not any(w(y.get('id_openalex'))==ww or doi(y.get('doi'))==dd or norm(y.get('titulo'))==tt for y in inv),'no colisión inventario')
  req(not any(y['id']==ww for y in pil) and not any(doi(y['doi'])==dd or norm(y['title'])==tt for y in src),'no colisión piloto/fuentes')
  req(not re.search(r'(?<![A-Za-z0-9])'+re.escape(ww.casefold())+r'(?![A-Za-z0-9])',other) and dd not in other,'no colisión otras anclas')
 req(m['balance']['historicas_definitivas']==564 and m['balance']['historicas_pendientes']==1782 and m['universo_historico']==2346 and m['balance']['externas_definitivas_acumuladas']==20,'histórico intacto')
 return rows

def verify_custody(c,m,manifest,raw_dir=None):
    files=manifest["respuestas"]; rows=manifest["localizadores"]; z=manifest["custodia"]
    req(len(files)==4 and len(rows)==55 and len({x["w"] for x in rows})==55,"manifiesto 4/55")
    req(re.fullmatch(r"[0-9a-f]{64}",z["sha256"]) and z["archivo"].endswith(".zip"),"huella archivo privado")
    mm={x["w"]:x for x in m["filas"]}
    req(set(mm)=={x["w"] for x in rows},"custodia W exactas")
    for x in rows:
        a=mm[x["w"]]
        req(x["lote"]==a["lote"] and x["ordinal0"]==a["ordinal0"] and doi(x["doi"])==doi(a["doi"]),"localizador manifiesto")
        req(x["abstract_index_presente"]==(x["abstract_index_sha256_canonico"] is not None),"presencia/huella abstract")
        if x["abstract_index_presente"]:req(re.fullmatch(r"[0-9a-f]{64}",x["abstract_index_sha256_canonico"]),"huella abstract")
    pub=manifest["copia_publica"];pdf=(c/pub["archivo"]).read_bytes()
    req(pub["src"]=="SRC-0235" and doi(pub["doi"])=="10.3389/fbloc.2020.00019" and pub["licencia"]=="CC BY explícita en PDF p.8","atribución/licencia")
    req(pdf.startswith(b"%PDF-") and len(pdf)==pub["bytes"] and hashlib.sha256(pdf).hexdigest()==pub["sha256"],"copia editorial pública exacta")
    verified=0
    for x in files:
        req(x["resultados"]==len(m["lotes"][x["lote"]-1]["W"]) and x["url_exacta_sin_credenciales"]==m["lotes"][x["lote"]-1]["url_exacta_sin_credenciales"] and re.fullmatch(r"[0-9a-f]{64}",x["sha256"]),"lote manifiesto")
        if raw_dir is None:continue
        raw=(raw_dir/x["archivo"]).read_bytes();req(len(raw)==x["bytes"] and hashlib.sha256(raw).hexdigest()==x["sha256"],"raw exacto")
        arr=json.loads(raw)["results"];req(len(arr)==x["resultados"],"total raw")
        for q in (q for q in rows if q["lote"]==x["lote"]):
            z=arr[q["ordinal0"]];ai=z.get("abstract_inverted_index");h=hashlib.sha256(json.dumps(ai,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()).hexdigest() if ai is not None else None
            req(z["id"].rsplit("/",1)[-1]==q["w"],"W raw")
            req(doi(z.get("doi"))==doi(q["doi"]) and h==q["abstract_index_sha256_canonico"],"DOI y huella del resumen raw")
            verified+=1
    if raw_dir is not None:req(verified==55,"55 raw cotejados")
    return verified

def main(base,c,raw_dir=None):
 for a,h in ANCHORS.items():req(blob((base/a).read_bytes())==h,f'ancla {a}')
 p0=(base/PP).read_bytes();p1=(c/PP).read_bytes();s0=(base/SP).read_bytes();s1=(c/SP).read_bytes();req(p1.startswith(p0) and s1.startswith(s0),'prefijos')
 pp=csv_data(p1); ss=csv_data(s1);req(len(pp)>=597 and len(ss)==222 and len({x['id'] for x in pp})==len(pp) and len({x['id'] for x in ss})==222,'filas y unicidad')
 req(Counter(x['etapa2'] or x['etapa1'] for x in pp[:597])=={'I':127,'E1':441,'E2':13,'D':3,'A':13},'totales globales')
 m=json.loads((c/D/'matriz-frontera55.json').read_text());cr=csv_data((base/CR).read_bytes());v=verify_matrix(m,cr,base)
 manifest=json.loads((c/D/"manifiesto-custodia.json").read_text());vraw=verify_custody(c,m,manifest,raw_dir)
 tests_c=[]
 bad=copy.deepcopy(manifest);bad["localizadores"][0]["ordinal0"]+=1;tests_c.append(bad)
 bad=copy.deepcopy(manifest);bad["copia_publica"]["sha256"]="0"*64;tests_c.append(bad)
 if raw_dir is not None:
  bad=copy.deepcopy(manifest);bad["respuestas"][0]["sha256"]="0"*64;tests_c.append(bad)
  bad=copy.deepcopy(manifest);next(x for x in bad["localizadores"] if x["abstract_index_presente"])["abstract_index_sha256_canonico"]="0"*64;tests_c.append(bad)
 for bad in tests_c:
  try:verify_custody(c,m,bad,raw_dir)
  except AssertionError:continue
  raise AssertionError("negativo de custodia aceptado")
 news=pp[581:597];req({x['id'] for x in news}==E|{I},'apéndice exacto');req({x['id'] for x in news if x['etapa1']=='E1' and not x['etapa2']}==E and any(x['id']==I and x['etapa1']=='P' and x['etapa2']=='I' for x in news),'etapas piloto')
 req(ss[-1]['id']=='SRC-0235' and doi(ss[-1]['doi'])=='10.3389/fbloc.2020.00019' and (c/'02-bibliografia/SRC-0235.md').is_file(),'fuente incluida')
 tests=[]
 for key,val in [('universo_historico',2401)]:
  n=copy.deepcopy(m);n[key]=val;tests.append(n)
 for key,val in [('ordinal0',99),('estado','P'),('doi','10.0/cambio'),('w','W1')]:
  n=copy.deepcopy(m);n['filas'][0][key]=val;tests.append(n)
 n=copy.deepcopy(m);n['filas'].append(copy.deepcopy(n['filas'][0]));tests.append(n)
 n=copy.deepcopy(m);next(x for x in n['filas'] if x['w']==I)['src']='SRC-0236';tests.append(n)
 for n in tests:
  try:verify_matrix(n,cr,base)
  except (AssertionError,IndexError):continue
  raise AssertionError('negativa aceptada')
 print(f'OK: 55 frontera exactas, 15 E1/1 I/39 P; prefijo del subbloque 597/222, 584 globales, 127 I; efecto histórico nulo; copia CC BY y manifiesto exactos; raws cotejados {vraw} (55 con custodia autorizada); {7+len(tests_c)} negativos rechazados.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--base',type=Path,required=True);p.add_argument('--candidato',type=Path,required=True);p.add_argument('--raw-dir',type=Path);a=p.parse_args();main(a.base,a.candidato,a.raw_dir)
