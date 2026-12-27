#!/usr/bin/env python3
"""Verificación estructural; no reproduce la lectura científica."""
import argparse,csv,hashlib,io,json,pathlib,collections
p=argparse.ArgumentParser(); p.add_argument('--base',required=True,type=pathlib.Path); p.add_argument('--inventario',type=pathlib.Path); p.add_argument('--saldo',type=pathlib.Path); p.add_argument('--candidate',type=pathlib.Path,help='raíz del árbol candidato; predeterminado: árbol donde reside el expediente'); p.add_argument('--combined',action='store_true',help='permite otras adendas sin validarlas científicamente'); a=p.parse_args()
here=pathlib.Path(__file__).resolve().parent
m=json.loads((here/'manifest.json').read_text())
def sha(b):return hashlib.sha256(b).hexdigest()
def rows(b):return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig'))))
for line in (here/'SHA256SUMS').read_text().splitlines():
 h,n=line.split('  ',1);assert sha((here/n).read_bytes())==h,n
b=(a.base/m['fuentes']['piloto_base']['path']).read_bytes();c=(a.base/m['fuentes']['catalogo_base']['path']).read_bytes()
assert sha(b)==m['fuentes']['piloto_base']['sha256']
assert sha(c)==m['fuentes']['catalogo_base']['sha256']
ad=(here/'pilot-addendum.csv').read_bytes(); d=rows(ad); assert len(d)==1
r=d[0]; assert (r['id'],r['etapa1'],r['etapa2'])==('SRC-S-0234','P','E2')
assert not r['duplicado_de'] and not r['pendiente']
base=rows(b);assert len(base)==869 and len(set(x['id'] for x in base))==869
assert not any(x['id'] in ('SRC-S-0234','W1881873629','10.5565/rev/papers/v34n0.1560') for x in base)
assert len(rows(c))==394
new=b+ad.split(b'\n',1)[1];assert sha(new)==m['piloto_propuesto_sha256']
nr=rows(new); assert len(nr)==870 and nr[:-1]==base and nr[-1]==r
for k,n in [('I',289),('E2',30)]: assert sum(x['etapa2']==k for x in nr)==n
candidate_root=a.candidate if a.candidate else here.parents[3]
candidate=(candidate_root/m['fuentes']['piloto_base']['path']).read_bytes()
if a.combined:
 assert candidate.startswith(b),'precedente modificado'
 cr=rows(candidate); assert cr[:len(base)]==base,'filas precedentes alteradas'
 assert all(x['id'] and None not in x and None not in x.values() for x in cr),'fila inválida'
 assert len({x['id'] for x in cr})==len(cr),'identidades duplicadas'
 assert sum(x==r for x in cr[len(base):])==1,'adenda E2 ausente o modificada'
 assert len(cr)>=870
else:
 assert candidate==new,'usar --combined explícitamente si hay otras adendas'
candidate_catalog=candidate_root/m['fuentes']['catalogo_base']['path']
if candidate_catalog.exists(): assert candidate_catalog.read_bytes()==c,'catálogo modificado'
assert m['definitivas']==[794,795] and m['saldo_P_A']==[1552,1551] and all(x+y==2346 for x,y in zip(m['definitivas'],m['saldo_P_A']))
if a.inventario:
 raw=a.inventario.read_bytes();assert sha(raw)==m['fuentes']['inventario_historico']['sha256']; q=[x for x in rows(raw) if x['identidad']=='SRC-S-0234'];assert len(q)==1 and q[0]['id_grupo']=='SRC-S-0234' and q[0]['id_openalex']=='' and q[0]['doi']=='10.5565/rev/papers/v34n0.1560'
if a.saldo:
 raw=a.saldo.read_bytes();assert sha(raw)==m['fuentes']['auditoria_saldo_historica']['sha256']; rr=rows(raw);assert len(rr)==1552 and collections.Counter(x['estado'] for x in rr)=={'P':1541,'A':11}; q=[x for x in rr if x['clave']=='SRC-S-0234'];assert len(q)==1 and q[0]['estado']=='P' and q[0]['W_indice']=='W1881873629'
print('OK: proyección individual 870 filas, I289, E2=30, catálogo base 394, 795/2346 y 1551 P/A; modo '+('combinado, candidato '+str(len(cr))+' filas (otras adendas sin dictamen de este verificador)' if a.combined else 'individual')+'. Sin publicación.')
