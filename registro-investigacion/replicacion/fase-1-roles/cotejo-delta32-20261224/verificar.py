#!/usr/bin/env python3
"""Verificación de cotejo histórico y alta R7 separada. Sólo lectura."""
import argparse,copy,csv,hashlib,io,json,pathlib,re,runpy
def req(ok,m):
    if not ok:raise ValueError(m)
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def sha(b):return hashlib.sha256(b).hexdigest()
def parse(b):return list(csv.DictReader(io.StringIO(b.decode(),newline='')))
def norm(d):return (d or '').strip().lower().removeprefix('https://doi.org/').removeprefix('http://doi.org/')
def append(b,row):
    s=io.StringIO(newline='');csv.writer(s,lineterminator='\r\n',quoting=csv.QUOTE_ALL).writerow(row)
    return b+s.getvalue().encode()
def verify(a,repo):
    exp=a.expediente;scope=runpy.run_path(str(exp/'verificar-cotejo.py'))
    d=json.loads((exp/'adenda-I.json').read_text());m=json.loads((exp/'matriz.json').read_text())
    root=scope['ROOT'];delta=json.loads((repo/root/'aristas-delta.json').read_text());cross=json.loads((repo/root/'cruce-candidatos-R7.json').read_text())
    read=lambda path:(repo/path).read_bytes()
    prior=scope['verify'](m,read,delta,cross)
    pb=(repo/'registro-investigacion/piloto.csv').read_bytes();fb=(repo/'02-bibliografia/fuentes.csv').read_bytes()
    bp=pb[:d['base_pilot_bytes']];bf=fb[:d['base_sources_bytes']]
    req(blob(bp)==d['base_pilot']=='0fda838ace9a4b303c3047d87e380a99fb1c89c7' and blob(bf)==d['base_sources']=='c6ee304a60e97d2ca829b0fd3cdb5785dfa07af2','prefijos originales')
    req(pb==append(bp,d['row']) and fb==append(bf,d['source_row']) and blob(pb)==d['candidate_pilot']=='7b7e3ed55b710e6d867c4de307883643cc4126f6' and blob(fb)==d['candidate_sources']=='a4ac5f8af310c637c016df15cb293fbc31255ae9','una extensión exacta')
    prev=parse(bp);sources=parse(bf);inv=parse((repo/'registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv').read_bytes())
    req(len(prev)==568 and len(sources)==213 and len(inv)==1969 and len({x['id'] for x in prev[:377]})==377,'universo histórico')
    req(d['w']=='W4415532933' and d['src']=='SRC-0227' and d['doi']=='10.1093/polsoc/puaf032' and d['row'][2:6:3]==[d['w'],'I'],'una I exacta')
    def exact_hit(x):return any(str(v).strip()==d['w'] or norm(str(v))==d['doi'] or str(v).strip().casefold()==str(d['source_row'][3]).casefold() for v in x.values())
    req(not any(exact_hit(x) for x in prev+sources+inv),'nueva alta R7, no coincidencia histórica por W/DOI/título')
    req(any(x['w']==d['w'] and x['estado_cientifico']=='P_NO_ADJUDICADO' for x in m['rows']),'P histórica preservada')
    pp=parse(pb);ff=parse(fb)
    req(len(pp)==569 and len(ff)==214 and len({x['id'] for x in pp})==569 and len({x['id'] for x in ff})==214,'una fila y ficha nuevas')
    definitivas=lambda rr:sum((x['etapa2'] or x['etapa1']) in {'I','E1','E2','D'} for x in rr)
    ins=lambda rr:sum(x['etapa2']=='I' for x in rr)
    req(definitivas(prev)==555 and definitivas(pp)==556 and ins(prev)==118 and ins(pp)==119 and d['historical_universe']==2346 and d['historical_pending']==1791,'saldo histórico separado')
    req(d['historical_decisions']==555 and d['historical_I']==118 and d['new_R7_I']==1 and d['total_decisions']==556 and d['total_I']==119,'denominadores declarados')
    e=d['extract'];b=(repo/e['path']).read_bytes()
    req(len(b)==e['bytes']==2289 and sha(b)==e['sha256']=='8f8ca11a71663bd2a97ae7659b12946797b47a59db53604ebd0d7fd9c40577ee','extracto exacto')
    req(e['original_html_sha256']=='b4a804de313a5ab1734dd4352b4399eaed0dd3bdb327da463b98c85c8e3f265f' and e['licence']=='CC BY 4.0' and e['sha256']!=e['original_html_sha256'],'transformación atribuida, no equivalencia')
    req(not re.search(rb'<script|mailto:|/work' + rb'space/|/' + rb'home/agent/|/' + rb'tmp/',b,re.I),'extracto sin envoltorio privado')
    req(d['source_row'][0]=='SRC-0227' and d['doi']==d['source_row'][5],'ficha única')
    return {'cotejo_historico':prior,'piloto_candidato':blob(pb),'fuentes_candidatas':blob(fb),'historico':{'universo':2346,'definitivas':555,'I':118,'pendientes':1791},'R7_nueva_I':1,'total_definitivas':556,'total_I':119,'extracto_sha256':sha(b)},m,read,delta,cross,scope
def main():
    p=argparse.ArgumentParser();p.add_argument('--repo',type=pathlib.Path,required=True);p.add_argument('--expediente',type=pathlib.Path,required=True);p.add_argument('--self-test',action='store_true');a=p.parse_args()
    out,m,read,d,c,scope=verify(a,a.repo)
    if a.self_test:out['negativos_cotejo']=scope['negatives'](m,read,d,c)
    print(json.dumps(out,ensure_ascii=False,sort_keys=True,indent=2))
if __name__=='__main__':main()
