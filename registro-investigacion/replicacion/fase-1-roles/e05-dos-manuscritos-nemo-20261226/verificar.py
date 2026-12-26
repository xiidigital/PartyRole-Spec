#!/usr/bin/env python3
import argparse,csv,hashlib,io,json,subprocess
from pathlib import Path
from collections import Counter

BASE='9f26993317d4c7d71968e7defd5502d92a05c786'
EP=Path(__file__).resolve().parent
HIST='registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/'
P='registro-investigacion/piloto.csv'; C='02-bibliografia/fuentes.csv'
parser=argparse.ArgumentParser();parser.add_argument('--base',type=Path);parser.add_argument('--candidate',type=Path);parser.add_argument('--original-sales',type=Path);parser.add_argument('--original-qua',type=Path);args=parser.parse_args()
def prev(path):return (args.base/path).read_bytes() if args.base else subprocess.check_output(['git','show',f'{BASE}:{path}'])
def rows(b):return list(csv.DictReader(io.StringIO(b.decode('utf-8'),newline='')))
def blob(b):return hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
basep,basec=prev(P),prev(C)
assert blob(basep)=='6bce0f0ea6260aca02a59896deda0a10df5db472'
assert blob(basec)=='62ba6762474daf0672bb557071fdbe94aeaa3b24'
root=args.candidate or Path(subprocess.check_output(['git','rev-parse','--show-toplevel']).decode().strip())
newp=(root/P).read_bytes();newc=(root/C).read_bytes()
assert newp.startswith(basep) and newc.startswith(basec)
oldp,oldc,p,c=map(rows,[basep,basec,newp,newc]);assert (len(oldp),len(oldc),len(p),len(c))==(753,313,755,315)
assert len({x['id'] for x in p})==755 and len({x['id'] for x in c})==315
assert p[-2:]==rows((EP/'pilot-addendum.csv').read_bytes()) and c[-2:]==rows((EP/'catalog-addendum.csv').read_bytes())
assert [(r['id'],r['etapa1'],r['etapa2']) for r in p[-2:]]==[('W2749216932','P','I'),('SRC-0332','P','I')]
assert [(r['id'],r['doi']) for r in c[-2:]]==[('SRC-0331','10.1007/978-3-319-66917-5_3'),('SRC-0332','')]
assert sum(r['etapa2']=='I' for r in oldp)==218 and sum(r['etapa2']=='I' for r in p)==220
h=prev(HIST+'inventario-pd-1969.csv');f=prev(HIST+'piloto-base-379-snapshot.csv')
assert blob(h)=='f281d75879a8c94e7334468c3f952f7e4f6a0953' and blob(f)=='4b1f4e06e9bf4c76b010d68db78035dd2f310d50'
hr,fr=rows(h),rows(f);assert (len(hr),len(fr))==(1969,379)
key={r['id_openalex'].strip() or ('doi:'+r['doi'].strip().lower()) for r in hr};fk={r['id'] for r in fr};assert len(key|fk)==2346
assert [r['identidad'] for r in hr if r['id_openalex']=='W2749216932']==['W2749216932']
assert 'SRC-0332' not in key|fk and b'10.1007/11738817_9' not in h+f and b'Counting Problem' not in h+f
assert b'W2749216932' not in basep+basec and b'10.1007/11738817_9' not in basep+basec
for rel in ['STATUS.md','incidencias/indice.md','registro-investigacion/bitacora-sesiones.md']:assert (root/rel).read_bytes().startswith(prev(rel))
loc=rows((EP/'salientes-localizadores.csv').read_bytes());assert len(loc)==59
for origin,n,counts in [('W2749216932',25,{'13':12,'14':13}),('SRC-0332',34,{'17':13,'18':21})]:
 rs=[x for x in loc if x['origen']==origin];assert [int(x['ordinal']) for x in rs]==list(range(1,n+1)) and dict(Counter(x['pagina_pdf_inicio'] for x in rs))==counts
m=json.loads((EP/'fuentes-textuales.json').read_text());assert [x['cohorte_fija'] for x in m]==[True,False]
for src,doc in zip([args.original_sales,args.original_qua],m):
 if src:
  data=src.read_bytes();assert len(data)==doc['bytes'] and hashlib.sha256(data).hexdigest()==doc['sha256']
print('OK: 753+2 piloto, 313+2 catálogo, 218+2 I globales; una clave histórica nueva; 59 localizadores sin decisiones nuevas.')
