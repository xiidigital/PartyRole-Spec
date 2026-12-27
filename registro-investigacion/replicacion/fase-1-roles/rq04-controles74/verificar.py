"""Desde cualquier directorio, pasar la raíz local del repositorio como argumento."""
import csv, hashlib, json, pathlib, sys
root = pathlib.Path(sys.argv[1])
here = pathlib.Path(__file__).resolve().parent
f = 'registro-investigacion/replicacion/fase-1-roles/'
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(encoding='utf8', newline='') as stream:
        return list(csv.DictReader(stream))
def require(x):
    if not x:
        raise ValueError('Control documental fallido')
m = json.loads((here/'manifest.json').read_text())
for p,h in m['insumos'].items():
    require(sha(root/p)==h)
for p,h in m['paquete'].items():
    require(sha(here/p)==h)
def table(pattern):
    return read(root/next(p for p in m['insumos'] if p.endswith(pattern)))
a,b=table('indice-rq-adenda60.csv'),table('delta-14.csv')
h=table('/claves.csv')
panel=table('/evidencia.csv')
hist={i['piloto'] for i in h}
shared={i['SRC'] for i in h}
old={i['fuente'] for i in panel}
def key(i):
    return i.get('identidad',i.get('W'))
def src(i):
    return i.get('fuente_catalogo',i.get('SRC'))
require((len(a),len(b),len(hist),len(old))==(60,14,218,15))
def screen(items):
    require(len(items)==len({key(i) for i in items})==74)
    require(not hist.intersection(key(i) for i in items))
    q=[i for i in items if 'RQ-04' in i['RQ_explicita'].split(';')]
    require(len(q)==66)
    q=[i for i in q if src(i) not in old]
    require(len(q)==62)
    q=[i for i in q if src(i) not in shared]
    require(len(q)==59)
    return {src(i):i for i in q}
pool=screen(a+b)
require(len(pool)==59)
for i in a+b:
    path,number=i.get('localizador_dictamen',i.get('ancla_piloto')).split(' · registro ')
    with (root/path).open(encoding='utf8',newline='') as stream:
        entry=list(csv.reader(stream))[int(number)-1]
    require(entry[2]==key(i) and entry[5]=='I' and entry[8])
anchors=read(here/'anclas.csv')
cases=read(here/'contraste.csv')
def verify(cases,anchors):
    require(len(cases)==len(anchors)==len({x['SRC'] for x in cases})==6)
    for c,t in zip(cases,anchors):
        s=c['SRC']
        require(s==t['SRC'] and s in pool)
        i=pool[s]
        ref=i.get('localizador_dictamen',i.get('ancla_piloto'))
        require([t['clave'],t['pasaje'],t['ancla'],t['huella_original']]==[key(i),i.get('localizador_textual_adjudicado',i.get('localizador')),ref,i['sha256_original_declarada']])
        p,n=ref.split(' · registro ')
        with (root/p).open(encoding='utf8',newline='') as stream:
            row=list(csv.reader(stream))[int(n)-1]
        require(row[2]==key(i) and row[5]=='I' and row[8])
        codes=' '.join(c[k].split()[0] for k in 'TOVDRG')
        require(codes==m['pruebas'][s])
verify(cases,anchors)
def reject(fn,*args):
    try:
        fn(*args)
    except ValueError:
        return
    raise RuntimeError('Mutación aceptada')
reject(screen,a+b[:-1]+a[:1])
reject(screen,[dict(a[0],identidad=next(iter(hist)))]+a[1:]+b)
reject(screen,[dict(a[0],RQ_explicita='RQ-03')]+a[1:]+b)
for s in ['SRC-0413','SRC-0200','SRC-0407']:
    reject(verify,[dict(cases[0],SRC=s)]+cases[1:],[dict(anchors[0],SRC=s)]+anchors[1:])
for k in ['D','R','G']:
    reject(verify,[dict(cases[0],**{k:'S'})]+cases[1:],anchors)
reject(verify,cases,[dict(anchors[0],ancla=anchors[1]['ancla'])]+anchors[1:])
for drop in ['ninguno']+[x['SRC'] for x in cases]+['juntos']:
    left=[x for x in cases if x['SRC']!=drop and drop!='juntos']
    print(drop,*(sum(x[k].startswith('S ') for x in left) for k in 'TOVDRG'))
print('10 negativos rechazados. Conteos por ficha, no por estudios independientes.')
