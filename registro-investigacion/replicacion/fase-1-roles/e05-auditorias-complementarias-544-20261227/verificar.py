from pathlib import Path
import csv,json,hashlib,re,collections,sys
D=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):return list(csv.DictReader(p.open()))
for line in (D/'SHA256SUMS').read_text().splitlines():
 h,n=line.split('  ',1);p=D/n
 assert p.is_file() and sha(p)==h
m=json.loads((D/'resumen.json').read_text())
a=rows(D/'proyeccion.csv');b=rows(D/'propuestas-condicionadas.csv')
groups=m['auditorias']
assert set(a[0])=={'clave','estado_previo','estado_conservado',*groups}
assert len(a)==len({r['clave'] for r in a})==544
assert all(re.fullmatch(r'(W\d+|SRC(?:-S)?-\d+)',r['clave']) and r['estado_previo']==r['estado_conservado']=='P' and all(r[g] in {'0','1'} for g in groups) for r in a)
counts={g:sum(int(r[g]) for r in a) for g in groups}
overlaps=[{'clave':r['clave'],'auditorias':[g for g in groups if r[g]=='1']} for r in a if sum(int(r[g]) for g in groups)>1]
assert all(any(r[g]=='1' for g in groups) for r in a)
assert counts==groups and sum(counts.values())==m['observaciones']==545
assert len(a)==m['identidades_unicas']==544
assert overlaps==m['solapamientos']==[{'clave':'SRC-S-1035','auditorias':['edicion_43','custodia_32']}]
assert m['estado_previo']==m['estado_conservado']=={'P':544}
assert b==[{'clave':'SRC-S-0234','estado_previo':'P','estado_conservado':'P','propuesta':'E2','estado_propuesta':'CONDICIONADA_NO_INTEGRADA'}]
assert next(r for r in a if r['clave']=='SRC-S-0234')['custodia_32']=='1'
assert m['propuestas_condicionadas']==len(b)==1
assert all(m[k]==0 for k in ('decisiones_integradas','cambios_piloto','cambios_catalogo','reconsultas'))
print('OK: 545 observaciones, 544 identidades P, 1 solapamiento y 1 propuesta E2 no integrada')
