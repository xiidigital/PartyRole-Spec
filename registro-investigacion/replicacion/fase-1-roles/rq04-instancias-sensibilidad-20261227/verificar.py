"""Verifica el contraste congelado sin red ni dependencias externas."""
import argparse, csv, hashlib, io, subprocess, sys
from pathlib import Path

D = Path(__file__).resolve().parent
B = 'dee02c8e28339c46ee58934d43dc28b3d632a1a9'
N = '059b9adadd83736bbd2b179e86ba03e088183885'
E = 'registro-investigacion/replicacion/fase-1-roles/'
F = '08-vacios-investigacion/'
Q = 'registro-investigacion/propuesta-corte-parcial-131.md'
archivos = [Q, '00-proyecto/preguntas-investigacion.md', '01-protocolo-investigacion/protocolo-investigacion.md',
  '02-bibliografia/fuentes.csv', 'registro-investigacion/piloto.csv',
  '02-bibliografia/semillas.md', '02-bibliografia/complementos.md',
  F+'actualizacion-sintesis-198i-20261226.md', F+'f0001-contraste-3-propuestas-20261227.md',
  F+'f0001-spar-20261227/README.md', F+'f0001-tvc-20261227/README.md',
  E+'e05-ronda-externa-2-20261227/ledger-2.csv', E+'e05-ronda-externa-6-20261227/ledger-6.csv',
  'ref/pub/SRC-0416_pro-1.6.3.ttl', 'ref/pub/SRC-0417_pso-1.8.3.ttl', 'ref/pub/SRC-0418_tvc-1.1.1.ttl']
ids = '0001 0002 0003 0011 0013 0297 0406 0014 0262 0332 0413 0414 0416 0417 0418'.split()
claves = 'SRC-0001 SRC-0002 SRC-0003 W2098162728 W2166117557 SRC-S-1028 W2171156193 W3003503245 W1594773397 SRC-0332 W2042468128 W2128189640'.split()
lineas = [2,3,4,733,734,716,866,735,659,757,875,876]
familias = 'Steimann Masolo Toyoshima Steimann Qua PRO Odell Toyoshima Harkes Qua Ward Zhang PRO PRO PRO'.split()
paneles = 'AAAAAAAHHHMMCCC'
pruebas = 'TOVDRG'
def exigir(ok, mensaje):
    if not ok: raise ValueError(mensaje)
def sha(b):
    return hashlib.sha256(b).hexdigest()
def csvbytes(tabla):
    f=io.StringIO()
    csv.writer(f,lineterminator='\n').writerows(tabla)
    return f.getvalue().encode()
def leer(b):
    return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig'))))
def insumos(repo, propuesta=None):
    res=[['alias','commit','ruta','blob','sha256','bytes']]
    datos={}
    for i,n in enumerate(archivos):
        c=N if n==Q else B
        b=Path(propuesta).read_bytes() if n==Q and propuesta else subprocess.check_output(['git','-C',str(repo),'show',c+':'+n])
        h=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
        res.append([i,c,n,h,sha(b),len(b)])
        datos[i]=b
    return datos,csvbytes(res)
def verificar_filas(filas,datos):
    exigir([r['fuente'] for r in filas]==['SRC-'+k for k in ids], 'panel incompleto o duplicado')
    cat={r['id']:r for r in leer(datos[3])}
    pil=leer(datos[4])
    for i,r in enumerate(filas):
        k=r['fuente']
        exigir(k in cat and r['panel']==paneles[i] and r['familia']==familias[i], k+' clasificación')
        exigir(all(v and v.strip() for v in r.values()), k+' campo vacío')
        if i<12:
            p, = [row for row in pil if row['id']==claves[i]]
            exigir(claves[i] in datos[4].decode().splitlines()[lineas[i]-1],k+' línea física')
            exigir(p['id']==claves[i] and p['etapa2']=='I', k+' sin I')
        else:
            exigir('fuera' in cat[k]['status'].lower() and not any(p['id']==k for p in pil), k+' ajeno al piloto')
        for j in pruebas:
            estado,sep,razon=r[j].partition(' ')
            exigir(estado in ('S','L','ND','X') and sep and razon.strip(),k+' celda '+j)
            exigir((estado=='X')==(i>=13),k+' categoría')
            if j in 'DRG': exigir(estado!='S', k+' salto de interpretación')
    exigir(b'pro:withRole a owl:FunctionalProperty' in datos[13], 'funcionalidad con dirección incorrecta')
    exigir(b'pso:withStatus a owl:ObjectProperty' in datos[14], 'estado')
    exigir(b'owl:unionOf ( time:Instant time:Interval )' in datos[15], 'tiempo')
    for i in (13,14,15):
        exigir(b'owl:hasKey' not in datos[i] and b'owl:InverseFunctionalProperty' not in datos[i], 'revisar control de claves')
    for i in (10,11):
        x=leer(datos[11])[i-10]
        exigir(x['W']==claves[i] and x['SRC_condicional']==filas[i]['fuente'] and x['cotejo']=='DOBLE_COTEJO_RATIFICADO','ronda externa')
def resumir(filas):
    def grupo(x,unir=False):
        return 'Agentes' if unir and x['familia'] in ('Odell','Ward','Zhang') else x['familia']
    t=[['escenario','prueba','fichas_S','familias_S','fuentes_S','fuentes_L','fuentes_ND','fuentes_X','familias_con_S']]
    for s in ['A','AH','AM','AHM','AHMC','C','A_sin_0013','A_mas_0413','AHMC_agentes_juntos']:
        p=s.split('_')[0]
        rs=[r for r in filas if (r['panel'] in p and not (s=='A_sin_0013' and r['fuente']=='SRC-0013')) or (s=='A_mas_0413' and r['fuente']=='SRC-0413')]
        for j in pruebas:
            por=lambda e:[r for r in rs if r[j].split()[0]==e]
            fs=sorted(set(grupo(x,s.endswith('juntos')) for x in por('S')))
            t.append([s,j,len(por('S')),len(fs)]+[' '.join(r['fuente'][4:] for r in por(e)) or '-' for e in ('S','L','ND','X')]+[' '.join(fs) or '-'])
    out=[['panel','familia_retirada','fichas_restantes',*pruebas,'indice_local_0413','intervalo_explicito_0297_o_0416']]
    for p in ['A','AHM','AHMC','AHMC_agentes_juntos']:
        rs=[r for r in filas if r['panel'] in p.split('_')[0]]
        clave=lambda x:grupo(x,p.endswith('juntos'))
        for f in ['ninguna']+sorted(set(map(clave,rs))):
            quedan=[r for r in rs if clave(r)!=f]
            q={r['fuente'] for r in quedan}
            out.append([p,f,len(q)]+[len({clave(r) for r in quedan if r[j].startswith('S ')}) for j in pruebas]+[int('SRC-0413' in q),int(bool(q&{'SRC-0297','SRC-0416'}))])
    return csvbytes(t),csvbytes(out)
def interseccion(f):
    # Lecturas auxiliares de fragmentos ya codificados. No son una séptima celda.
    indice = {r["fuente"] for r in f if r["D"].startswith("L Índices distintos")}
    intervalo = {r["fuente"] for r in f if r["V"].startswith(("S Intervalo", "S Algún intervalo"))}
    exigir(indice=={"SRC-0413"} and intervalo=={"SRC-0297","SRC-0416"}, "anclas de índice e intervalo")
    exigir(not indice & intervalo, "revisar intersección")
    # Un único rol y un único portador por situación no dan unicidad inversa.
    # Proyección finita únicamente de las cuatro condiciones locales de PRO.
    for nombres in [(1,1),(1,2)]:
        relaciones = {(s,"a","r","c","t") for s in nombres}
        for s in set(nombres):
            destinos = [{x[j] for x in relaciones if x[0]==s} for j in range(1,5)]
            exigir([len(v) for v in destinos]==[1,1,1,1], "ejemplo local")
        exigir(len(relaciones)==len(set(nombres)), "situaciones")
def negativos(f,d):
    casos=[(0,'fuente','SRC-0418'),(5,'panel','C'),(13,'panel','A'),(7,'familia','Independiente'),(8,'localizador',''),(0,'excepcion',''),(12,'D','S Clave inferida'),(10,'R','S Fecha'),(6,'G','S Reactivación'),(13,'T','S Rol'),(14,'O','S Asignación'),(1,'V','S')]
    for i,k,v in casos:
        cambio=[r.copy() for r in f]
        cambio[i][k]=v
        try: verificar_filas(cambio,d)
        except ValueError: continue
        raise ValueError('negativo no detectado '+k)
    return len(casos)
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('repo')
    ap.add_argument('--propuesta', help='copia exacta de la propuesta de #429 cuando solo se dispone del Git de #428')
    a=ap.parse_args()
    archivos_paquete={'README.md','diseno.md','evidencia.csv','insumos.csv','sensibilidad.csv','retiros.csv','verificar.py'}
    sums=(D/'SHA256SUMS').read_text(encoding='utf-8').splitlines()
    exigir(sorted(x[66:] for x in sums)==sorted(archivos_paquete),'manifest')
    for x in sums: exigir(x[:64]==sha((D/x[66:]).read_bytes()),x[66:])
    d,m=insumos(a.repo,a.propuesta)
    exigir(m==(D/'insumos.csv').read_bytes(),'insumos')
    f=leer((D/'evidencia.csv').read_bytes())
    verificar_filas(f,d)
    interseccion(f)
    for n,b in zip(['sensibilidad.csv','retiros.csv'],resumir(f)):
        exigir((D/n).read_bytes()==b,n)
    print('OK | 12 I + 3 complementos | 90 celdas | 9 escenarios | 16 insumos |',negativos(f,d),'negativos')
if __name__=='__main__': main()
