#!/usr/bin/env python3
import argparse,csv,hashlib,json,pathlib,re,subprocess,collections,unicodedata
R=pathlib.Path(__file__).resolve().parent
A=argparse.ArgumentParser()
A.add_argument('raiz',type=pathlib.Path,help='Raíz del repositorio en el corte anclado')
A.add_argument('--salida',type=pathlib.Path,default=R)
a=A.parse_args()
base=a.raiz
out=a.salida; out.mkdir(parents=True,exist_ok=True)
manifest=json.loads((R/'fuentes.json').read_text())
records=[]; textos={}
def norm(t):
    t=unicodedata.normalize('NFKD',t.lower())
    t=''.join(c for c in t if not unicodedata.combining(c))
    t=re.sub(r'(?<=\w)-\s+(?=\w)','',t)
    return re.sub(r'[^a-z0-9]+','',t)
for m in manifest:
    pdf=base/m['ruta']; data=pdf.read_bytes()
    assert hashlib.sha256(data).hexdigest()==m['sha256']
    assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==m['blob']
    txt=subprocess.check_output(['pdftotext',m['modo'],str(pdf),'-']).decode()
    assert txt.count('\f')==m['paginas']
    txt=txt.replace('\f','\f\n')
    if not m['n']:
        assert not re.search(r'^\s*(?:\d+\. )?References\s*$',txt,re.M)
        continue
    heading=re.search(m['cabecera'],txt,re.M); assert heading,m['id']
    tail=txt[heading.end():]
    if m['id']=='SRC-S-1015': tail=tail.split('Online Content',1)[0]
    if m['id']=='W4360845889': tail=tail.split('Disclaimer/Publisher',1)[0]
    if m['modo']=='-layout':
        matches=list(re.finditer(r'^([A-Z][^\n]*?\(\d{4}\)\.)',tail,re.M))
    else:
        pat=r'^[ \t]*\[(\d{1,2})\][ \t]+' if m['etiqueta']=='corchetes' else r'^[ \t]*(\d{1,2})\.[ \t]+'
        matches=list(re.finditer(pat,tail,re.M))
        assert [int(x.group(1)) for x in matches]==list(range(1,m['n']+1)),m['id']
    assert len(matches)==m['n'],(m['id'],len(matches))
    for j,match in enumerate(matches,1):
        pg=1+txt[:heading.end()].count('\f')+tail[:match.start()].count('\f')
        ref=tail[match.start():matches[j].start() if j<len(matches) else len(tail)]
        # DOI partido: recuperar solo separaciones dentro de un identificador, no inventar guiones bajos.
        joined=re.sub(r'(10\.\d{4,9}/)\s+',r'\1',ref)
        joined=re.sub(r'(?<=-)\s+(?=[A-Za-z0-9])','',joined)
        ds=sorted({x.lower().rstrip('.,;') for x in re.findall(r'10\.\d{4,9}/[-._;()/:A-Z0-9]+',joined,re.I)})
        label=match.group(1) if m['modo']=='-layout' else str(j)
        records.append(dict(identidad_I=m['id'],ordinal=j,pagina_pdf=pg,etiqueta=label,doi_literales=';'.join(ds)))
        textos[(m['id'],j)]=ref
assert len(records)==sum(m['n'] for m in manifest)==225
assert len(set((x['identidad_I'],x['ordinal']) for x in records))==225
# Cotejos positivos verificables contra exactamente dos semillas y el artículo de 2022 citado por la extensión.
checks=[('W3204449497',2,'SRC-0001','on the representation of roles in object oriented and conceptual modelling'),
        ('W3204449497',8,'SRC-0002','social roles and their descriptions'),
        ('W4360845889',11,'W4285794235','rv4jaca runtime verification for multi agent systems'),
        ('W3204449497',50,'W1577370705','a foundational ontology of organizations and roles')]
for orig,ord_,target,title in checks:
    assert norm(title) in norm(textos[(orig,ord_)]),(orig,ord_)
# negativos: posición vecina, distinta obra. No inferir elegibilidad ni autoría solo por coincidencia.
assert norm(checks[0][3]) not in norm(textos[('W3204449497',1)])
assert norm(checks[2][3]) not in norm(textos[('W4360845889',10)])
assert norm(checks[3][3]) not in norm(textos[('W3204449497',49)])
def dump(path,rows):
    with path.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
dump(out/'enumeracion-225.csv',records)
dump(out/'controles-titulo.csv',[dict(origen_I=i,ordinal=n,destino_I=k,titulo_control=t,alcance='Coincidencia en bibliografía; no cita del cuerpo ni nueva inclusión') for i,n,k,t in checks])

# Un PDF de versión distinta del OWL incluido permite únicamente un censo de la bibliografía acompañante.
censo_path=base/'registro-investigacion/replicacion/fase-1-roles/salientes-198-conciliado-20261226/censo-198-salientes-conciliado.csv'
raw=censo_path.read_bytes()
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
assert blob(raw)=='654ed9ecabbbddffe4f3e850dc7a596609994ee1'
with censo_path.open(encoding='utf-8',newline='') as f:censo=list(csv.DictReader(f))
assert len(censo)==198 and len({r['identidad_I'] for r in censo})==198
byid={r['identidad_I']:r for r in censo}
delta=[]
for m in manifest:
    k=m['id']; prior=byid[k]['estado_cotejo']
    assert prior in ('PARCIAL','SIN_EVIDENCIA_ENUMERADA') and int(byid[k]['entradas_enumeradas_adenda'])==0
    if k=='W2261790196':
        state=prior; limit='Extracto de 8 páginas sin sección bibliográfica; no equivale al volumen completo y no acredita cero referencias.'
    elif k=='SRC-S-1015':
        state='PARCIAL'; limit='11 referencias del PDF descriptivo v1-001, distinto del artefacto formal OWL v1-002 incluido; no transferir recuentos, ni declarar bibliografía completa de la evidencia formal.'
    else:
        state='ENUMERADA'; limit='Bibliografía enumerada de la manifestación cotejada; no prueba citas en cuerpo, elegibilidad ni independencia de versiones.'
    delta.append(dict(identidad_I=k,estado_previo=prior,estado_posterior=state,entradas_adenda=m['n'],limite=limit))
    byid[k]['estado_cotejo']=state
dump(out/'delta-censo.csv',delta)
counts=collections.Counter(r['estado_cotejo'] for r in censo)
assert counts=={'ENUMERADA_PREVIA':15,'ENUMERADA':48,'PARCIAL':24,'NOTAS_SIN_BIBLIOGRAFIA':1,'SIN_EVIDENCIA_ENUMERADA':110},counts
summary=dict(base='463abde40ae59ced9783a63aaa9aab182c54e7c1',I_corte=198,bibliografias_completas_previas=58,bibliografias_completas_posteriores=63,parciales=24,solo_notas=1,sin_evidencia_enumerada=110,entradas_previas=3102,entradas_adenda=225,entradas_completas_adicionales=214,entradas_acotadas_adicionales=11,entradas_completas_acumuladas=3202,entradas_acotadas_acumuladas=125,entradas_totales=3327,nuevas_decisiones=0,nuevas_consultas_bibliograficas=0)
(out/'resumen.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False)+'\n')
# Cotejo exacto de DOI contra inventario histórico congelado; no implica selección ni edición equivalente.
inv_path=base/'registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv'
assert blob(inv_path.read_bytes())=='f281d75879a8c94e7334468c3f952f7e4f6a0953'
with inv_path.open(encoding='utf-8',newline='') as f:inv=list(csv.DictReader(f))
assert len(inv)==1969
bydoi=collections.defaultdict(list)
for v in inv:
    if v['doi']:bydoi[v['doi'].strip().lower()].append(v)
hits=[]
for row in records:
    for d in row['doi_literales'].split(';'):
        for x in bydoi.get(d,[]):
            hits.append(dict(origen_I=row['identidad_I'],ordinal=row['ordinal'],doi=d,identidad_candidata=x['identidad'],titulo_inventario=x['titulo'],decision_en_inventario=x['decision_actual'],limite='DOI literal exacto; confirmar manifestación y decisión vigente antes de adjudicar.'))
assert len(hits)==4
dump(out/'doi-inventario.csv',hits)
extra=[
 ('W3204449497',12,'SRC-0014','Three Facets of Roles in Foundational Ontologies','Mismo autor y actas CEUR 2205 (2018); candidato de recuperación dirigido, no equivalencia con 2019/2021.'),
 ('W3204449497',15,'SRC-0145','Artefacts and Roles: Modelling Strategies in a Multiplicative Ontology','Vieu, Borgo y Masolo; FOIS 2008 pp. 121–134; contraste dirigido previo, no nueva lectura.'),
 ('W3204449497',35,'SRC-0144','Families of roles: A new theory of occurrent-dependent roles','Mizoguchi, Galton, Kitamura y Kozaki; Applied Ontology 10(3-4), 367–399 (2015); acceso previo pendiente.'),
 ('W4386998813',44,'SRC-S-0933','Agent aware organizational design (doctoral consortium)','Sleight 2014; referencia imprime DOI 10.5555/2615731.2616153; cotejo de identidad pendiente.'),
]
for i,n,k,t,lim in extra: assert norm(t) in norm(textos[(i,n)])
dump(out/'seguimiento-titulos.csv',[dict(origen_I=i,ordinal=n,clave_candidata=k,titulo=t,limite=lim) for i,n,k,t,lim in extra])
# Contraejemplos de coincidencia de subcadena: monografía frente a revisión; editorial y taller frente a volumen de reimpresión.
assert norm('Programming multi-agent systems') in norm(textos[('W4285794235',13)])
assert norm('in AgentSpeak using Jason') in norm(textos[('W4285794235',13)])
assert norm('Agents and Robots for Reliable Engineered Autonomy') in norm(textos[('W4360845889',3)])
assert norm('A Perspective from the Organisers of AREA 2020') in norm(textos[('W4360845889',3)])
