#!/usr/bin/env python3
"""Verifica propuesta 225 offline. No escribe piloto, fuentes ni archivos privados."""
import argparse,csv,hashlib,io,json
from collections import Counter
from pathlib import Path
SM='7999906fc1e023f3b74896f4283880a66cc30673'
IV='f281d75879a8c94e7334468c3f952f7e4f6a0953'
SEG=["921429f781b87df576ba95e564fcbbb569db811cf0a98dc563a67be631589e75","d8fe7fa741a6c3b8aa254ca7f8ce18245242463254a731416fda1b570d16ed5c","da8b136bb8ca45cfb253fecc66864b0c19a9458b024a39fc71e00220e182b6c8","b09024df84c6db6d32eaaf9d6224c4f0fcf3fd62fdcfc9de68feebf411c74150"]
DATA='672c0bbcb4249622a99c145d6e7f1bb1f6cf6f9b8fe8c0f1f58aba45e279d64f'
PAS31='5eb9235583e60c77c174aa9476395dd1aed9b2f6fd9de299b925dee2cffd485f'
PAS='5c11b39cbd7966bc1ffb003f4592062e4497b29b0b49a67d9d2246db2032cd8d'
ADJ='e54e00f09ac2c5799a1ecf5f551a9ea28881f6c0'
I={'W1553227658','W2051409319','W4385783247','W4403793726'}
E={'SRC-S-0300'}
E225=E|{'SRC-S-0137'}
I194=I|{'SRC-003'}
def req(ok,msg):
    if not ok:raise ValueError(msg)
def sha(b):return hashlib.sha256(b).hexdigest()
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def parse(b):return list(csv.DictReader(io.StringIO(b.decode(),newline='')))
def totals(rows):return Counter(x['etapa2'] or x['etapa1'] for x in rows)
def norm(s):return s.lower().removeprefix('https://doi.org/')
def ledger(matrix,sem,inventory,raws):
    req(blob(sem)==SM and blob(inventory)==IV,'blobs de origen')
    req(len(matrix)==len({r['id'] for r in matrix})==164,'164 capturas únicas')
    req(Counter(r['g'] for r in matrix)=={'17':17,'34':34,'OA30':30,'13':13,'6':6,'3':3,'OA20':20,'IDonly14':14,'OA27':27},'cohortes')
    req(Counter(r['categoria'] for r in matrix)=={'ABSTRACT_NULL_DOI_EXACTO':128,'ID_ONLY_SIN_DOI_NI_RESUMEN':14,'LOCATION_ONLY_NO_EQUIVALENCIA':13,'R6_RESIDUAL_SIN_RESUMEN':6,'MISSING':3},'categorías')
    req(Counter(r['estado_propuesto'] for r in matrix)=={'I_PROPUESTA':4,'E2_PROPUESTA':1,'P_CONSERVADA':159},'estados')
    req({r['id'] for r in matrix if r['estado_propuesto']=='I_PROPUESTA'}==I and {r['id'] for r in matrix if r['estado_propuesto']=='E2_PROPUESTA'}==E,'cinco decisiones exactas')
    req(all(r['estado_previo']=='P' and r['motivo'] for r in matrix),'P histórica/motivos')
    req(sum(r['custodia']=='PDF_PRIVADO_VERIFICADO' for r in matrix)==6,'seis constancias privadas')
    repeats=Counter(r['w'] for r in matrix if r['w'])
    req({k:v for k,v in repeats.items() if v>1}=={'W4402610959':2},'único W compartido, capturas distintas')
    req({r['id'] for r in matrix if r['w']=='W4402610959'}=={'SRC-S-0012','SRC-S-0013'},'versiones no equivalentes')
    req(next(r['w'] for r in matrix if r['id']=='SRC-S-0300')=='W7165559074','E2 canónica')
    reader=csv.DictReader(io.StringIO(sem.decode(),newline='')); lookup={}
    for n,r in enumerate(reader,2):
        req(r['identidad'] not in lookup,'identidad histórica duplicada')
        lookup[r['identidad']]=(n,reader.line_num,r)
    inv={r['identidad']:(n,r) for n,r in enumerate(parse(inventory),2)}
    cache={}
    for x in matrix:
        key=x['id'];n,ir=inv[key]
        req(n==x['inventario_registro'] and ir['decision_actual']=='P' and norm(ir['doi'])==x['doi'],'inventario exacto')
        if x['categoria']=='R6_RESIDUAL_SIN_RESUMEN':
            req(key not in lookup and ir['categoria']=='CONSULTADO_SIN_RESUMEN','seis residuales fuera 1708')
            continue
        n,lin,r=lookup[key]
        req(n==x['reg'] and lin==x['fila_fisica'] and r['decision_semantica']=='P' and norm(r['doi_esperado'])==x['doi'],'fijación CSV histórico')
        req(r['archivo_json']==x['json'] and r['sha256_respuesta']==x['respuesta_json_sha256'] and r['resumen_asignable_a_edicion']=='no','JSON/abstract no asignable')
        j=x['json']
        if j not in cache:
            b=raws[j];cache[j]=(sha(b),json.loads(b))
        h,obj=cache[j]
        req(h==x['respuesta_json_sha256'],'hash JSON')
        if x['categoria']=='MISSING':
            req(r['estado_respuesta']=='MISSING' and not r['id_openalex_respuesta'] and not x['w'],'ausente conservado')
            continue
        req(r['id_openalex_respuesta']==x['w'] and r['doi_respuesta_primario']==x['doi_primario'],'W/DOI primario')
        item=obj['results'][int(x['idx'])]
        req(item['id'].endswith('/'+x['w']) and sum(y['id'].endswith('/'+x['w']) for y in obj['results'])==1,'índice y W único en respuesta')
        if x['categoria']=='LOCATION_ONLY_NO_EQUIVALENCIA':
            req(r['doi_match_kind']=='LOCATION_ONLY' and x['doi']!=x['doi_primario'] and norm(item['doi'])==x['doi_primario'] and x['doi'] in r['dois_locations_respuesta'].split('|'),'DOI location no equivalente')
        elif x['categoria']=='ID_ONLY_SIN_DOI_NI_RESUMEN':
            req(r['doi_match_kind']=='ID_ONLY' and not item['doi'] and item['abstract_inverted_index'] is None and not x['doi'],'ID_ONLY')
        else:
            req(r['doi_match_kind']=='PRIMARY_EXACT' and norm(item['doi'])==x['doi']==x['doi_primario'] and item['abstract_inverted_index'] is None,'DOI exacto sin resumen')
    req(len(cache)==18,'18 JSON brutos')
    return {'capturas':164,'cohortes':dict(Counter(r['g'] for r in matrix)),'categorias':dict(Counter(r['categoria'] for r in matrix)),'estados':dict(Counter(r['estado_propuesto'] for r in matrix)),'json_brutos':18,'custodia_constancias':6}
def ledger30(rows,matrix,sem,inventory,adjudicacion):
    req(blob(adjudicacion)==ADJ and blob(inventory)==IV and blob(sem)==SM,'origen pasaje30')
    req(len(rows)==len({r['id'] for r in rows})==len({r['doi'] for r in rows})==30,'30 capturas/DOI exactos')
    req(Counter(r['estado_propuesto'] for r in rows)=={'I_PROPUESTA':1,'P_CONSERVADA':29} and {r['id'] for r in rows if r['estado_propuesto']=='I_PROPUESTA'}=={'SRC-003'},'una I canónica')
    req({r['id'] for r in rows if r['custodia']=='PDF_PRIVADO_VERIFICADO'}=={'SRC-003'},'una constancia privada')
    req(all(r['estado_previo']=='P' and r['motivo'] for r in rows),'P histórica/motivos')
    oldids={r['id'] for r in matrix};oldw={r['w'] for r in matrix if r['w']};olddoi={norm(d) for r in matrix for d in ((r['doi'],r['doi_primario']) if 'doi_primario' in r else (r['doi'],)) if d}
    req(not oldids&{r['id'] for r in rows} and not oldw&{r['w'] for r in rows if r['w']} and not olddoi&{norm(r['doi']) for r in rows},'30 disjuntas de 164')
    semids={r['identidad'] for r in parse(sem)}
    def lookup(raw,key):
        rd=csv.DictReader(io.StringIO(raw.decode(),newline=''));d={}
        for n,r in enumerate(rd,2):d.setdefault(r[key],[]).append((n,rd.line_num,r))
        return d
    a=lookup(adjudicacion,'grupo');b=lookup(inventory,'identidad')
    for x in rows:
        id=x['id'];req(id not in semids and len(a[id])==len(b[id])==1,'fuera 1708 y captura única')
        n,lin,r=a[id][0];i,il,z=b[id][0]
        req(n==x['adj'] and lin==x['adjudicacion_fisica'] and i==x['inv'] and il==x['inventario_fisica'],'localizadores históricos exactos')
        req(norm(r['doi'])==x['doi']==norm(z['doi']) and r['decision_final']=='P' and z['decision_actual']=='P' and z['categoria']=='RESUMEN_PASAJE_YA_REGISTRADO' and z['impedimento_sin_reintento']=='no','DOI/P/pasaje previo')
        if x['w']:req(z['id_openalex']==x['w'],'W histórico exacto')
        req(r['fuente_localizador'].strip().rstrip(';')==x['source'].strip().rstrip(';') and r['nivel_evidencia']==x['nivel'],'fuente y nivel histórico')
    return {'capturas':30,'estados':dict(Counter(r['estado_propuesto'] for r in rows)),'constancias_privadas':1,'pertenecen_pasajes_historicos':True}
def ledger31(rows,matrix,sem,inventory,adjudicacion):
    req(blob(adjudicacion)==ADJ and blob(inventory)==IV and blob(sem)==SM,'origen pasaje31')
    req(len(rows)==len({r['id'] for r in rows})==len({r['doi'] for r in rows})==31,'31 capturas/DOI exactos')
    req(Counter(r['estado_propuesto'] for r in rows)=={'E2_PROPUESTA':1,'P_CONSERVADA':30} and {r['id'] for r in rows if r['estado_propuesto']=='E2_PROPUESTA'}=={'SRC-S-0137'},'una E2 canónica')
    req({r['id'] for r in rows if r['custodia']=='PDF_PRIVADO_VERIFICADO'}=={'SRC-S-0137'},'una constancia privada')
    req(all(r['estado_previo']=='P' and r['motivo'] for r in rows),'P histórica/motivos')
    oldids={r['id'] for r in matrix};oldw={r['w'] for r in matrix if r['w']};olddoi={norm(d) for r in matrix for d in ((r['doi'],r['doi_primario']) if 'doi_primario' in r else (r['doi'],)) if d}
    req(not oldids&{r['id'] for r in rows} and not oldw&{r['w'] for r in rows if r['w']} and not olddoi&{norm(r['doi']) for r in rows},'31 disjuntas de 194')
    req(next(r['w'] for r in rows if r['id']=='SRC-S-0137')=='W4387084778','E2 canónica pasaje31')
    semids={r['identidad'] for r in parse(sem)}
    def lookup(raw,key):
        rd=csv.DictReader(io.StringIO(raw.decode(),newline=''));d={}
        for n,r in enumerate(rd,2):d.setdefault(r[key],[]).append((n,rd.line_num,r))
        return d
    a=lookup(adjudicacion,'grupo');b=lookup(inventory,'identidad')
    for x in rows:
        id=x['id'];req(id not in semids and len(a[id])==len(b[id])==1,'fuera 1708 y captura única')
        n,lin,r=a[id][0];i,il,z=b[id][0]
        req(n==x['adj'] and lin==x['adjudicacion_fisica'] and i==x['inv'] and il==x['inventario_fisica'],'localizadores históricos exactos')
        req(norm(r['doi'])==x['doi']==norm(z['doi']) and r['decision_final']=='P' and z['decision_actual']=='P' and z['categoria']=='RESUMEN_PASAJE_YA_REGISTRADO' and z['impedimento_sin_reintento']=='no','DOI/P/pasaje previo')
        if x['w']:req(z['id_openalex']==x['w'],'W histórico exacto')
        req(r['fuente_localizador'].strip().rstrip(';')==x['source'].strip().rstrip(';') and r['nivel_evidencia']==x['nivel'],'fuente y nivel histórico')
    return {'capturas':31,'estados':dict(Counter(r['estado_propuesto'] for r in rows)),'constancias_privadas':1,'pertenecen_pasajes_historicos':True}
def simulate(matrix,data,pilot,fuentes,expected_pilot,expected_fuentes):
    req(blob(pilot)==expected_pilot and blob(fuentes)==expected_fuentes,'base exacta')
    old=parse(pilot);src=parse(fuentes);oldids={r['id'] for r in old}
    req(len(old)==len(oldids),'base sin duplicado')
    req(not ({r['id'] for r in matrix}|{r['w'] for r in matrix if r['w']})&oldids,'disyunción piloto')
    req(not {norm(r['doi']) for r in matrix if r['doi']}&{norm(r['doi']) for r in src if r['doi']},'disyunción DOI catálogo')
    cat=data['catalog'];ed=data['e2'];rows=data['rows']
    req({c.get('captura') or c['wid'] for c in cat}==I194 and len(cat)==5 and len({c['src'] for c in cat})==5 and not {c['src'] for c in cat}&{r['id'] for r in src},'cinco SRC nuevos libres')
    req(ed['id']=='SRC-S-0300' and ed['wid']=='W7165559074' and data['e2_pasaje']['id']=='SRC-S-0137' and data['e2_pasaje']['wid']=='W4387084778','E2 canónica')
    req(len(rows)==7 and {r[2] for r in rows if r[5]=='I'}==I194 and {r[2] for r in rows if r[5]=='E2'}==E225 and all(r[3]=='P' and r[8] and not r[6] and not r[7] for r in rows),'siete filas, P histórica')
    sio=io.StringIO(newline='');csv.writer(sio,lineterminator='\r\n',quoting=csv.QUOTE_ALL).writerows(rows);ext=sio.getvalue().encode()
    req(pilot.endswith(b'\n'),'base concluye salto de línea')
    candidate=pilot+ext;result=parse(candidate)
    req(candidate[:len(pilot)]==pilot and len(result)==len({r['id'] for r in result})==len(old)+7,'prefijo y siete nuevas')
    expect=totals(old);expect.update({'I':5,'E2':2});req(totals(result)==expect,'saldo aditivo')
    return {'filas_base':len(old),'filas_propuesta':len(result),'categorias':dict(expect),'definitivas':len(result)-expect.get('A',0),'pendientes_universo':2346-(len(result)-expect.get('A',0)),'piloto_blob_provisional':blob(candidate)}
def main():
    p=argparse.ArgumentParser()
    p.add_argument('--repo',required=True,type=Path);p.add_argument('--matrix',required=True,nargs=4,type=Path);p.add_argument('--matrix-pasaje30',required=True,type=Path);p.add_argument('--matrix-pasaje31',required=True,type=Path);p.add_argument('--adjudicacion-final',required=True,type=Path);p.add_argument('--data',required=True,type=Path);p.add_argument('--base-pilot',required=True,type=Path);p.add_argument('--base-fuentes',required=True,type=Path);p.add_argument('--base-pilot-blob',required=True);p.add_argument('--base-fuentes-blob',required=True)
    p.add_argument('--candidate-pilot',required=True,type=Path);p.add_argument('--candidate-fuentes',required=True,type=Path);p.add_argument('--adenda-piloto',required=True,type=Path);p.add_argument('--adenda-fuentes',required=True,type=Path);p.add_argument('--public-pdf',required=True,type=Path)
    a=p.parse_args();segments=[x.read_bytes() for x in a.matrix];d=a.data.read_bytes();pas=a.matrix_pasaje30.read_bytes();pas31=a.matrix_pasaje31.read_bytes()
    req([sha(x) for x in segments]==SEG and sha(d)==DATA and sha(pas)==PAS and sha(pas31)==PAS31,'paquete congelado (SRC provisionales; re-fijar hashes si se concilia)')
    matrix=sum((json.loads(x) for x in segments),[]);data=json.loads(d);mat30=json.loads(pas);mat31=json.loads(pas31)
    root=a.repo/'registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223'
    raws={k:(root/k).read_bytes() for k in {r['json'] for r in matrix if r['json']}}
    sem=(root/'adjudicacion-semantica-1708.csv').read_bytes();inv=(root/'inventario-pd-1969.csv').read_bytes()
    p=a.base_pilot.read_bytes();f=a.base_fuentes.read_bytes();adj=a.adjudicacion_final.read_bytes()
    req(blob(p)=='93e768816e1ce9537588b252c8760bf9b291aaaa' and blob(f)=='a7d437fb6eea61fd208430f379870b5f0ee1aa1e','base exacta #273')
    pp=a.candidate_pilot.read_bytes();ff=a.candidate_fuentes.read_bytes()
    req(pp==p+a.adenda_piloto.read_bytes() and ff==f+a.adenda_fuentes.read_bytes(),'prefijos literales')
    req(blob(pp)=='2f2517d4d078d29d7c307f96d89e76d64908d85a' and blob(ff)=='f24bbea3803b2f0b41a46d1362c16790bca00a07','blobs candidatos')
    req(len(parse(ff))==len(parse(f))+5 and len({z['id'] for z in parse(ff)})==len(parse(ff)),'fuentes nuevas únicas')
    q=a.public_pdf.read_bytes()
    req(len(q)==118904 and sha(q)==data['e2']['sha256_pdf_publica'] and blob(q)==data['e2']['git_blob_pdf'],'PDF CC BY 4 exacto')
    req({'W2000753814','W2157451148','SRC-S-0254','W4416563770','W2997863742','W4288716088'}<={r['id'] for r in parse(p) if r['etapa1']=='E1'},'seis E1 previas')
    def run():return {'matriz164':ledger(matrix,sem,inv,raws),'matriz30':ledger30(mat30,matrix,sem,inv,adj),'matriz31':ledger31(mat31,matrix+mat30,sem,inv,adj),'simulacion':simulate(matrix+mat30+mat31,data,p,f,a.base_pilot_blob,a.base_fuentes_blob)}
    first=run();req(first==run(),'dos pruebas idénticas')
    import copy
    negatives=[]
    # Mantener el DOI histórico de pasaje30 aunque no tenga columna primaria.
    collision=copy.deepcopy(mat30);collision[0]['doi']=mat31[0]['doi']
    try:ledger31(mat31,matrix+collision,sem,inv,adj)
    except ValueError as error:
        req(str(error)=='31 disjuntas de 194','negativo de colisión DOI histórica');negatives.append('doi_pasaje30')
    else:raise ValueError('negativo DOI histórico no rechazado')
    # La matriz164 conserva el DOI de respuesta primaria y el esperado.
    collision=copy.deepcopy(matrix);collision[0]['doi_primario']=mat31[0]['doi']
    try:ledger31(mat31,collision+mat30,sem,inv,adj)
    except ValueError as error:
        req(str(error)=='31 disjuntas de 194','negativo de colisión DOI primario');negatives.append('doi_primario_164')
    else:raise ValueError('negativo DOI primario no rechazado')
    for k,val in [('w','W000000'),('id','W4387084778'),('estado_propuesto','P_CONSERVADA')]:
        bad=copy.deepcopy(mat31);bad[11][k]=val
        try:ledger31(bad,matrix+mat30,sem,inv,adj)
        except (ValueError,KeyError):negatives.append(k)
        else:raise ValueError('negativo no rechazado: '+k)
    print(json.dumps({'resultado':first,'dos_corridas_identicas':True,'negativos':negatives},ensure_ascii=False,sort_keys=True,indent=2))
if __name__=='__main__':main()
