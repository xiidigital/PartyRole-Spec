import copy
from verificar import args,load,verify,rows,P
z=args();d=load(z);p=rows((P/'conciliacion-35.csv').read_bytes())
verify(d,p)
def reject(edit):
 q=copy.deepcopy(p);edit(q)
 try:verify(d,q)
 except AssertionError:return
 raise AssertionError('Se aceptó una mutación inválida')
def duplicate(q):q[1]['clave']=q[0]['clave']
def alias(q):q[0]['clave']=next(x['clave'] for x in rows(d['saldo.csv']) if x['clave'] not in {r['clave'] for r in q} and x['cierre_acceso_heredado_419']=='NO_CIERRE_ACCESO' and x['motivo_cientifico_actual']!='P_RESERVA_ALCANCE')
def hashurl(q):q[0]['url_sha256']='0'*64
def prior_out(q):q[0]['clave']='W4389000967'
def reserved(q):q[0]['clave']=next(x['clave'] for x in rows(d['saldo.csv']) if x['motivo_cientifico_actual']=='P_RESERVA_ALCANCE')
def isolated_receipt(q):next(x for x in q if x['insumo_indice']=='3')['corroboracion']=''
for f in (duplicate,alias,hashurl,prior_out,reserved,isolated_receipt):reject(f)
print('Seis controles negativos rechazados; no se muestran claves ni URLs de reservas.')
