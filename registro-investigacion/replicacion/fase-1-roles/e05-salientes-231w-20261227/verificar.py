"""Reconstrucción documental sin red. Python 3.10+."""
import argparse,csv,io,json,re
from pathlib import Path
from collections import Counter,defaultdict
from decimal import Decimal
from acceso import D,huella
from base import BASE,NUEVA,DOI,BLOQUEADAS,MANIFIESTO,alcance,doi,wid,tabla,FASE
from capturar import PAGINAS,LIBRO,CAMPOS_SAL,CORTE,parametros,proyectar,saliente,serializar,sello
from cotejar import anteriores,fichas,lista,cotejo_doi

def informe(obj):
    return (json.dumps(obj,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
def csv_bytes(filas):
    buf=io.StringIO(newline='')
    out=csv.DictWriter(buf,fieldnames=list(filas[0]),lineterminator='\n')
    out.writeheader()
    out.writerows(filas)
    return buf.getvalue().encode()

def comprobar(ts,ws,custodia=None):
    assert len(ts)==230 and len(set(t['archivo'] for t in ts))==230
    assert [(t['tipo'],t['w']) for t in ts]==[('saliente',NUEVA),('entrante',NUEVA)]+[
        ('saliente',w) for w in ws if w!=NUEVA]
    assert not BLOQUEADAS.intersection(ws) and len(set(ws))==229
    nombres={t['archivo'] for t in ts}
    assert nombres=={x.name for x in PAGINAS.iterdir()}
    if custodia:
        assert {p.name for p in custodia.iterdir()}==nombres|{n+'.inicio' for n in nombres}
    q=json.loads((D/'capacidad.json').read_text())
    assert q['autenticada'] and q['http']==200 and q['daily_remaining_usd']>0
    assert q['unitario_usd']==0 and q['lista_usd']==0.0001
    fin=q['fin_utc']
    sal={}
    entrantes=[]
    for t in ts:
        tipo,w,n=t['tipo'],t['w'],t['archivo']
        assert t['base']==BASE and t['http']==200 and t['pagina']==1
        assert n==f'{tipo}-{w}-0001.json'
        assert fin<=t['inicio_utc']<=t['fin_utc']
        fin=t['fin_utc']
        assert Decimal(t['X-RateLimit-Remaining-USD'])>0
        assert Decimal(t['X-RateLimit-Cost-USD'])==Decimal('0' if tipo=='saliente' else '0.0001')
        assert t['sha256_original']==t['sha256_custodia'] and re.fullmatch('[0-9a-f]{64}',t['sha256_original'])
        b=(PAGINAS/n).read_bytes()
        assert huella(b)==t['sha256_proyeccion']
        proy=json.loads(b)
        if custodia:
            inicio=json.loads((custodia/(n+'.inicio')).read_bytes())
            assert inicio=={k:t[k] for k in ['base','tipo','w','archivo','pagina','consulta','entrada']}
            bruto=(custodia/n).read_bytes()
            assert huella(bruto)==t['sha256_original'] and len(bruto)==t['bytes_original']
            assert not re.search(rb'(?i)(api_key|authorization|bearer )',bruto)
            datos=json.loads(bruto)
            if tipo=='saliente':
                assert serializar(saliente(datos,w))==b
            else:
                m=datos['meta']
                assert m['count']==t['declaradas'] and m['next_cursor'] is None and not m.get('timed_out')
                assert m['per_page']==100 and serializar(proyectar(datos))==b
                filtros=m['x_query']['oqo']['filter_rows']
                assert len(filtros)==2 and {r['column_id']:r['value'] for r in filtros}==dict(
                    referenced_works=NUEVA,to_publication_date=CORTE)
        if tipo=='saliente':
            assert t['consulta']==dict(path='/works/'+w,select=CAMPOS_SAL) and t['entrada'] is None
            assert t['estado']==proy['estado'] and proy['w']==w
            assert set(proy)=={'w','doi','titulo','anio','estado','destinos'}
            refs=proy['destinos']
            if refs is None:
                assert t['estado'] in ('AUSENTE','CAMPO_INVALIDO') and t['observadas'] is None
            else:
                assert isinstance(refs,list) and all(wid(k)==k and k for k in refs)
                assert t['estado']==('LISTA_NO_VACIA' if refs else 'LISTA_VACIA')
                assert len(refs)==t['observadas']
            sal[w]=(t,proy)
        else:
            assert w==NUEVA and t['consulta']==parametros(NUEVA) and t['estado']=='TERMINAL'
            assert t['entrada']==sello('*') and t['salida'] is None
            assert len(proy)==t['declaradas']==t['observadas']==1
            assert proy[0]['w']=='W4393315877'
            entrantes.extend(proy)
    assert sal[NUEVA][1]['doi']==DOI and len(sal[NUEVA][1]['destinos'])==11
    return sal,entrantes

def reconstruir(custodia=None):
    ws,ids,archivos,prev=alcance()
    ts=list(map(json.loads,LIBRO.read_text().splitlines()))
    sal,entrantes=comprobar(ts,ws,custodia)
    anterior=anteriores()
    enlace,cat=fichas(ids)
    estados={r['identidad']:r['estado_proyectado'] for r in prev}
    assert len(ids)==265 and len(archivos)==34 and set(sal).isdisjoint(archivos)
    inv={r['identidad']:r for r in tabla(FASE+'campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv')}
    censo=[]
    aristas=[]
    historic=[]
    grupos=defaultdict(list)
    prev.append(dict(identidad=NUEVA,semilla=NUEVA))
    for r in prev:
        k,w=r['identidad'],r['semilla']
        consulta='NO'
        archivo=''
        origen=''
        refs=None
        d=''
        titulo=''
        if not w:
            estado='SIN_W_PROPIA'
        elif w in archivos:
            registros=archivos[w]
            refs=registros[0]['referencias']
            assert all(a['referencias']==refs for a in registros)
            d=registros[0]['doi']
            estado='LISTA_NO_VACIA' if refs else 'LISTA_VACIA'
            origen='RECUPERADA_LOCAL' if w in ('W3029173285','W1972567977') else 'ARCHIVADA'
            archivo='|'.join(a['path']+'#'+a['loc'] for a in registros)
            for a in registros:
                historic.append(dict(identidad=k,origen=w,ruta=a['path'],objeto=a['loc'],
                    sha256_blob=MANIFIESTO[a['path']],doi=a['doi'],cantidad=len(refs),
                    sha256_vector=huella(serializar(refs))))
        elif w in BLOQUEADAS:
            estado='EXCLUIDA_'+estados[k]
        else:
            t,o=sal[w]
            consulta='SI'
            archivo=t['archivo']
            refs=o['destinos']
            d=o['doi']
            titulo=o['titulo']
            estado=o['estado']
            origen='CAPTURA'
        dh=doi(ids[w]['doi_historico']) if w else ''
        fuente='CENSO' if dh else ''
        if not dh and w and k.startswith('10.'):
            dh=doi(k)
            fuente='CLAVE_LITERAL'
        if not dh and w and inv.get(k,{}).get('id_openalex')==w and inv[k]['doi']:
            dh=doi(inv[k]['doi'])
            fuente='INVENTARIO_W'
        cotejo=cotejo_doi(w,k,d,dh,cat) if w else dict(doi_previo='',doi_observado='',
            cotejo_doi='SIN_W',catalogo_posible='',doi_catalogo_posible='',limite='Sin W propia')
        censo.append(dict(identidad=k,w=w,consulta=consulta,procedencia=origen,estado=estado,
            referencias=len(refs) if refs is not None else '',titulo_consultado=titulo,
            fuente_doi_previo=fuente,**cotejo,localizador=archivo,entrante_402=estados.get(k,'SIN_RECIBO_PROPIO'),
            entrante_proyectada=estados[k] if k in estados else 'TERMINAL'))
        if refs is None:continue
        for i,dest in enumerate(refs,1):
            assert dest and wid(dest)==dest
            aristas.append(dict(identidad=k,origen=w,destino=dest,ordinal=i,procedencia=origen,
                par_entrante_previo='SI' if dest in anterior.get(w,set()) else 'NO'))
            grupos[dest].append((w,origen))
    assert len(censo)==len({r['identidad'] for r in censo})==279
    assert sum(r['entrante_proyectada']=='TERMINAL' for r in censo)==262
    destinos=[]
    for w,g in sorted(grupos.items()):
        destinos.append(dict(destino=w,apariciones=len(g),origenes=lista(s for s,_ in g),
           procedencias=lista(o for _,o in g),citante_previo_de=lista(anterior.get(w,set())),
           **enlace(w),cotejo='PENDIENTE_REVISION'))
    entr=[dict(semilla=NUEVA,citante=r['w'],doi=doi(r['doi']),titulo=r['titulo'],anio=r['anio'],
           autores=json.dumps(r['autores'],ensure_ascii=False),**enlace(r['w'],doi(r['doi'])),
           citante_previo_de=lista(anterior.get(r['w'],set())),cotejo='PENDIENTE_REVISION') for r in entrantes]
    pendientes=[r for r in destinos if r['pendientes']]
    assert len(pendientes)==88 and len({r['pendientes'] for r in pendientes})==88
    assert len(aristas)==len({(r['origen'],r['destino']) for r in aristas})==12934
    assert len(destinos)==9855
    resumen=dict(base=BASE,inicio_utc=ts[0]['inicio_utc'],fin_utc=ts[-1]['fin_utc'],
        cargo_cuota_diaria_usd=str(sum(Decimal(t['X-RateLimit-Cost-USD']) for t in ts)),
        peticiones=len(ts),salientes_solicitadas=len(sal),entrantes_solicitadas=len(entr),
        salientes_capturadas=dict(Counter(t['estado'] for t,_ in sal.values())),
        censo=dict(Counter(r['estado'] for r in censo)),
        recibos_entrantes=dict(Counter(r['entrante_proyectada'] for r in censo)),
        comparacion_doi=dict(Counter(r['cotejo_doi'] for r in censo if r['consulta']=='SI')),
        apariciones_por_procedencia=dict(Counter(r['procedencia'] for r in aristas)),
        apariciones=len(aristas),pares=len({(x['origen'],x['destino']) for x in aristas}),
        ya_observadas_entrantes=sum(r['par_entrante_previo']=='SI' for r in aristas),
        destinos=len(destinos),enlaces_destinos={k:sum(bool(r[k]) for r in destinos)
            for k in ['cohorte','pendientes','piloto','citante_previo_de']},
        destinos_exclusivos_captura=sum(r['procedencias']=='CAPTURA' for r in destinos),
        pendientes_exclusivos_captura=sum(r['procedencias']=='CAPTURA' for r in pendientes),
        destinos_de_captura=len({r['destino'] for r in aristas if r['procedencia']=='CAPTURA'}),
        sin_enlace_cohorte_ni_piloto=sum(not (r['cohorte'] or r['piloto']) for r in destinos),
        insumos=len(MANIFIESTO))
    return {'censo-279.csv':csv_bytes(censo),'antecedentes.csv':csv_bytes(historic),
        'aristas.csv':csv_bytes(aristas),'destinos.csv':csv_bytes(destinos),
        'cotejo-pendientes.csv':csv_bytes(pendientes),'entrante-tantra.csv':csv_bytes(entr),'resumen.json':informe(resumen),
        'insumos.json':informe(dict(base=BASE,sha256=MANIFIESTO))}

# Adenda posterior. Mantener el corte de cálculo #402 y sus 118 insumos.
CORTE403='baf9f10286eefe51b5bfd8a7e803270cad05941c'
COLA403=FASE+'e05-salientes22-cola230-20261227/cola-230.csv'
SHA403='62b580226160a768f03dd0ad33ec70e2d71dab3cbfe1f2daeb4d36605e7c5831'

def comparar_cola(b):
    if huella(b)!=SHA403:
        raise ValueError('Huella de la cola de #403 incorrecta')
    filas=list(csv.DictReader(io.StringIO(b.decode('utf-8-sig'),newline='')))
    original=(D/'cola.txt').read_text(encoding='utf-8').splitlines()
    valores=[r['W'] for r in filas]
    if len(set(valores))!=230 or valores!=original:
        raise ValueError('Difieren los identificadores o el orden de la cola')
    return len(valores)

def verificar_adenda(raiz=None):
    from base import git
    b=(raiz/COLA403).read_bytes() if raiz else git('show',CORTE403+':'+COLA403)
    n=comparar_cola(b)
    return dict(corte=CORTE403,archivo=COLA403,sha256=SHA403,filas=n,orden_identico=True)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--custodia',type=Path)
    p.add_argument('--destino',type=Path)
    a=p.parse_args()
    print(informe(verificar_adenda()).decode())
    salidas=reconstruir(a.custodia)
    if a.destino:
        a.destino.mkdir()
        for k,b in salidas.items():(a.destino/k).write_bytes(b)
    else:
        for k,b in salidas.items():assert (D/k).read_bytes()==b,k
        for l in (D/'SHA256SUMS').read_text().splitlines():
            h,k=l.split('  ',1)
            assert huella((D/k).read_bytes())==h,k
    print(salidas['resumen.json'].decode())
