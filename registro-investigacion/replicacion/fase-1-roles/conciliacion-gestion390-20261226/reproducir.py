#!/usr/bin/env python3
"""Conciliación offline por clave estricta. No consulta red, no publica."""
import argparse,csv,hashlib,json,re,io,subprocess
from pathlib import Path
from collections import Counter
COMMIT="a25d4662f2557e30737ea38486c13603811206bb"
PREFIX="registro-investigacion/replicacion/fase-1-roles/"
PATHS={
    "saldo":PREFIX+"conciliacion-saldo1653-20261226/saldo-1653.csv",
    "piloto":"registro-investigacion/piloto.csv",
    "385":PREFIX+"e05-cinco-I-gestiones89-20261226/gestiones-89.csv",
    "387":PREFIX+"e05-seis-dictamenes-20261226/gestiones-36.csv",
    "388":PREFIX+"e05-dieciseis-gestiones97-20261226/gestiones-97.csv",
    "389":PREFIX+"e05-once-gestiones56-20261226/gestiones-56.csv",
    "390":PREFIX+"e05-once-gestiones65-20261226/gestiones-65.csv",
}
P=argparse.ArgumentParser()
P.add_argument('--base',type=Path,help="checkout o materialización de archivos exactos; si se omite usa git show del commit fijado")
P.add_argument('--output',required=True,type=Path)
P.add_argument('--verify',action='store_true',help="coteja salidas existentes, no escribe")
a=P.parse_args()
def source(k):
    path=PATHS[k]
    return (a.base/path).read_bytes() if a.base else subprocess.check_output(["git","show",COMMIT+":"+path])
def read(raw,key):
    rows=list(csv.DictReader(io.StringIO(raw.decode('utf-8'),newline='')))
    d={}
    for n,r in enumerate(rows,2):
        assert r[key] not in d
        d[r[key]]=dict(r,registro=n)
    return d
def digest(b):
    return {'sha256':hashlib.sha256(b).hexdigest(),'git_blob_sha1':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
expected={
    "saldo":"61cbde6a47b545bfa3aa44ed13f5501e5bc8628d405da342e5c7c05550def0cd",
    "piloto":"45ddf7260cee93c807a7062cd27f1fa86cbef8dd864245d70f1606bba15fa3a3",
    "385":"3259fa66f827204e37669adfe672698b13d4a96d567f6557b0297f5b12cfa8af",
    "387":"d82ed80f8a437b01d1e0f9387ed27db43fe09e9748c2029283600f452cbc20ac",
    "388":"0f062924ad92c0dcc6f95286a14ef5916b5cd4d497f72f2aa0d5be8e787179c2",
    "389":"fb043694bb4d5a5b5e760b59054f2f9cd36821b3046e783191654f7c7cbe17db",
    "390":"714cdf0c6da37435a0b4d8522b337f223191f4f1cb660317db9facbefdd9a345",
}
raw={k:source(k) for k in PATHS}
insumos={k:dict(ruta=PATHS[k],**digest(b)) for k,b in raw.items()}
assert all(insumos[k]["sha256"]==v for k,v in expected.items()),"corte distinto"
assert insumos["piloto"]["git_blob_sha1"]=="29df812b69b05b1f80196e9964e41612167345aa"
saldo=read(raw["saldo"],'identidad'); pilot=read(raw["piloto"],'id')
g={}
for n in (385,387,388,389,390):
    ledger=read(raw[str(n)],'identidad')
    assert len(ledger)=={385:89,387:36,388:97,389:56,390:65}[n]
    for i,r in ledger.items():
        assert i in saldo
        assert i not in g, i
        g[i]=(n,r)
assert len(saldo)==1653 and len(pilot)==827 and len(g)==343
def definite(p):
    return p.get('etapa2') if p.get('etapa2') in {'I','E1','E2','D'} else p.get('etapa1') if p.get('etapa1') in {'E1','D'} else ''
def signals(r):
    # Sólo señales explícitas; se conservan independientes (una copia alternativa
    # puede coexistir con un error en otra ruta). No inferir acceso global ni texto exacto.
    s=r.get('estado_gestion_observada',r.get('estado_gestion',''))
    t=' '.join((s,r.get('motivo_o_evidencia_de_gestion',r.get('motivo_observado','')))).lower()
    h=r.get('sha256_original_si_acreditada',r.get('sha256_original_si_consta',''))
    recovered=bool(h) or bool(re.search(r'http[ _]?200[ _]?(?:pdf|.*?tesis|.*?preprint|.*?copia)|original privado|copia privada|original preservado|copia preservada',t))
    repeat=bool(re.search(r'no[ _]repetid|no[ _]reconsultad|sin reconsulta|no redescargar|no recuperar de nuevo|(?:anteriormente|previamente) (?:examinad|preservad)|históric[ao].{0,85}(?:sin reconsulta|no repetir)|custodia (?:previa|archivada|histórica)|antecedente terminal',t))
    terminal=bool(re.search(r'http[ _]?(?:403|404|405|406|429|503)|(?:pdf|repo)[ _]403|(?:pdf|bitstream|doi|portal|repositorio).{0,30}(?:inaccesible|no accesible)|acceso (?:restringido|de pago)|suscripci[oó]n|robots|verificaci[oó]n js|herramienta.{0,18}no accesible|editorial_inaccesible_herramienta|cap[ií]tulo restringido|archivo vor.{0,30}cerrado|ruta doi no accesible',t))
    reserve=bool(re.search(r'reserva_alcance|reserva sin|reserva de alcance',t))
    return s,h,bool(recovered),bool(repeat),bool(terminal),bool(reserve)
rows=[]
for i,b in saldo.items():
    p=pilot.get(i,{})
    status=definite(p) or ('A' if p.get('etapa2')=='A' else 'P')
    pr,r=g.get(i,('',{}))
    state,h,rec,repeat,terminal,reserve=signals(r)
    prior=b['ledger_cierre_gestion']
    rows.append(dict(identidad=i,registro_saldo=b['registro'],categoria_historica=b['categoria_documental_historica'],
                     estado_cientifico_390=status,registro_piloto=p.get('registro',''),
                     ledger_historico=prior,registro_cierre_historico=b['registro_cierre'],limite_historico=b['tipo_limite_cierre'],
                     pr_gestion=pr,registro_gestion=r.get('registro',''),estado_gestion_literal=state,
                     d_historica_no_formalizada=int(bool(re.search(r'\bD\b.*(?:hist[oó]ric|no formaliz)|(?:hist[oó]ric|no formaliz).*\bD\b',r.get('disposicion_posterior',''),re.I))),
                     original_sha_declarado=int(bool(h)),senal_recuperacion=int(rec),senal_antecedente_no_repetido=int(repeat),
                     senal_barrera_ruta=int(terminal),senal_reserva_alcance=int(reserve)))
assert len(rows)==1653
assert Counter(r['estado_cientifico_390'] in {'P','A'} for r in rows)=={True:1587,False:66}
assert not any(r['ledger_historico'] and r['pr_gestion'] for r in rows)
buf=io.StringIO(newline='')
w=csv.DictWriter(buf,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
outputs={"conciliacion-1653.csv":buf.getvalue().encode('utf-8')}
def count(rows):
    return {'total':len(rows),'cientifico':dict(Counter(r['estado_cientifico_390'] for r in rows)),
            'ledger_historico':sum(bool(r['ledger_historico']) for r in rows),
            'ledger_nuevo':sum(bool(r['pr_gestion']) for r in rows),
            **{k:sum(r[k] for r in rows) for k in ('d_historica_no_formalizada','original_sha_declarado','senal_recuperacion','senal_antecedente_no_repetido','senal_barrera_ruta','senal_reserva_alcance')}}
pending=[r for r in rows if r['estado_cientifico_390'] in {'A','P'}]
summary={'corte':COMMIT,'universo':2346,'definitivas':759,'pendientes':1587,
         'insumos':insumos,
         'saldo_base':count(rows),'pendientes_solo':count(pending),'gestiones_por_pr':{str(n):count([r for r in rows if r['pr_gestion']==n]) for n in (385,387,388,389,390)},
         'gestiones_P_A_por_pr':{str(n):count([r for r in pending if r['pr_gestion']==n]) for n in (385,387,388,389,390)},
         'limites_historicos_pendientes':dict(Counter(r['limite_historico'] for r in pending if r['ledger_historico'])),
         'pendientes_sin_ledger':sum(not r['ledger_historico'] and not r['pr_gestion'] for r in pending)}
outputs['resumen.json']=(json.dumps(summary,indent=2,ensure_ascii=False)+'\n').encode('utf-8')
if a.verify:
    assert all((a.output/name).read_bytes()==b for name,b in outputs.items()),"salida distinta"
else:
    a.output.mkdir(parents=True,exist_ok=True)
    assert not any((a.output/name).exists() for name in outputs),"no se sobreescriben resultados"
    for name,b in outputs.items():
        (a.output/name).write_bytes(b)
print(json.dumps(summary,indent=2,ensure_ascii=False))
