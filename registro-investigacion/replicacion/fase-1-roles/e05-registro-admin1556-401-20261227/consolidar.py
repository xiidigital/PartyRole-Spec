#!/usr/bin/env python3
"""Consolida gestión documental por clave sin modificar estados E-05."""
import argparse,csv,hashlib,json,io,re,subprocess
from pathlib import Path
from collections import Counter
P=argparse.ArgumentParser();P.add_argument('--base',type=Path,help='checkout/materialización de rutas Git exactas o aliases CSV');P.add_argument('--output',type=Path,required=True);P.add_argument('--verify',action='store_true');a=P.parse_args()
# Materialización de insumos exactos sin originales ni acceso de red.
EXPECTED={'frozen390': '6f41e1ab6cdd8d5cb0304647280fe4ec0bcacbe4034aa1dcdce9b31d7608f8f4', 'saldo378': '61cbde6a47b545bfa3aa44ed13f5501e5bc8628d405da342e5c7c05550def0cd', 'pilot397': '702b6ad26aed4bc55b163fa46c418c4dab862a6b7ffeb0acdccb4e53225c4490', 'ledger420': '6519743551fd77597b62c2f1c39de5e00f1e8edefaf90e7dc20abd944b85399c', 'ledger73': '4e18d57d06f0d99e655160eda8e0da4e56f1c7f4a05ae557fa768ca9ff785b99', 'ledger596': 'f7ceab7fe17dc37e779c7f8838d0212c91fcc95ea56fae16237b46a9c8efe427', 'sem': '3727920767489011e86ba57688f7902e01966e5bb18e0b104b7c3e124503234b', 'inv': 'e47017a95adc46ee23f5954470a4f54efb2a1d0e2aa43d23cd07a35e251a0ded', 'admin322': 'cffd58ae94a04b4933a34b3083c2c82913c747b9fd21ee812c2cad66c1b6a457', 'admin56': '7154bae2d171d19f5197a99ac8e1fd2b6761b7d1543e5a7f1bdbb92c4521b6dc', 'admin7': '5165fb8808435dfd616161814f45c05b54461a1c7d335ff23084b5840fed12a3', 'gestion385': '3259fa66f827204e37669adfe672698b13d4a96d567f6557b0297f5b12cfa8af', 'gestion387': 'd82ed80f8a437b01d1e0f9387ed27db43fe09e9748c2029283600f452cbc20ac', 'gestion388': '0f062924ad92c0dcc6f95286a14ef5916b5cd4d497f72f2aa0d5be8e787179c2', 'gestion389': 'fb043694bb4d5a5b5e760b59054f2f9cd36821b3046e783191654f7c7cbe17db', 'gestion390': '714cdf0c6da37435a0b4d8522b337f223191f4f1cb660317db9facbefdd9a345', 'acta': '1cb1f89aa14b3ea89b7f3ec1680f5aa150034b02c272469c4673129385790c70', 'act137': '17d6ebd19d6f5ec6aadeb26b6ad7c9f1636980d1ff84f57f67e85be65fad720e', 'res24': '1896577379d04b348c6306e77fbaea05109cbe2eb6dc96240521374d38292c16', 'cust13': '32c7396ceac3513fb851e15876cce5e9e5dfb3b6f2e83909c767c8f9c4df218b'}
git_inputs=json.loads((Path(__file__).resolve().parent/'insumos-git.json').read_text())
assert set(git_inputs)==set(EXPECTED)
def source(k):
    m=git_inputs[k]
    if a.base:
        root=a.base.resolve()
        path=(root/m['path']).resolve()
        if not path.is_file():path=(root/(k+'.csv')).resolve()
        assert path.is_relative_to(root)
        return path.read_bytes()
    return subprocess.check_output(['git','show',m['commit']+':'+m['path']])
raw={k:source(k) for k in EXPECTED}
def sha(b):return hashlib.sha256(b).hexdigest()
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
assert all(sha(raw[k])==v==git_inputs[k]['sha256'] and blob(raw[k])==git_inputs[k]['blob'] for k,v in EXPECTED.items())
def index(k,key='identidad'):
 rows=list(csv.DictReader(io.StringIO(raw[k].decode('utf-8'),newline='')))
 d={}
 for n,r in enumerate(rows,2):
  assert r[key] not in d
  d[r[key]]=dict(r,ordinal=n)
 return d
frozen=index('frozen390');saldo=index('saldo378');pilot=index('pilot397','id');sem=index('sem');inv=index('inv')
g420=index('ledger420');g73=index('ledger73');g596=index('ledger596')
admin={k:index(k) for k in ('admin322','admin56','admin7')}
gest={n:index('gestion'+str(n)) for n in (385,387,388,389,390)}
act=index('acta','grupo');act137=index('act137');res24=index('res24');cust13=index('cust13')
def state(r):
 return r.get('etapa2') if r.get('etapa2') in ('I','E1','E2','D','A') else r.get('etapa1') if r.get('etapa1') in ('E1','D') else 'P'
S={i for i in frozen if state(pilot.get(i,{})) in ('P','A')}
L={i for i,r in frozen.items() if r['ledger_historico'] or r['pr_gestion']}
G=set(g420);H=set(g73);J=set(g596)
assert len(pilot)==858 and len(S)==1556 and len(S&(L|G|H))==963 and len(S&J)==593 and not J&(L|G|H)
assert S<=(L|G|H|J)
# Codes and explicit conditions only. A route closure is not global unavailability.
access_pat=re.compile(r'inaccesib|no accesible|no acce[dse]|sin (?:texto|archivo|copia|cuerpo)|suscripci[oó]n|restringid|http[ _]?(?:403|404|405|406|429|503)|timeout|captcha|anubis|barrera robot|redirecci[oó]n|sin respuesta primaria|html sin pdf|(?:pdf|repo)[ _]403',re.I)
terminal_pat=re.compile(r'no reintentar|no repetir|no reconsultar|http[ _]?(?:403|404|405|406|429|503)|(?:pdf|repo)[ _]403|suscripci[oó]n|restringid|captcha|anubis|timeout|robots|verificaci[oó]n js|archivo.{0,20}cerrado',re.I)
rows=[]
for i in sorted(S):
 f=frozen[i];b=saldo[i];s=sem.get(i,{});v=inv.get(i,{});p=pilot.get(i,{})
 hist=f['ledger_historico']; code=f['limite_historico']; pr=f['pr_gestion']
 # Determine historical administrative route status from actual ledger record.
 hrec={}
 if hist:
  hn={'ADMIN322':'admin322','GESTIONES56':'admin56','CIERRES7':'admin7'}[hist]
  hrec=admin[hn][i];assert hrec['ordinal']==int(f['registro_cierre_historico'])
 hreason=hrec.get('motivo',hrec.get('limite',''))
 g=gest[int(pr)][i] if pr else {}
 if pr:assert g['ordinal']==int(f['registro_gestion'])
 reason=g.get('motivo_o_evidencia_de_gestion',g.get('motivo_observado',''))
 gs=g.get('estado_gestion_observada',g.get('estado_gestion',''))
 tag=g596.get(i,{}).get('tipo_gestion','')
 actprev=b['accion_documental_historica']
 scopes=bool(re.search(r'RESERVA_ALCANCE',gs+' '+tag,re.I)) or bool(f['senal_reserva_alcance']=='1')
 edition=bool(re.search('EDICION|EDICIÓN',code+' '+actprev,re.I)) or gs.startswith('Manifestación distinta')
 custody=bool(re.search('CUSTODIA',code+' '+actprev,re.I)) or i in cust13 or gs.startswith('Custodia archivada')
 historical_access=bool(hist and not edition and not custody and (access_pat.search(code.replace('_',' ')) or access_pat.search(hreason) or hist=='CIERRES7'))
 new_access=bool(pr and not scopes and not edition and not custody and f['senal_recuperacion']!='1' and access_pat.search(gs+' '+reason) and terminal_pat.search(gs+' '+reason))
 # no retry where explicit historical action and evidence states route exhausted
 inherited_access=bool('NO_REINTENTAR' in actprev and v.get('impedimento_sin_reintento')=='si' and access_pat.search(v.get('tipo_impedimento','').replace('_',' ')))
 inherited_unspecified=bool('NO_REINTENTAR' in actprev and not inherited_access)
 # Preserve all known signals; label primary only. Never interpret lack of abstract as access closure.
 if state(p)=='A': category='A_PREEXISTENTE_NO_REABRIR'; close='NO_NUEVO_CIERRE_A'
 elif historical_access or new_access or inherited_access:category='CIERRE_GESTION_RUTA_ACCESO_ACREDITADO';close='CERRADA_RUTA_O_GESTION_SIN_NUEVA_VIA_ACREDITADA'
 elif scopes:category='RESERVA_ALCANCE';close='NO_CIERRE_ACCESO'
 elif edition:category='RESERVA_EDICION_NO_EQUIVALENTE';close='NO_CIERRE_ACCESO'
 elif custody:category='CUSTODIA_O_COPIA_PREEXISTENTE_NO_REPETIR';close='NO_CIERRE_ACCESO'
 elif hist:category='CIERRE_HISTORICO_OTRO_LIMITE_NO_ATRIBUIR_ACCESO';close='CIERRE_DOCUMENTAL_HISTORICO_OTRO_LIMITE'
 elif inherited_unspecified:category='IMPEDIMENTO_HEREDADO_SIN_CAUSA_ACCESO_ACREDITADA';close='NO_CIERRE_ACCESO'
 elif 'D_HISTORICA' in tag or b['marca_inventario_historica']=='D_NO_FORMAL':category='D_HISTORICA_NO_FORMAL_INSUFICIENCIA';close='NO_CIERRE_ACCESO'
 elif 'SELECCION_PREVIA' in tag:category='SELECCION_PREVIA_NO_LECTURA_CERTIFICADA';close='NO_CIERRE_ACCESO'
 elif s.get('resumen_asignable_a_edicion')=='si' or i in res24 or i in act137 or 'REPETIDA' in tag or 'AB1' in tag:category='LECTURA_O_RESUMEN_PREVIO_INSUFICIENTE';close='NO_CIERRE_ACCESO'
 elif s.get('resumen_presente')=='no' or s.get('resumen_asignable_a_edicion')=='no':category='TRAZA_METADATA_SIN_RESUMEN_ASIGNABLE';close='NO_CIERRE_ACCESO'
 else:category='TRAZA_DOCUMENTAL_SIN_EVIDENCIA_DE_CIERRE_ACCESO';close='NO_CIERRE_ACCESO'
 rows.append(dict(identidad=i,estado_cientifico=state(p),estado_gestion=category,cierre_administrativo=close,registro_saldo378=b['ordinal'],registro_piloto397=p.get('ordinal',''),registro_sem=s.get('ordinal',''),registro_inventario=v.get('ordinal',''),ledger_historico=hist,registro_ledger_historico=hrec.get('ordinal',''),codigo_limite_historico=code,pr_gestion=pr,registro_gestion=g.get('ordinal',''),codigo_estado_gestion_previo=gs,registro_420=g420.get(i,{}).get('ordinal',''),registro_73=g73.get(i,{}).get('ordinal',''),registro_596=g596.get(i,{}).get('ordinal',''),tipo_gestion596=tag,registro_acta=act.get(i,{}).get('ordinal',''),registro_acta137=act137.get(i,{}).get('ordinal',''),registro_res24=res24.get(i,{}).get('ordinal',''),registro_cust13=cust13.get(i,{}).get('ordinal',''),barrera_acceso_historica=int(historical_access),barrera_acceso_gestion=int(new_access),impedimento_heredado=int(inherited_access),impedimento_heredado_sin_causa=int(inherited_unspecified),reserva_alcance=int(scopes),reserva_edicion=int(edition),custodia_previa=int(custody),resumen_asignable=s.get('resumen_asignable_a_edicion',''),accion='NO_RECONSULTAR_SIN_NUEVA_EVIDENCIA_EXACTA' if close.startswith('CERRADA') or hist or inherited_unspecified or state(p)=='A' or scopes or custody else 'CONSERVAR_P_SIN_INFERIR_CIERRE_GLOBAL'))
assert len(rows)==len({r['identidad'] for r in rows})==1556
buf=io.StringIO(newline='');w=csv.DictWriter(buf,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
summary={'corte_piloto':'12bcb17bc62a86b36b8c3f4afd27f86570d311ca','corte_administrativo':'#401 sin cambio piloto respecto #397','universo':2346,'definitivas':790,'pendientes':len(rows),'cientifico':dict(Counter(r['estado_cientifico'] for r in rows)),'traza_union_anteriores':963,'traza_residual596':593,'gestion_primaria':dict(Counter(r['estado_gestion'] for r in rows)),'cierre_administrativo':dict(Counter(r['cierre_administrativo'] for r in rows)),'senales_no_sumables':{k:sum(r[k] for r in rows) for k in ('barrera_acceso_historica','barrera_acceso_gestion','impedimento_heredado','impedimento_heredado_sin_causa','reserva_alcance','reserva_edicion','custodia_previa')},'sha256_insumos':EXPECTED}
files={'registro-1556.csv':buf.getvalue().encode(),'manifest.json':(json.dumps(summary,indent=2,ensure_ascii=False)+'\n').encode()}
if a.verify:assert all((a.output/k).read_bytes()==v for k,v in files.items())
else:
 a.output.mkdir(parents=True,exist_ok=True);assert not any((a.output/k).exists() for k in files)
 for k,v in files.items():(a.output/k).write_bytes(v)
print(json.dumps(summary,indent=2,ensure_ascii=False))
