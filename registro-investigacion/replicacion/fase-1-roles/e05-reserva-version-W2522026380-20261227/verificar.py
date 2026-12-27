#!/usr/bin/env python3
import argparse,csv,difflib,hashlib,io,json,pathlib,re,subprocess
here=pathlib.Path(__file__).resolve().parent
m=json.loads((here/'manifest.json').read_text())
ap=argparse.ArgumentParser()
ap.add_argument('--base',type=pathlib.Path)
ap.add_argument('--pdf2007',type=pathlib.Path)
ap.add_argument('--pdf2008',type=pathlib.Path)
args=ap.parse_args()
assert bool(args.pdf2007)==bool(args.pdf2008),'Proporcionar los dos PDF o ninguno'
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s):return re.findall(r'\w+',re.sub(r'(?<=\w)-\n\s*(?=\w)','',s.lower()))
def read(i):
 p=i['path']
 b=(args.base/p).read_bytes() if args.base else subprocess.check_output(['git','show',m['commit']+':'+p])
 assert len(b)==i['bytes'] and sha(b)==i['sha256'] and hashlib.sha1(('blob %d\0'%len(b)).encode()+b).hexdigest()==i['git_blob'],p
 return b
raw=json.loads(read(m['inputs'][0]))['results'][m['raw_index']]
catalog=list(csv.DictReader(io.StringIO(read(m['inputs'][1]).decode())))
c=[r for r in catalog if r['id']=='SRC-0369']
assert len(c)==1;c=c[0]
assert raw['id']=='https://openalex.org/W2522026380' and raw['doi'] is None
assert raw['title']=='Context-driven dynamic organizations applied to coordinated monitoring of traffic jams'
assert raw['publication_date']=='2007-01-01'
assert raw['primary_location']['raw_source_name']=='Engineering Environment-Mediated Multiagent Systems, Dresden, Germany, 1-5 October 2007'
assert raw['primary_location']['version']=='publishedVersion' and raw['primary_location']['license']=='other-oa'
assert c['doi']=='10.1007/978-3-540-85029-8_12' and c['year']=='2008' and c['status']=='I parcial etapa 2' and c['notes'].startswith('W1564001577')
assert [a['author']['display_name'] for a in raw['authorships']]==c['authors'].split('; ')
idx=raw['abstract_inverted_index'];tokens=[None]*(max(i for loc in idx.values() for i in loc)+1)
for w,loc in idx.items():
 for i in loc:tokens[i]=w
s=' '.join(tokens)
assert sha(s.encode())==m['raw_abstract']['sha256']
rr=norm(s);assert rr[0]=='abstract' and rr[-1]=='1' and len(rr[1:])==257
ledger=list(csv.DictReader((here/'ledger.csv').open()))
assert len(ledger)==1 and ledger[0]['identidad']=='W2522026380' and ledger[0]['dictamen']=='P_RESERVA_VERSION_RELACIONADA_I' and m['decision_delta']==0
result={'insumos_versionados':2,'raw_identidad':True,'P_conservada':True,'delta_fijo':0,'pdfs_verificados':False}
if args.pdf2007:
 for y,p in [('2007',args.pdf2007),('2008',args.pdf2008)]:
  b=p.read_bytes();o=m['originals'][y]
  assert len(b)==o['bytes'] and sha(b)==o['sha256']
  info=subprocess.check_output(['pdfinfo',str(p)]).decode()
  assert int(re.search(r'^Pages:\s+(\d+)',info,re.M).group(1))==o['pages']
 def txt(p,f,l):return subprocess.check_output(['pdftotext','-f',str(f),'-l',str(l),'-layout',str(p),'-']).decode()
 p,q=args.pdf2007,args.pdf2008
 a=txt(p,1,1).split('Abstract.',1)[1].split('1      Introduction')[0]
 b=txt(q,1,1).split('Abstract.',1)[1].split('1 Introduction')[0]
 assert norm(a)==rr[1:-1]
 sections={'abstract':(a,b),'section_3_1':(txt(p,5,5).split('3.1   Organizations',1)[1].split('3.2   Context-Driven',1)[0],txt(q,5,6).split('3.1 Organizations',1)[1].split('3.2 Context-Driven',1)[0])}
 for k,(a,b) in sections.items():
  aa,bb=norm(a),norm(b);ratio=difflib.SequenceMatcher(a=aa,b=bb,autojunk=False).ratio()
  exp=m['similarity'][k]
  assert (len(aa),len(bb))==(exp['tokens_2007'],exp['tokens_2008']) and abs(ratio-exp['ratio'])<1e-12
 result.update(pdfs_verificados=True,similaritud=m['similarity'])
print(json.dumps(result,ensure_ascii=False,indent=2))
