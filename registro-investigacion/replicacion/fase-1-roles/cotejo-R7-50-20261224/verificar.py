#!/usr/bin/env python3
"""Verificación combinada de los dos cortes históricos y la adenda R7, sin red."""
import argparse, csv, io, json, hashlib, pathlib, subprocess, runpy, copy, re
from html.parser import HTMLParser
BASE='f6baddd91b85212bd10e32d7fae99c8a6b9d6a3b'
PILOT='registro-investigacion/piloto.csv'
SOURCES='02-bibliografia/fuentes.csv'
INV='registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv'
CROSS='registro-investigacion/replicacion/fase-1-roles/adenda-recibos-r7-completa-20261224/cruce-candidatos-R7.json'
W='W3154360074'
DOI='10.3390/su13084363'
TITLE='Collective Responsibility in the Cooperative Governance of Climate Change'
SRC='SRC-0228'
COPY='ref/pub/SRC-0228_piazza-2021-edicion-conceptual-seccion-4-2-2.html'
def req(x,msg):
    if not x: raise ValueError(msg)
def sha(b):return hashlib.sha256(b).hexdigest()
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def j(b):return json.loads(b)
def rows(b):return list(csv.reader(io.StringIO(b.decode('utf-8'),newline='')))
def norm(d):return (d or '').lower().removeprefix('https://doi.org/').removeprefix('http://doi.org/')
class Reader:
    def __init__(self,read,p=''):self.read,self.p=read,p
    def __truediv__(self,p):return Reader(self.read,str(p) if not self.p else self.p+'/'+str(p))
    def read_bytes(self):return self.read(self.p)
class Section(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True);self.anchors=[];self.pres=[];self.active=None;self.refs=[];self.links=[];self.bad=[];self.text=[]
    def handle_starttag(self,t,a):
        a=dict(a)
        if t in ('script','iframe','img','object','embed','source','link','form','video','audio','base'):self.bad.append(t)
        if any(k.startswith('on') for k in a):self.bad.append('evento')
        if t=='h2' and a.get('id','').startswith('p'):self.anchors.append(a['id'])
        if t=='pre':self.active=[]
        if t=='li':self.refs.append(a.get('value'))
        if t=='a':self.links.append(a.get('href'))
    def handle_endtag(self,t):
        if t=='pre' and self.active is not None:self.pres.append(''.join(self.active));self.active=None
    def handle_data(self,data):
        self.text.append(data)
        if self.active is not None:self.active.append(data)
def check_copy(b,d):
    c=d['source_copy'];req(c['path']==COPY and c['license']=='CC BY 4.0','fuente/licencia')
    req(len(b)==c['bytes']==10016 and sha(b)==c['sha256']=='1b750d97eb815f55653f4012b2dc1fb87c5f49c9b0ef079d1c99f84c4be654a1','copia exacta')
    sec=Section();sec.feed(b.decode()); txt=' '.join(sec.text)
    req(sec.anchors==['p12','p13','p14'] and len(sec.pres)==3 and [sha(x.encode()) for x in sec.pres]==c['page_text_sha256'],'tres pasajes exactos')
    req(sec.refs==c['references']==['56','59','60','61','62'],'referencias exactas')
    req('https://doi.org/'+DOI in sec.links and 'https://creativecommons.org/licenses/by/4.0/' in sec.links,'enlaces de atribución')
    req(TITLE in txt and 'Alessandro Piazza' in txt and 'CC BY 4.0' in txt and '§4.2.2' in txt and not sec.bad,'identidad/atribución/recursos')
    req(not re.search(r'[\w.%+-]+@[\w.-]+\.[A-Z]{2,}|/work' r'space/|/agent_' r'notes/|api_' r'key=',txt,re.I),'sin contacto ni ruta privada')
def verify_adenda(d,read,read_base):
    req((d['base'],d['w'],d['doi'],d['src'],d['title'])==(BASE,W,DOI,SRC,TITLE),'identidad adenda')
    bp,bs=read_base(PILOT),read_base(SOURCES); p,s=read(PILOT),read(SOURCES)
    req(blob(bp)==d['base_pilot']=='7f0f78a838926bec3b2faf55d3f7967f57e8eadf' and blob(bs)==d['base_sources']=='3bbcd85ed3b2a97e29a144be2f26ec41a5418466','anclas base')
    req(len(bp)==d['base_pilot_bytes'] and len(bs)==d['base_sources_bytes'] and p.startswith(bp) and s.startswith(bs),'prefijos byte a byte')
    req(blob(p)==d['candidate_pilot'] and blob(s)==d['candidate_sources'] and len(p)==d['candidate_pilot_bytes'] and len(s)==d['candidate_sources_bytes'],'blobs candidato')
    pr,sr=rows(p),rows(s); oldp,olds=rows(bp),rows(bs)
    req(len(oldp)==570 and len(olds)==215 and len(pr)==571 and len(sr)==216 and pr[:-1]==oldp and sr[:-1]==olds,'filas anexadas')
    req(pr[-1]==d['row'] and sr[-1]==d['source_row'] and pr[-1][2]==W and pr[-1][3]=='P' and pr[-1][5]=='I' and sr[-1][0]==SRC and sr[-1][5]==DOI and sr[-1][3]==TITLE,'I y fuente única')
    req(len({x[2] for x in pr[1:]})==570 and len({x[0] for x in sr[1:]})==215,'IDs no duplicados')
    inv=read(INV);req(blob(inv)==d['base_inventory']=='f281d75879a8c94e7334468c3f952f7e4f6a0953' and len(rows(inv))==1970,'inventario 1969')
    for b in (bp,bs,inv):
        text=b.decode().casefold()
        req(not any(x.casefold() in text for x in (W,DOI,TITLE)), 'sin coincidencia literal W/DOI/título histórica')
    req(SRC not in bs.decode(),'SRC libre base')
    c=j(read(CROSS));match=[x for x in c['rows'] if x['w']==W or x['doi']==DOI]
    req(match==[{'delta_origins':[],'doi':DOI,'known_exact':False,'prior_candidate_ref':{'ordinal':23,'part':1},'status':'P_NO_ADJUDICADO','w':W}],'R7 previa exacta')
    freq={x:sum((r[5] or r[3])==x for r in pr[1:]) for x in ('I','E1','E2','D','A')}
    req(freq['I']==120 and freq['A']==13 and sum(freq[k] for k in ('I','E1','E2','D'))==557,'conteos decisión')
    req((d['historical_universe'],d['historical_decisions'],d['historical_I'],d['historical_pending'],d['total_decisions'],d['total_I'],d['pilot_rows'],d['sources'],d['historical_P'],d['other_P'],d['new_admin_text_closures'],d['admin_cumulative'])==(2346,555,118,1791,557,120,570,215,50,49,2,119),'denominadores')
    check_copy(read(COPY),d)
    return {'piloto':blob(p),'fuentes':blob(s),'definitivas':557,'I':120,'histórico':{'universo':2346,'definitivas':555,'I':118,'pendientes':1791},'R7_nuevas_I_acumuladas':2,'P_del_corte_preservadas':49,'copia_derivada':sha(read(COPY)),'pasajes':3}
def verify_all(read,read_base,ep_read,prev,delta,selftest=True):
    m=j(ep_read('manifiesto-previas32.json')); r=j(ep_read('matriz-previas-parte1.json'))['rows']+j(ep_read('matriz-previas-parte2.json'))['rows']
    dm=j(ep_read('matriz-delta18.json')); dr=dm['rows']
    def rb(p):return read_base(p) if p in (PILOT,SOURCES) else read(p)
    a=prev['verify'](m,r,rb); b=delta['verify'](Reader(rb),dm)
    prev['compare_identifiers'](r,[{'w':x['w'],'doi':x['doi']} for x in dr])
    req(len({x['w'] for x in r+dr})==50 and sum(x['index']=='PRESENTE' for x in r)+sum(x['singleton']['abstract_index']=='PRESENTE_CONTIGUO' for x in dr)==40,'50 identidades y 40 índices')
    orig=[(o['seed'],x['w'],o['page'],o['ordinal']) for x in r for o in x['origins']]+[(x['origin']['seed'],x['w'],x['origin']['page'],x['origin']['ordinal']) for x in dr]
    req(len(orig)==len(set(orig))==52 and m['counts']['new_admin_text_closures']+dm['counts']['closed_text']==2,'52 aristas y dos cierres')
    d=j(ep_read('adenda-I.json')); ad=verify_adenda(d,read,read_base)
    result={'previas32':a,'delta18':b,'adenda':ad,'cotejos_P_históricos':50,'aristas':52,'páginas':21,'índices_presentes':40,'índices_nulos':10,'cierres_texto_nuevos':2,'cierres_texto_acumulados':119}
    if selftest:
        result['negativos_previas32']=prev['negatives'](m,r,rb)
        result['negativos_delta18']=delta['negative'](Reader(rb),dm)
        tests=[('W',lambda x:x.update(w='W0')),('SRC',lambda x:x.update(src='SRC-0001')),('saldo',lambda x:x.update(historical_pending=1790)),('licencia',lambda x:x['source_copy'].update(license='CC BY-NC')),('candidato',lambda x:x.update(candidate_pilot='0'*40))]
        good=[]
        for name,mut in tests:
            dd=copy.deepcopy(d);mut(dd)
            try:verify_adenda(dd,read,read_base)
            except (ValueError,KeyError):good.append(name)
            else:raise AssertionError(name)
        for name,path in [('copia_alterada',COPY),('prefijo_alterado',PILOT)]:
            def altered(p):return b'X'+read(p)[1:] if p==path else read(p)
            try:verify_adenda(d,altered,read_base)
            except (ValueError,KeyError):good.append(name)
            else:raise AssertionError(name)
        result['negativos_adenda']=good
    return result
def main():
    p=argparse.ArgumentParser();p.add_argument('--repo',required=True,type=pathlib.Path);p.add_argument('--expediente',required=True,type=pathlib.Path);p.add_argument('--self-test',action='store_true');a=p.parse_args()
    read=lambda p:(a.repo/p).read_bytes()
    read_base=lambda p:subprocess.check_output(['git','-C',str(a.repo),'show',BASE+':'+p])
    exp=lambda p:(a.expediente/p).read_bytes()
    v=runpy.run_path(str(a.expediente/'verificar-previas32.py'));d=runpy.run_path(str(a.expediente/'verificar-delta18.py'))
    print(json.dumps(verify_all(read,read_base,exp,v,d,a.self_test),ensure_ascii=False,sort_keys=True,indent=2))
if __name__=='__main__':main()
