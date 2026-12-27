import json
from verificar import D,rows,validar
a,b,r,q=[rows(D/f) for f in ('ledger-novedad-160.csv','reservas-comparativas-2.csv','censo-sin-titulo-106.csv','plan-metadata-minima-105-CONDICIONAL.csv')]
m=json.loads((D/'resumen.json').read_text());assert validar(a,b,r,q,m)
def no(label,args):
 try:validar(*args)
 except (AssertionError,ValueError,KeyError):print('RECHAZO',label)
 else:raise AssertionError(label)
z=[dict(x) for x in q];z[0]['W']='W2039048406';no('previa reintroducida',(a,b,r,z,m))
z=[dict(x) for x in q];z[0]['campos_solicitud_maximos']+=',abstract';no('campo ajeno',(a,b,r,z,m))
z=[dict(x) for x in q];z[0]['campos_solicitud_maximos']+=',authors';no('autoría no permitida',(a,b,r,z,m))
z=[dict(x) for x in q];z[0]['accion']='EJECUTADA';no('consulta no realizada afirmada',(a,b,r,z,m))
z=[dict(x) for x in r];next(x for x in z if x['estado'].startswith('CANDIDATA'))['en_privacidad98']='1';no('reserva privacidad inyectada',(a,b,z,q,m))
