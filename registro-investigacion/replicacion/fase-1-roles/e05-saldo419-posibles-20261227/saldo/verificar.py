from pathlib import Path
import csv,json,hashlib,collections,argparse
from generar import dictamen_projection
D=Path(__file__).resolve().parent
def rows(p):return list(csv.DictReader(p.open()))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def validar(a,b,c,e,d,m,base=None,p414=None,p419=None,respaldo=None):
 assert len(a)==len({r['clave'] for r in a})==1552
 assert len(e)==len({r['clave'] for r in e})==15
 assert b==[r for r in a if r['estado_414'] in ('P','A')] and c==[r for r in b if r['clave']!='W3006834538']
 assert len(b)==1550 and len(c)==1549
 assert {r['clave']:r['estado_414'] for r in a if r['estado_414'] not in ('P','A')}=={'SRC-S-0234':'E2','W2408441917':'D'}
 assert next(r for r in b if r['clave']=='W3006834538')['estado_414']=='P'
 assert {r['clave'] for r in e if r['cierre_acceso_nuevo']=='SI_RUTA_LITERAL_TERMINAL'}=={'W2741223763','W2800827505','W4415012996','W7156169592','W2152587002','W2538601868'}
 assert {r['HTTP'] for r in e if r['cierre_acceso_nuevo']=='SI_RUTA_LITERAL_TERMINAL'}=={'403','404','503'}
 assert collections.Counter(r['HTTP'] for r in e)=={'403':2,'503':3,'404':1,'307':1,'200':2,'ND':6}
 assert all(r['cierre_acceso_nuevo']=='NO' for r in e if r['HTTP'] in ('307','200','ND'))
 assert all(r['estado_cientifico']=='P' for r in e)
 by={r['clave']:r for r in a}
 for r in e:
  x=by[r['clave']]
  assert x['estado_414']=='P' and x['motivo_base_registrado']==r['gestion_base']
  assert x['cierre_acceso_base']==r['cierre_acceso_base']=='NO_CIERRE_ACCESO'
  assert x['manejo_admin_actual']==r['manejo_nuevo'] and x['antecedente_nuevo']==r['origen_ancla']
  assert x['cierre_acceso_actual']==('CERRADA_RUTA_LITERAL_HTTP_TERMINAL_NUEVA' if r['cierre_acceso_nuevo']=='SI_RUTA_LITERAL_TERMINAL' else 'NO_CIERRE_ACCESO')
 assert {r['clave'] for r in a if r['estado_414']=='P' and r['manejo_admin_actual']!=r['manejo_admin_base']}=={r['clave'] for r in e}
 assert collections.Counter(r['estado_414'] for r in b)=={'P':1539,'A':11} and collections.Counter(r['estado_414'] for r in c)=={'P':1538,'A':11}
 for key,rr,pre in (('base',a,True),('integrado_414',b,False),('proyeccion_solo_si_419',c,False)):
  z=m[key];assert z['saldo']==len(rr)
  for field,col in (('estados_cientificos','estado_base' if pre else 'estado_414'),('motivo_base_registrado','motivo_base_registrado'),('motivo_cientifico','motivo_cientifico_base' if pre else 'motivo_cientifico_actual'),('manejo_admin','manejo_admin_base' if pre else 'manejo_admin_actual'),('cierre_acceso','cierre_acceso_base' if pre else 'cierre_acceso_actual')):
   assert z[field]==dict(collections.Counter(r[col] for r in rr))
 assert m['decisiones_integradas_base']+len(a)==m['decisiones_integradas_414']+len(b)==m['decisiones_proyectadas_solo_si_419']+len(c)==m['universo_fijo']==2346
 assert m['integrado_414']['cierre_acceso']['CERRADA_RUTA_O_GESTION_SIN_NUEVA_VIA_ACREDITADA']+m['integrado_414']['cierre_acceso']['CERRADA_RUTA_LITERAL_HTTP_TERMINAL_NUEVA']==365
 assert m['integrado_414']['cierre_acceso']['NO_CIERRE_ACCESO']==1149
 assert {r['clave']:(r['dictamen'],r['estado_integracion']) for r in d}=={'SRC-S-0234':('E2','INTEGRADO_414'),'W2408441917':('D','INTEGRADO_414'),'W3006834538':('I','SOLO_PROYECCION_CONDICIONADA_419')}
 if base:
  assert sha(base)==m['insumos_sha256']['cohorte_base_1552']
  q=rows(base);assert len(q)==len(a)
  for x,y in zip(a,q):
   assert x['clave']==y['clave'] and x['estado_base']==y['estado'] and x['motivo_base_registrado']==y['gestion'] and x['cierre_acceso_base']==y['cierre'] and x['estado_auditoria_base']==y['estado_auditoria']
 if p414:
  assert sha(p414)==m['insumos_sha256']['piloto_base_integrado_414'];rr=rows(p414)
  for x in d:
   if x['estado_integracion']!='INTEGRADO_414':continue
   y=rr[int(x['fila'])-2];assert y['id']==x['clave'] and x['dictamen'] in (y['etapa1'],y['etapa2'])
 if p419:
  # El candidato solo verifica que la propuesta existe, nunca que se integró.
  assert sha(p419)==m['insumos_sha256']['piloto_candidato_419'];rr=rows(p419)
  x=next(x for x in d if x['clave']=='W3006834538');y=rr[int(x['fila'])-2];assert y['id']==x['clave'] and y['etapa2']=='I'
 if respaldo:
  for n,h in m['respaldo_local_sha256'].items():assert sha(respaldo/n)==h
  assert a==rows(respaldo/'ledger-base-1552-reconciliado.csv') and b==rows(respaldo/'saldo-1550-414.csv') and c==rows(respaldo/'proyeccion-1549-SOLO-SI-419.csv') and e==rows(respaldo/'cambios-ruta-15.csv')
  assert d==[dictamen_projection(r) for r in rows(respaldo/'dictamenes-2-integrados-1-condicionado.csv')]
 return True
def main():
 p=argparse.ArgumentParser();p.add_argument('--base',type=Path);p.add_argument('--piloto414',type=Path);p.add_argument('--candidato419',type=Path);p.add_argument('--respaldo',type=Path);u=p.parse_args()
 for l in (D/'SHA256SUMS').read_text().splitlines():
  h,n=l.split('  ',1);assert sha(D/n)==h
 assert validar(rows(D/'ledger-base-1552-reconciliado.csv'),rows(D/'saldo-1550-414.csv'),rows(D/'proyeccion-1549-SOLO-SI-419.csv'),rows(D/'cambios-ruta-15.csv'),rows(D/'dictamenes-2-integrados-1-condicionado.csv'),json.loads((D/'balance.json').read_text()),u.base,u.piloto414,u.candidato419,u.respaldo)
 print('OK: 1552 base, 1550 corte #414, 1549 solo proyección #419; 15 gestiones distintas, 365 cierres literales acumulados.')
if __name__=='__main__':main()
