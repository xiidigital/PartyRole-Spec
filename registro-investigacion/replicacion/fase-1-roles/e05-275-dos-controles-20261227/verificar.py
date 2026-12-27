"""Uso: python3 verificar.py /ruta/PartyRole-Spec [directorio_privado]"""
import csv, hashlib, io, subprocess, sys
from pathlib import Path
D = Path(__file__).resolve().parent
B = '2cd6d9028df7a36b2a54d8e70ca4bbabc625cb1c'
F = 'registro-investigacion/replicacion/fase-1-roles/'
A = F+'e05-gestiones-58-externas-20261227/'
M = F+'e05-metadatos-salientes-69-terminales-20261227/'
def sha(b):
    return hashlib.sha256(b).hexdigest()
def get(path):
    return subprocess.check_output(['git','-C',sys.argv[1],'show',B+':'+path]).decode('utf-8-sig')
def read(s):
    return list(csv.DictReader(io.StringIO(s)))
def one(rows,key,val):
    row, = [r for r in rows if r[key] == val]
    return row
def check(d):
    for line in (d/'SHA256SUMS').read_text().splitlines():
        h,path = line.split('  ')
        assert sha((d/path).read_bytes()) == h
assert __debug__, 'Requiere Python sin -O'
check(D)
a58 = read(get(A+'disposiciones-58.csv'))
prior = read(get(A+'prioridad-275.csv'))
meta = read(get(M+'cotejo.csv'))
aristas = read(get(F+'e05-salientes-231w-20261227/aristas.csv'))
cohorte = read(get(F+'e05-cruce-5757-adenda52-20261227/salida/cohorte.csv'))
pil = get('registro-investigacion/piloto.csv')
cat = get('02-bibliografia/fuentes.csv')
assert [len(a58),len(cohorte),len(read(pil)),len(read(cat))] == [58,2346,875,398]
reservas = [get(F+n) for n in ['e05-consulta63-proyeccion-20261227/ledger-63.csv','e05-reserva12-20261227/ledger-12.csv']]
reservas += [get(M+'reserva-70.txt')]
ledger = read((D/'ledger.csv').read_text())
assert len(ledger)==2 and {r['W'] for r in ledger}=={'W2137901434','W2054509941'}
for r in ledger:
    w,doi = r['W'],r['doi']
    a = one(a58,'W',w)
    m = one(meta,'W',w)
    p = one(prior,'W',w)
    assert doi == a['DOI'] == m['doi'] == p['DOI']
    assert m['estado']=='EXACTA' and m['cruce']=='SIN_CRUCE_LOCAL'
    assert p['seguimiento'].endswith('275#issuecomment-8110384578')
    assert p['estado']==a['estado']=='HTTP_TERMINAL' and a['http']==r['http_anterior']=='503'
    assert a['expediente_documental']==r['A58'] and a['custodia']=='SIN_ORIGINAL'
    c = one(read(get(a['criba_ruta'])),'W',w)
    assert c['estado']==r['estado_resumen'] and c['prioridad']=='A'
    assert a['huella_abstract']==(c.get('sha256_indice') or c['sha256_campo'])
    assert all(w not in s and doi not in s for s in reservas+[pil,cat])
    assert all(w not in x.values() and doi not in x.values() for x in cohorte)
    e = one(aristas,'destino',w)
    assert (e['identidad'],e['origen'],e['ordinal'])==(r['piloto_citante'],r['W_citante'],'74')
    cit = one(read(pil),'id',e['identidad'])
    assert cit['etapa2']=='I'
    autor = one(read(cat),'id',r['fuente_citante'])['authors']
    assert autor.split()[-1] in cit['motivo']+cit['motivo_etapa2'] or (autor=='Javed Ahmed' and 'RoleInTime' in cit['motivo_etapa2'])
    assert (r['peticiones_pdf'],r['control'],r['estado'],r['delta_fijo'])==('0','DETENIDA_TERMINOS_4.2','P_EXTERNA','0')
    if len(sys.argv)>2:
        d=Path(sys.argv[2])
        check(d)
        x=one(read((d/'objetivos.csv').read_text()),'W',w)
        assert doi==x['doi'] and sha(x['url'].encode())==r['sha256_url']
        hits=[v['senal'] for v in read((d/'historia.csv').read_text()) if v['W']==w]
        assert len(hits)==int(r['coincidencias_git']) and set(hits)=={'W','W|DOI'}
print('OK #424 | 2 P externas | 2 antecedentes 503 | 0 peticiones PDF | delta fijo 0')
