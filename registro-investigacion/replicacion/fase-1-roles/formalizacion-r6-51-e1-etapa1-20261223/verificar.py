#!/usr/bin/env python3
"""Verificador offline y controles negativos del lote local de 51 E1."""
from __future__ import annotations
import csv, hashlib, pathlib, json, sys, io
PKG=pathlib.Path(__file__).resolve().parent
ROOT=PKG.parents[3]
PHASE=ROOT/'registro-investigacion/replicacion/fase-1-roles'
R6=PHASE/'cribado-r6-local-20261222'
CROSS=PHASE/'salientes-43-nuevas-20261222'
PILOT=ROOT/'registro-investigacion/piloto.csv'
def readcsv(p):
    with p.open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f))
def normdoi(v):
    v=(v or '').strip().lower()
    for p in ('https://doi.org/','http://doi.org/','https://dx.doi.org/','http://dx.doi.org/'):
        if v.startswith(p): v=v[len(p):]; break
    return v.rstrip('/')
def digest(b):return hashlib.sha256(b).hexdigest()
QUERY_IDS=['W137437123','W1498444112','W1496126757','W1485087672','W1554807277','W1564001577','W1574699459','W1594773397','W1597487941','W1677686081','W1711794216','W1502679004','W111219300']
def query_error(qdir, qrows, decisions, logs, manifest):
    if manifest.get('ids_autorizados')!=QUERY_IDS or len(qrows)!=13 or len(decisions)!=13 or len(logs)!=13:return 'conjunto/denominador'
    if [x['id_solicitado'] for x in qrows]!=QUERY_IDS or [x['id_openalex'] for x in decisions]!=QUERY_IDS:return 'identidad/orden'
    if any(x['http']!='200' or x['reintentos']!='0' for x in decisions):return 'HTTP/reintentos'
    if sum(x['resumen_presente']=='sí' for x in decisions)!=7 or sum(x['resumen_presente']=='no' for x in decisions)!=6:return 'saldo de resúmenes'
    if any(x['decision_e05']!='P' or x['etapa']!='1; pasa a texto/lectura dirigida' for x in decisions):return 'decisión/etapa'
    if manifest.get('cantidad_consultas')!=13 or manifest.get('intentos_por_id')!=1 or manifest.get('reintentos')!=0 or manifest.get('api_key_valor_almacenado') is not False:return 'manifiesto'
    for row,log in zip(qrows,logs):
        ident=row['id_solicitado']; raw=(qdir/row['archivo_json']).read_bytes(); rawobj=json.loads(raw.decode('utf-8'))
        if log.get('id_solicitado')!=ident or log.get('http')!='200' or log.get('sha256_respuesta')!=digest(raw) or row['sha256_respuesta']!=digest(raw):return 'respuesta/huella '+ident
        if row['id_openalex_respuesta']!='https://openalex.org/'+ident or rawobj.get('id')!=row['id_openalex_respuesta']:return 'ID respuesta '+ident
        if normdoi(rawobj.get('doi'))!=normdoi(row['doi_respuesta']) or normdoi(row['doi_respuesta'])!=normdoi(row['doi_esperado']):return 'DOI respuesta '+ident
        abstract=(row.get('resumen') or ''); actual=digest(abstract.encode('utf-8')) if abstract else ''
        if row['sha256_resumen_utf8']!=actual:return 'hash resumen '+ident
        d=decisions[QUERY_IDS.index(ident)]
        if d['doi']!=row['doi_esperado'] or d['titulo_exacto']!=row['titulo_respuesta'] or d['sha256_respuesta']!=row['sha256_respuesta'] or d['sha256_resumen_utf8']!=actual:return 'dictamen desacoplado '+ident
    return None
def check(form, pilot_bytes, check_source_line=True, shared_bytes=None):
    rev=readcsv(R6/'revision-titular-76.csv')
    expected=[x for x in rev if x['decision_revisada']=='E1_ETAPA1_PROPUESTA']
    exp={x['id_openalex']:x for x in expected}
    if len(expected)!=51 or len(form)!=51:return 'conteo formal no es 51'
    got={x['id_openalex']:x for x in form}
    if len(got)!=51 or set(got)!=set(exp):return 'conjunto exacto de IDs no coincide'
    byid={x['id_openalex']:x for x in readcsv(R6/'cribado-1467.csv')}
    physical=(CROSS/'cruce-identidades-entrantes.csv').read_text(encoding='utf-8-sig').splitlines()
    for ident,x in exp.items():
        y=got[ident]; src=byid[ident]
        if y['decision']!='E1' or y['etapa']!='etapa 1':return 'decisión/etapa incorrecta '+ident
        if y['titulo']!=x['titulo'] or y['motivo_revision']!=x['motivo_revision'] or y['objeto_fuera_de_alcance']!=x['objeto_fuera_de_alcance']:return 'título/motivo sustituido '+ident
        if y['linea_fisica_cruce']!=x['linea_fisica_cruce']:return 'línea física sustituida '+ident
        if normdoi(y['doi_original'])!=normdoi(x['doi']) or normdoi(y['doi_normalizado'])!=normdoi(x['doi']):return 'DOI distinto '+ident
        if src['id_openalex']!=ident or src['titulo']!=x['titulo'] or normdoi(src['doi'])!=normdoi(x['doi']):return 'identidad no concuerda con R6 '+ident
        if src['categoria_cruce']!='NUEVA_SIN_COINCIDENCIA_EXACTA' or src['coincide_piloto326']!='no':return 'no es nueva en cruce '+ident
        if check_source_line:
            n=int(x['linea_fisica_cruce'])
            cells=next(csv.reader([physical[n-1]]))
            if cells[0]!=ident or normdoi(cells[1])!=normdoi(x['doi']) or cells[2]!=x['titulo']:return 'línea física distinta '+ident
        if 'sin resumen ni texto' not in y['evidencia'].lower():return 'límite de evidencia perdido '+ident
    base=(PKG/'piloto-historico-326.csv').read_bytes()
    if not pilot_bytes.startswith(base):return 'prefijo histórico del piloto alterado'
    rows=list(csv.DictReader(io.StringIO(pilot_bytes.decode('utf-8-sig'),newline='')))
    if len(rows)!=377:return 'piloto no contiene 326 históricas + 51 nuevas'
    if shared_bytes is not None and not shared_bytes.startswith(pilot_bytes):return 'piloto compartido no conserva exactamente el snapshot #252 como prefijo'
    old=list(csv.DictReader(io.StringIO(base.decode('utf-8-sig'),newline='')))
    if len(old)!=326:return 'snapshot histórico no contiene 326 filas'
    appended=rows[326:]
    if len(appended)!=51 or any(r['etapa1']!='E1' or r['etapa2'] or r['pendiente'] or r['duplicado_de'] for r in appended):return 'anexo piloto no es 51 E1 de etapa 1'
    expected_ids={x['id_piloto'] for x in form}
    if {r['id'] for r in appended}!=expected_ids:return 'sufijo E1 no conserva el conjunto exacto de 51 IDs formalizados'
    for row in appended:
        f=next((x for x in form if x['id_piloto']==row['id']),None)
        if f is None or f['titulo'] not in row['motivo'] or f"cruce-identidades-entrantes.csv:L{f['linea_fisica_cruce']}" not in row['motivo']:
            return 'sufijo E1 sustituido o sin procedencia exacta: '+row['id']
    all_ids=[r['id'] for r in rows]
    if len(all_ids)!=len(set(all_ids)):return 'ID duplicado en piloto'
    oldkeys={normdoi(r['id']) for r in old if normdoi(r['id']).startswith('10.')}
    for r in appended:
        d=normdoi(r['id']) if r['id'].strip().lower().startswith(('10.','https://doi.org/')) else ''
        if d and d in oldkeys:return 'DOI duplicado en piloto'
    return None

def main():
    form=readcsv(PKG/'formalizacion-e1-etapa1-51.csv'); pilot=(PKG/'piloto-propuesto-377.csv').read_bytes(); shared=PILOT.read_bytes(); err=check(form,pilot,shared_bytes=shared)
    if err: raise SystemExit('FALLO: '+err)
    r6=readcsv(R6/'cribado-1467.csv'); c247=readcsv(PHASE/'consolidado-907-propuestas-20261222/adjudicacion-final.csv')
    f8=readcsv(CROSS/'formalizacion-8-e1.csv'); ids8={x['grupo'] for x in f8}
    pd=[x for x in c247 if x['decision_final'] in ('P','D')]
    resid=[x for x in pd if x['grupo'] not in ids8]
    if (len(r6),sum(x['decision_propuesta']=='P_PENDIENTE' for x in r6),len(c247),len(pd),len(f8),len(resid))!=(1467,1280,907,697,8,689):raise SystemExit('FALLO: conteos de colas')
    # Intersection exact on captured OpenAlex IDs and normalized DOI.
    a=set(); b=set()
    for x in r6:
        if x['decision_propuesta']=='P_PENDIENTE':
            if x['id_openalex']:a.add(x['id_openalex'].lower())
            if normdoi(x['doi']):a.add('doi:'+normdoi(x['doi']))
    for x in resid:
        v=(x.get('id_proveedor') or '').strip().rstrip('/')
        if v:
            b.add(v.lower()); b.add(v.rsplit('/',1)[-1].lower())
        if normdoi(x['doi']):b.add('doi:'+normdoi(x['doi']))
    if a&b:raise SystemExit('FALLO: solapamiento R6 P / #247 residual: '+repr(sorted(a&b)))
    priorities=readcsv(PKG/'prioridades-20.csv'); contextual=readcsv(PKG/'comparadores-contextuales-5.csv'); blocked=readcsv(PKG/'impedimentos-sin-reintento-2.csv'); future=readcsv(PKG/'consulta-dirigida-futura-13.csv')
    if (len(priorities),len(contextual),len(blocked),len(future))!=(20,5,2,13):raise SystemExit('FALLO: partición 20 prioridades')
    if any(x['estado']!='P contextual; no E1 ni I' for x in contextual):raise SystemExit('FALLO: promoción de comparador contextual')
    if any('No; mantener P' not in x['avance_sin_consulta'] for x in blocked):raise SystemExit('FALLO: impedimento sin preservar')
    # The original authorization list stays intact. Query evidence and conservative
    # dispositions are a separate, immutable 13-ID package.
    qdir=PKG/'consultas-dirigidas-openalex-13-20261223'
    qmanifest=json.loads((qdir/'manifest.json').read_text(encoding='utf-8'))
    qrows=readcsv(qdir/'resultados-13.csv'); decisions=readcsv(qdir/'dictamenes-e05-13.csv')
    logs=[json.loads(x) for x in (qdir/'consultas-13.jsonl').read_text(encoding='utf-8').splitlines() if x.strip()]
    qerr=query_error(qdir,qrows,decisions,logs,qmanifest)
    if qerr:raise SystemExit('FALLO: consultas dirigidas: '+qerr)
    if any('NO REALIZADA' not in x['consulta'] for x in future):raise SystemExit('FALLO: autorización original alterada')
    # Negative controls.
    negatives=[]
    def reject(label,mut_form=None,mut_pilot=None,checkline=True):
        bad=check(mut_form if mut_form is not None else form,mut_pilot if mut_pilot is not None else pilot,checkline)
        if not bad:raise SystemExit('FALLO: negativo aceptado '+label)
        negatives.append(label)
    reject('omisión de fila',form[:-1])
    reject('duplicación de fila',form[:-1]+[form[0]])
    z=[dict(x) for x in form];z[0]['id_openalex']='W0000000000';reject('sustitución de ID',z)
    z=[dict(x) for x in form];z[0]['doi_normalizado']='10.0000/wrong';reject('sustitución de DOI',z)
    z=[dict(x) for x in form];z[0]['decision']='P';reject('cambio de categoría',z)
    z=[dict(x) for x in form];z[0]['etapa']='etapa 2';reject('cambio de etapa',z)
    z=[dict(x) for x in form];z[0]['titulo']='título de otra fila';reject('sustitución de título',z)
    z=[dict(x) for x in form];z[0]['linea_fisica_cruce']=str(int(z[0]['linea_fisica_cruce'])+1);reject('desplazamiento físico',z)
    reject('mutación del prefijo histórico',mut_pilot=b'X'+pilot[1:])
    base=(PKG/'piloto-historico-326.csv').read_bytes()
    def encode_pilot(rows):
        import io
        out=io.StringIO(newline=''); w=csv.DictWriter(out,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
        return out.getvalue().encode('utf-8')
    original_rows=list(csv.DictReader(io.StringIO(pilot.decode('utf-8-sig'),newline='')))
    reject('pérdida del prefijo histórico de 326',mut_pilot=pilot[len(base):])
    reject('truncado del sufijo de 51 E1',mut_pilot=base)
    reject('sufijo duplicado',mut_pilot=pilot+pilot[len(base):])
    z=[dict(x) for x in original_rows];z[-1]['id']='W0000000000';reject('sustitución de ID en sufijo de 51',mut_pilot=encode_pilot(z))
    z=[dict(x) for x in original_rows];z[-1]['etapa1']='P';reject('sufijo indebido/no E1',mut_pilot=encode_pilot(z))
    z=[dict(x) for x in original_rows];z[0]['motivo']='registro histórico sustituido';reject('sustitución en prefijo de 326',mut_pilot=encode_pilot(z))
    if not check(form,pilot,shared_bytes=pilot+b'\n') is None: raise SystemExit('FALLO: prefijo compartido exacto rechazado')
    negatives.append('piloto compartido acepta extensión posterior sin cambiar snapshot')
    if not check(form,pilot,shared_bytes=pilot[:-1]): raise SystemExit('FALLO: truncado compartido no rechazado')
    negatives.append('truncado del prefijo compartido')
    # Exact query package negatives: replace an ID, DOI, or a valid-looking digest.
    def reject_query(label,idx,field,value):
        bad=[dict(x) for x in decisions];bad[idx][field]=value
        if not query_error(qdir,qrows,bad,logs,qmanifest):raise SystemExit('FALLO: negativo consulta aceptado '+label)
        negatives.append(label)
    reject_query('sustitución de ID de consulta',0,'id_openalex','W0000000000')
    reject_query('sustitución de DOI consulta',0,'doi','10.0000/wrong')
    reject_query('sustitución hash resumen de 64 hex',0,'sha256_resumen_utf8','a'*64)
    reject_query('promoción E1 de resumen sin texto',0,'decision_e05','E1')
    # Negativo explícito: promover un comparador contextual a I/E1 no supera la partición de estados.
    z=[dict(x) for x in contextual];z[0]['estado']='I';
    if all(x['estado']=='P contextual; no E1 ni I' for x in z):raise SystemExit('FALLO: negativo de comparador contextual')
    negatives.append('promoción de comparador contextual')
    # hash manifest: el propio manifest queda fuera de su lista.
    for line in (PKG/'SHA256SUMS').read_text(encoding='utf-8').splitlines():
        expected_hash,path=line.split('  ',1); target=PKG/path
        if not target.is_file() or digest(target.read_bytes())!=expected_hash:raise SystemExit('FALLO: hash '+path)
    recorded=(PKG/'PILOTO_SHA256.txt').read_text().split()[0]
    if digest(pilot)!=recorded:raise SystemExit('FALLO: hash piloto')
    # Every nested response has its own SHA in the query ledger; top-level package
    # hashes are checked separately by the documented sha256sum command.
    print(f'OK: 51 E1 etapa 1; snapshot fijo 326+51=377; piloto compartido conserva snapshot como prefijo (extensión actual={len(list(csv.DictReader(shared.decode("utf-8-sig").splitlines())))-377}); R6 P=1280; #247 P/D=689; solapamiento=0; prioridades=20 (5+2+13); consultas exactas=13 HTTP200, resúmenes=7/6; negativos={len(negatives)}; hashes OK')
    print('Negativos: '+', '.join(negatives))
if __name__=='__main__':main()
