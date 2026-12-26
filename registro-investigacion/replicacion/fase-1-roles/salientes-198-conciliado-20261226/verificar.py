#!/usr/bin/env python3
from pathlib import Path
import argparse,csv,json,collections,hashlib,subprocess,tempfile
from corregir_w441 import enumerar
ROOT=Path(__file__).resolve().parent
def rows(fn,separator=','):
    with (ROOT/fn).open(newline='',encoding='utf-8') as f:return list(csv.DictReader(f,delimiter=separator))
def need(c,msg):
    if not c: raise ValueError(msg)
def validate(c,d,t):
    need(len(c)==198 and len({x['identidad_I'] for x in c})==198,'198 I distintas')
    states=collections.Counter(x['estado_cotejo'] for x in c)
    need(states=={'ENUMERADA_PREVIA':15,'ENUMERADA':43,'PARCIAL':24,'NOTAS_SIN_BIBLIOGRAFIA':1,'SIN_EVIDENCIA_ENUMERADA':115},'estados')
    need(sum(int(x['entradas_enumeradas_adenda']) for x in c)==2524,'2524 entradas')
    need(sum(int(x['entradas_previas_completas']) for x in c)==646,'646 previas')
    need(sum(int(x['entradas_enumeradas_adenda']) for x in c if x['estado_cotejo']=='ENUMERADA_PREVIA')==68,'68 ya enumeradas')
    need(sum(int(x['entradas_enumeradas_adenda']) for x in c if x['estado_cotejo']=='PARCIAL')==114,'114 alcance limitado')
    need(sum(int(x['notas_no_referencias']) for x in c)==61,'61 notas no referencias')
    ids={x['identidad_I']:int(x['entradas_enumeradas_adenda']) for x in c}
    do={(x['origen_I'],int(x['ordinal'])) for x in d}
    ti={(x['origen_I'],int(x['ordinal'])) for x in t}
    need(len(d)==len(do)==23 and len(t)==len(ti)==44 and not do&ti,'23 DOI, 44 título, sin doble procedencia')
    need(all(x in ids and 1<=n<=ids[x] for x,n in do|ti),'localizadores compatibles')
    need(collections.Counter(x['decision'] for x in t)=={'CANDIDATA':22,'I_PREVIA':14,'DESCARTAR_ENLACE':8},'8 enlaces falsos excluidos')
    targets={k for row in d for k in row['I_candidatas_por_clave_o_alias'].split('; ') if k} | {x['I_previa'] for x in t if x['I_previa']}
    need(targets<=set(ids) and len(targets)==14 and sum(bool(x['I_candidatas_por_clave_o_alias']) for x in d)+sum(bool(x['I_previa']) for x in t)==22,'22 coincidencias, 14 I actuales')
    return ids
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--raiz',type=Path);args=ap.parse_args()
    c=rows('censo-198-salientes-conciliado.csv');d=rows('coincidencias-doi-conciliadas.csv');t=rows('titulos-control.tsv','\t');ids=validate(c,d,t)
    for kind in ['dup','suma','candidato','ordinal']:
        cc=[dict(x) for x in c];dd=[dict(x) for x in d];tt=[dict(x) for x in t]
        if kind=='dup':cc[1]['identidad_I']=cc[0]['identidad_I']
        elif kind=='suma':next(x for x in cc if x['estado_cotejo']=='ENUMERADA')['entradas_enumeradas_adenda']='9999'
        elif kind=='candidato':next(x for x in tt if x['decision']=='DESCARTAR_ENLACE')['decision']='CANDIDATA'
        else:dd[0]['ordinal']='0'
        try:validate(cc,dd,tt)
        except ValueError:pass
        else:raise ValueError('negativo no detectado: '+kind)
    prev=rows('cotejo-14-obras-207.csv')
    need(len(prev)==14 and len({x['obra_207'] for x in prev})==14 and sum(len(x['menciones_207'].split('; ')) for x in prev)==15,'#207: 14 obras 15 menciones')
    need(all(x['origen_I'] in ids and 1<=int(x['ordinal_bibliografia'])<=ids[x['origen_I']] for x in prev),'#207 localizadores')
    follow=rows('seguimiento-37-apariciones.csv')
    need(len(follow)==37 and len({(x['origen_I'],x['ordinal']) for x in follow})==37,'37 apariciones no I, sin suma científica')
    lab=rows('w441-etiquetas-79.csv')
    need(len(lab)==len({x['etiqueta_impresa'] for x in lab})==79,'79 etiquetas')
    need({'ACD+21a','ACD+21b','Cas23a','Cas23b'}<={x['etiqueta_impresa'] for x in lab},'4 sufijos')
    mani=json.loads((ROOT/'manifest-publicos-10.json').read_text())
    need(len(mani['sources'])==10 and sum(x['entries'] for x in mani['sources'])==423,'423 filas de diez bibliografías públicas')
    if args.raiz:
        def git_read(path):
            return subprocess.check_output(['git','-C',str(args.raiz),'show',f"{mani['base']}:{path}"])
        p=list(csv.DictReader(git_read('registro-investigacion/piloto.csv').decode('utf-8-sig').splitlines(keepends=True)))
        need({x['id'] for x in p if x['etapa2']=='I'}==set(ids),'piloto congelado coincide')
        with tempfile.TemporaryDirectory() as td:
            for x in mani['sources']:
                raw=git_read(x['file'])
                need(len(raw)==x['bytes'] and hashlib.sha256(raw).hexdigest()==x['sha256'],'manifestación pública '+x['source_work_id'])
                if x['source_work_id']=='W4414847913':
                    f=Path(td)/'w441.pdf';f.write_bytes(raw)
                    result=enumerar(f)
                    need([(str(x['ordinal']),str(x['pagina_pdf_inicio']),x['etiqueta_impresa']) for x in result]==[(x['ordinal'],x['pagina_pdf_inicio'],x['etiqueta_impresa']) for x in lab],'79 etiquetas reproducidas')
        print('10 PDF públicos: hashes; W441: 79 etiquetas reproducidas; alcance privado no recertificado')
    else: print('Censo, límites y 4 negativos comprobados; contraste Git pendiente')
if __name__=='__main__':main()
