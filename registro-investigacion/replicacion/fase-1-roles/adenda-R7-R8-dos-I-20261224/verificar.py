#!/usr/bin/env python3
"""Verifica dos propuestas comparativas R7/R8 y tres cotejos R8 históricos, sin red."""
import argparse,csv,io,json,hashlib,pathlib,subprocess,copy,re,unicodedata
from html.parser import HTMLParser
BASE='21436fa3d0fd04476c355462960cebe47a78a111'
PILOT='registro-investigacion/piloto.csv'
SOURCES='02-bibliografia/fuentes.csv'
INV='registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv'
M40='registro-investigacion/replicacion/fase-1-roles/cotejo-R7-40-20261224/matriz-parte1.json'
OLD='registro-investigacion/replicacion/fase-1-roles/ronda-entrantes-dirigida-40W-20261224/raw/G1/W2130863642-p1.json'
CROSS='registro-investigacion/replicacion/fase-1-roles/adenda-recibos-r7-completa-20261224/cruce-candidatos-R7.json'
R8='registro-investigacion/replicacion/fase-1-roles/adenda-recibos-r7-dos-I-20261224/'
ANCHORS={INV:'f281d75879a8c94e7334468c3f952f7e4f6a0953',M40:'f8b6509cb21a487b4ed51d6ba0a7777c26385cb7',OLD:'d2115c357d062f0d1215ddfb87b17ada4e4ec11f',CROSS:'4707c32197148985a9252ef395f3ecd983a84eb9',R8+'aristas-nuevas.json':'b915dff3454ab519a19f6db0ee886114b1516681',R8+'raw/W4415532933-p001.json':'43e0a577ee67d0a780c7967239d8a0896b01fa16',R8+'raw/W3154360074-p001.json':'63601d5fa1ad9082cb3bfe6c79aa4fb19fceedea'}
CANDIDATES=[('W7152552949','10.48550/arxiv.2604.07204','SRC-0229'),('W7225742120','10.55845/stpq9549','SRC-0230')]
DERIVED={'W7152552949':('9ee4c8abd705723902d23d7faf56c918a3a4b9949f8de507a81494504a52948e',6087,['p11','p12']),'W7225742120':('dda2d3c8af06c8dd5b28903bcf3e3552096acaba7f9b12d5e5efcf903ac79a1e',17103,['p2','p3','p4-context','p4-refs','p5-refs'])}
def req(x,msg):
    if not x:raise ValueError(msg)
def sha(b):return hashlib.sha256(b).hexdigest()
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def j(b):return json.loads(b)
def csvrows(b):return list(csv.reader(io.StringIO(b.decode('utf-8'),newline='')))
def doi(s):return (s or '').casefold().removeprefix('https://doi.org/').removeprefix('http://doi.org/')
def author(s):return unicodedata.normalize('NFC',s).replace('‐','-').replace('‑','-').casefold()
def privacy(x):
    if isinstance(x,dict):
        for k,v in x.items():
            req(k not in {'abstract','abstract_inverted_index','private_file','private_path','source_pdf_sha256','index_hash_private','api_key'},'campo privado')
            privacy(v)
    elif isinstance(x,list):
        for v in x:privacy(v)
    elif isinstance(x,str):
        req(not re.search(r'/work' r'space/|/agent_' r'notes/|api_' r'key=|Bearer\s+\S+',x,re.I),'ruta privada o secreto')
class Academic(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True);self.cur=None;self.active=None;self.blocks={};self.bad=[];self.refs=[];self.text=[]
    def handle_starttag(self,t,attrs):
        a=dict(attrs)
        if t in ('img','script','iframe','object','embed','link','video','audio','source','form','base'):self.bad.append(t)
        if any(k.startswith('on') for k in a):self.bad.append('evento')
        if (t=='h2' or t=='section') and a.get('id'):self.cur=a['id']
        if t=='pre':self.active=[]
        if t=='li':self.refs.append(a.get('value'))
    def handle_data(self,s):
        self.text.append(s)
        if self.active is not None:self.active.append(s)
    def handle_endtag(self,t):
        if t=='pre' and self.active is not None:
            self.blocks.setdefault(self.cur,[]).append(''.join(self.active));self.active=None
def check_copy(read,r):
    b=read(r['path']);h,n,ids=DERIVED[r['w']]
    req((sha(b),len(b))==(h,n) and (r['sha'],r['bytes'])==(h,n),'derivado exacto')
    x=Academic();txt=b.decode();x.feed(txt);text=' '.join(x.text)
    req(not x.bad and not re.search(r'[\w.%+-]+@[\w.-]+\.[A-Z]{2,}|/work' r'space/|/agent_' r'notes/',text,re.I),'sin recursos activos/contactos')
    req(r['title'] in text and r['doi'].casefold() in text.casefold() and 'creativecommons.org/licenses/by/4.0/' in txt and r['licence']=='CC BY 4.0','atribución y DOI/licencia')
    req([z['id'] for z in r['anchors']]==ids,'anclas exactas')
    for z in r['anchors']:
        a=x.blocks.get(z['id'],[]);req(len(a)==1 and sha(a[0].encode())==z['sha'],'pasaje anclado')
    if r['w']=='W7152552949':
        req(x.refs==['3','21','22','24','25'] and 'figura 1' in text.lower() and 'omit' in text.lower() and 'arXiv:2604.07204v1' in text,'omisión explícita y versión v1')
        req('we highlight responsiveness' in x.blocks['p12'][0] and 'we also consider that obligations are created' in x.blocks['p12'][0].lower(),'prosa propia suficiente')
        req(r['license_evidence']['http']==200 and r['license_evidence']['official_url']=='https://arxiv.org/abs/2604.07204v1' and 'v1 única' in r['license_evidence']['submission_version'],'recibo oficial v1')
    else:
        a=x.blocks['p3'][0]
        req('Table 1. Relational compatibility and presumptive design responses' in a and 'Source: Eitan and Bukchin-Peles, 2026.' in a,'Tabla 1 textual propia')
        req('perspectiva' in text.lower() and ('empíric' in text.lower()) and r['license_evidence']['http']==200,'límites de perspectiva y licencia')
    f=read('02-bibliografia/'+r['src']+'.md').decode()
    req(r['path'] in f and r['sha'] in f and r['doi'].casefold() in f.casefold() and 'CC BY 4.0' in f,'ficha enlazada')
def verify(read,read_base,m,a):
    privacy(m);privacy(a)
    req(a['base']==BASE and m['cutoff']=='2026-12-12','base/corte')
    req({x['path']:x['blob'] for x in a['anchors']}==ANCHORS,'anclas originales')
    for p,h in ANCHORS.items():req(blob(read(p))==h,'blob histórico '+p)
    bp,bs=read_base(PILOT),read_base(SOURCES);p,s=read(PILOT),read(SOURCES)
    req(blob(bp)==a['base_pilot']=='bbf050474ea2fa0aa7abb9629c36f5fab110a193' and blob(bs)==a['base_sources']=='a8d7d232e373b12fb55703135096e7df351c3971','CSV base')
    req(p.startswith(bp) and s.startswith(bs),'prefijos')
    req(blob(p)==a['candidate_pilot'] and blob(s)==a['candidate_sources'],'blobs candidatos')
    for path,b,c in ((PILOT,bp,p),(SOURCES,bs,s)):
        z=a['csv_bytes'][path];req(z['base_bytes']==len(b) and z['candidate_bytes']==len(c) and z['candidate_blob']==blob(c),'bytes CSV')
    po,so=csvrows(bp),csvrows(bs);pn,sn=csvrows(p),csvrows(s)
    req(len(po)==571 and len(so)==216 and len(pn)==573 and len(sn)==218 and pn[:-2]==po and sn[:-2]==so,'dos filas añadidas')
    req(pn[-2:]==a['pilot_rows'] and sn[-2:]==a['source_rows'],'filas exactas')
    req([(x['w'],doi(x['doi']),x['src']) for x in a['records']]==CANDIDATES,'identidades exactas')
    req([r[2] for r in pn[-2:]]==[x[0] for x in CANDIDATES] and all(r[3]=='P' and r[5]=='I' for r in pn[-2:]) and [r[0] for r in sn[-2:]]==[x[2] for x in CANDIDATES],'dos I y dos SRC')
    req(len({x[2] for x in pn[1:]})==572 and len({x[0] for x in sn[1:]})==217,'no IDs duplicados')
    inv=read(INV);req(len(csvrows(inv))==1970,'inventario 1969')
    for r in a['records']:
        for b in (bp,bs,inv):
            text=b.decode().casefold();req(not any(x.casefold() in text for x in (r['w'],r['doi'],r['title'])),'sin match W/DOI/título')
        req(r['src'] not in bs.decode(),'SRC libre')
        check_copy(read,r)
    historical=j(read(M40))['rows'];w=[x for x in historical if x['w']==CANDIDATES[0][0]]
    req(len(w)==1 and w[0]['position']==3 and w[0]['estado_cientifico']=='P_NO_ADJUDICADO' and w[0]['gestion_texto']=='TEXTO_INTEGRO_PRIVADO_P_DOCUMENTAL','P documental #281 intacta')
    raw=j(read(OLD))['results'][7];req((raw.get('id') or raw.get('citing_openalex_id')).rsplit('/',1)[-1]==CANDIDATES[0][0] and doi(raw['doi'])==CANDIDATES[0][1],'origen W715')
    c=[r for r in j(read(CROSS))['rows'] if r['w']==CANDIDATES[0][0]];req(len(c)==1 and not c[0]['known_exact'],'cruce W715')
    ar=j(read(R8+'aristas-nuevas.json'))['rows'];rs=m['rows']
    req([r['w'] for r in rs]==['W7225742120','W4415533913','W4413900575'],'alcance tres cotejos')
    req(all(r['formal_status']=='P_PROVISIONAL' and r['previous_status']=='P_PROVISIONAL' and r['historical_2346_member'] is False and r['primary']['text_access_closed'] is False for r in rs),'P históricos/cierres')
    for r in rs:
        o=r['origin'];raw=j(read(R8+o['raw']));req(sha(read(R8+o['raw']))==o['raw_sha256'] and raw['terminal'] and raw['http_status']==200,'raw propio')
        z=raw['results'][o['ordinal']-1]
        req((z['citing_openalex_id'],doi(z['doi']),z['title'],z['publication_year'])==(r['w'],doi(r['doi']),r['title'],r['year']),'identidad de ordinal')
        req([author(x) for x in z['authors']]==[author(x) for x in r['authors']],'autoría normalizada')
        req([o['seed'],r['w'],doi(r['doi']),r['year'],r['title'],o['page'],o['ordinal'],o['series'],'P_PROVISIONAL',False,False] in ar,'arista exacta')
        req(r['singleton']['http']==200 and r['singleton']['abstract_index_contiguous'] and r['publication_date']<=m['cutoff'],'cotejo reportado')
    req(rs[0]['proposed_status']=='I_PARCIAL_COMPARATIVA_PROPUESTA' and all(r['proposed_status']=='P_NO_ADJUDICADO' and r['primary']['http']==403 and not r['primary']['fulltext_attempted'] for r in rs[1:]),'una I de tres, dos P, ficha no texto')
    freq={x:sum((r[5] or r[3])==x for r in pn[1:]) for x in ('I','E1','E2','D','A')};req(freq['I']==122 and freq['A']==13 and sum(freq[k] for k in ('I','E1','E2','D'))==559,'conteos candidato')
    req(a['base_counts']=={'pilot':570,'fuentes':215,'decisions':557,'I':120,'historical_universe':2346,'historical_decisions':555,'historical_pending':1791,'historical_I':118,'R7_new_I':2},'base conteos')
    req(a['candidate_counts']=={'pilot':572,'fuentes':217,'decisions':559,'I':122,'historical_universe':2346,'historical_decisions':555,'historical_pending':1791,'historical_I':118,'new_outside_I':4},'histórico intacto')
    req(a['coverage']['snapshot_284']=={'W':119,'edition':118,'denominator_I':120} and a['coverage']['post_candidate_without_new_receipts']=={'W':119,'edition':118,'denominator_I':122} and len(a['coverage']['salvedades'])==2,'cobertura sin consulta')
    return {'anclas':len(ANCHORS),'cotejos_R8_históricos':3,'P_R8_restantes':2,'I_nuevas':2,'P_documental_histórica_W715_preservada':True,'pasajes_verificados':7,'tabla_1_textual':True,'nuevos_cierres_texto':0,'denominadores':a['candidate_counts'],'cobertura':a['coverage'],'CSV':{'piloto':blob(p),'fuentes':blob(s)}}
def tests(read,read_base,m,a):
    ts=[('W',lambda x,y:y['records'][0].update(w='W0')),('DOI',lambda x,y:y['records'][1].update(doi='10.0/error')),('P histórica',lambda x,y:x['rows'][0].update(formal_status='I')),('ordinal',lambda x,y:x['rows'][0]['origin'].update(ordinal=1)),('ficha vs texto',lambda x,y:x['rows'][1]['primary'].update(text_access_closed=True)),('cobertura',lambda x,y:y['coverage']['post_candidate_without_new_receipts'].update(W=122)),('histórico',lambda x,y:y['candidate_counts'].update(historical_pending=1789)),('privado',lambda x,y:x['rows'][0].update(abstract_inverted_index={})),('ancla',lambda x,y:y['records'][0]['anchors'][0].update(sha='0'*64))]
    result=[]
    for n,mut in ts:
        x,y=copy.deepcopy((m,a));mut(x,y)
        try:verify(read,read_base,x,y)
        except (ValueError,KeyError,IndexError):result.append(n)
        else:raise AssertionError(n)
    for n,path in [('prefix',PILOT),('derivado W715',a['records'][0]['path']),('derivado Tabla1',a['records'][1]['path'])]:
        def altered(p):return b'x'+read(p)[1:] if p==path else read(p)
        try:verify(altered,read_base,m,a)
        except (ValueError,KeyError,IndexError):result.append(n)
        else:raise AssertionError(n)
    return result
def main():
    p=argparse.ArgumentParser();p.add_argument('--repo',type=pathlib.Path,required=True);p.add_argument('--expediente',type=pathlib.Path,required=True);p.add_argument('--self-test',action='store_true');a=p.parse_args()
    read=lambda p:(a.repo/p).read_bytes()
    read_base=lambda p:subprocess.check_output(['git','-C',str(a.repo),'show',BASE+':'+p])
    m=j((a.expediente/'matriz-R8-tres.json').read_bytes());d=j((a.expediente/'adenda.json').read_bytes())
    out=verify(read,read_base,m,d)
    if a.self_test:out['negativos']=tests(read,read_base,m,d)
    print(json.dumps(out,ensure_ascii=False,sort_keys=True,indent=2))
if __name__=='__main__':main()
