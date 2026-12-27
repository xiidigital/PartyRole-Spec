#!/usr/bin/env python3
"""Ordena metadatos residuales, no emite decisiones ni autoriza nuevas consultas."""
import argparse,csv,hashlib,io,json
from pathlib import Path
from collections import Counter
P=argparse.ArgumentParser()
keys=('frozen','saldo','pilot','ledger420','ledger73','sem','inv')
for k in (*keys,'output'):P.add_argument('--'+k,type=Path,required=True)
P.add_argument('--verify',action='store_true')
a=P.parse_args()
def sha(b):return hashlib.sha256(b).hexdigest()
raw={k:getattr(a,k).read_bytes() for k in keys}
EXPECTED={'frozen': '6f41e1ab6cdd8d5cb0304647280fe4ec0bcacbe4034aa1dcdce9b31d7608f8f4', 'saldo': '61cbde6a47b545bfa3aa44ed13f5501e5bc8628d405da342e5c7c05550def0cd', 'pilot': 'd32355b57a2e8be0ed879e37addd70e806d70e267c9131a7ff7ee96643292be9', 'ledger420': '6519743551fd77597b62c2f1c39de5e00f1e8edefaf90e7dc20abd944b85399c', 'ledger73': '4e18d57d06f0d99e655160eda8e0da4e56f1c7f4a05ae557fa768ca9ff785b99', 'sem': '3727920767489011e86ba57688f7902e01966e5bb18e0b104b7c3e124503234b', 'inv': 'e47017a95adc46ee23f5954470a4f54efb2a1d0e2aa43d23cd07a35e251a0ded'}
assert all(sha(raw[k])==v for k,v in EXPECTED.items())
def read(b):return list(csv.DictReader(io.StringIO(b.decode('utf-8'),newline='')))
def index(k,field):
    d={}
    for n,r in enumerate(read(raw[k]),2):
        assert r[field] not in d
        d[r[field]]=dict(r,ordinal=n)
    return d
b=index('frozen','identidad'); hist=index('saldo','identidad'); pilot=index('pilot','id')
g=index('ledger420','identidad'); h=index('ledger73','identidad'); sem=index('sem','identidad'); inv=index('inv','identidad')
def state(r):
    return r.get('etapa2') if r.get('etapa2') in ('I','E1','E2','D','A') else r.get('etapa1') if r.get('etapa1') in ('D','E1') else 'P'
A={i for i in b if state(pilot.get(i,{})) in ('P','A')}
L={i for i,r in b.items() if r['ledger_historico'] or r['pr_gestion']};G=set(g);H=set(h)
assert len(b)==1653 and len(pilot)==855 and len(A)==1559
assert len(G)==420 and len(H)==73 and not G&H
assert [len(A&L),len(A&G),len(A&H),len(A&L&G),len(A&L&H),len(A&(L|G|H))]==[666,402,72,138,39,963]
U=A-(L|G|H)
assert len(U)==596
# AB1 completed second reading, known exact list communicated to coordination;
# not part of the three set subtraction, added solely to avoid repetition.
AB1=set('SRC-002 SRC-S-0075 SRC-S-0080 SRC-S-0083 SRC-S-0090 SRC-S-0104 SRC-S-0128 SRC-S-0131 SRC-S-0188 SRC-S-0228 SRC-S-0229 SRC-S-0284 SRC-S-0371 SRC-S-0626 SRC-S-0659 W1434156812 W1548826881 W1756796015 W1816593978 W182098287 W185700930 W1969132351 W199211904 W1998325934 W2009500312'.split())
assert len(U&AB1)==23
rows=[]
for i in U:
    r=hist[i];s=sem.get(i,{});v=inv.get(i,{})
    assigned=s.get('resumen_asignable_a_edicion')=='si' and s.get('resumen_presente')=='si'
    recalc=sha(s['resumen_reconstruido'].encode()) if assigned else ''
    hmatch=assigned and recalc==s.get('sha256_resumen_utf8')
    histact=r['accion_documental_historica']; cat=r['categoria_documental_historica']
    # Scope/safety screening and previous read reconciliation are mandatory
    # before any actual inspection; no title or abstract is emitted.
    if state(pilot.get(i,{}))=='A':
        rank,label=90,'A_PREEXISTENTE_NO_REABRIR'
    elif i in AB1:
        rank,label=91,'RELECTURA_AB1_YA_REALIZADA_NO_REPETIR'
    elif v.get('decision_actual')=='D' or r['marca_inventario_historica']=='D_NO_FORMAL':
        rank,label=92,'D_HISTORICA_NO_FORMAL_CONSERVAR_SIN_CONSULTA'
    elif 'NO_REINTENTAR' in histact or v.get('impedimento_sin_reintento')=='si':
        rank,label=93,'IMPEDIMENTO_HEREDADO_NO_REINTENTAR'
    elif 'SIN_RELECTURA_OPERATIVA' in histact:
        rank,label=94,'RESUMEN_PREVIO_NO_RELECTURA_OPERATIVA'
    elif 'CONCILIAR_IDENTIDAD_EDICION' in histact:
        rank,label=95,'IDENTIDAD_EDICION_NO_FUSIONAR'
    elif assigned and not hmatch:
        rank,label=96,'HUELLA_DIVERGENTE_CONSERVAR_P'
    elif 'VERIFICAR_CUSTODIA' in histact or 'LOCALIZAR_ACTA' in histact or 'LOCALIZAR_RESUMEN_ARCHIVADO' in histact:
        rank,label=20,'RECUPERAR_ACTA_O_CUSTODIA_PREEXISTENTE_NO_RECONSULTAR'
    elif hmatch and histact=='PRIORIZAR_CONTRASTE_CONCEPTUAL_SI_EVIDENCIA_LEGITIMA':
        rank,label=10,'CONTRASTE_CONCEPTUAL_ARCHIVADO_SI_NO_REVISADO'
    elif hmatch:
        rank,label=30,'REVISAR_RESUMEN_ARCHIVADO_SI_NO_REVISADO'
    else:
        rank,label=40,'P_SIN_RESUMEN_ASIGNABLE_VERIFICAR_TRAZA_SIN_EXCLUIR'
    rows.append(dict(prioridad=rank,accion_triage=label,identidad=i,estado_cientifico=state(pilot.get(i,{})),
                     categoria_historica=cat,registro_saldo=r['ordinal'],registro_sem=s.get('ordinal',''),
                     categoria_semantica=s.get('categoria_motivo_semantica',''),resumen_asignable='si' if assigned else 'no',
                     sha256_archivada=s.get('sha256_resumen_utf8',''),sha256_recalculada=recalc,
                     coincide_sha='si' if hmatch else 'no' if assigned else 'no_aplica',
                     consulta_previa_inventario=v.get('consulta_previa',''),decision_inventario=v.get('decision_actual',''),
                     impedimento_inventario=v.get('tipo_impedimento',''),accion_historica=histact,ab1_realizada=int(i in AB1)))
rows.sort(key=lambda r:(r['prioridad'],r['categoria_historica'],r['identidad']))
buf=io.StringIO(newline='')
w=csv.DictWriter(buf,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
summary={'estado':'candidato_394_no_integracion_afirmada','definitivas_proyectadas':787,'pendientes_proyectadas':1559,
         'conjuntos_pendientes':{'ledger_390':666,'cribado_420':402,'cribado_73':72,'interseccion_390_420':138,'interseccion_390_73':39,'interseccion_420_73':0,'union':963,'fuera_union':596},
         'fuera_por_categoria':dict(Counter(r['categoria_historica'] for r in rows)),
         'fuera_por_prioridad':dict(Counter(r['accion_triage'] for r in rows)),
         'fuera_por_huella':dict(Counter(r['coincide_sha'] for r in rows)),
         'fuera_ab1_previo':len(U&AB1),'sha256_insumos':{k:sha(v) for k,v in raw.items()}}
files={'prioridad-596.csv':buf.getvalue().encode(),'resumen.json':(json.dumps(summary,indent=2,ensure_ascii=False)+'\n').encode()}
if a.verify:
    assert all((a.output/k).read_bytes()==v for k,v in files.items())
else:
    a.output.mkdir(parents=True,exist_ok=True)
    assert not any((a.output/k).exists() for k in files)
    for k,v in files.items():(a.output/k).write_bytes(v)
print(json.dumps(summary,indent=2))
