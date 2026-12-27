import json
from verificar import D,rows,validar
a,b,c,e,d=[rows(D/p) for p in ('ledger-base-1552-reconciliado.csv','saldo-1550-414.csv','proyeccion-1549-SOLO-SI-419.csv','cambios-ruta-15.csv','dictamenes-2-integrados-1-condicionado.csv')]
m=json.loads((D/'balance.json').read_text());assert validar(a,b,c,e,d,m)
def no(label,args):
 try:validar(*args)
 except (AssertionError,KeyError,ValueError):print('RECHAZO',label)
 else:raise AssertionError(label)
no('W300 eliminada antes de fusión',(a,c,c,e,d,m))
z=[dict(x) for x in e];next(x for x in z if x['HTTP']=='307')['cierre_acceso_nuevo']='SI_RUTA_LITERAL_TERMINAL';no('307 convertido en acceso denegado',(a,b,c,z,d,m))
z=[dict(x) for x in e];next(x for x in z if x['HTTP']=='ND')['HTTP']='403';no('error interno convertido en HTTP',(a,b,c,z,d,m))
z=[dict(x) for x in e];z[0]['clave']=z[1]['clave'];no('gestión duplicada',(a,b,c,z,d,m))
z=[dict(x) for x in e];next(x for x in z if x['HTTP']=='200')['cierre_acceso_nuevo']='SI_RUTA_LITERAL_TERMINAL';no('original recuperado contado como falta de acceso',(a,b,c,z,d,m))
