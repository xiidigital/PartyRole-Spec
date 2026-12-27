from pathlib import Path
from hashlib import sha256,sha1
import xml.etree.ElementTree as ET,json
D=Path(__file__).resolve().parent
assert __debug__
files={'README.md':('63db37ed804789e5e162cb88a1c2c72f7527378ce911860a6edee054d16c5e34','49f22325e2a37b231e2d6130b7effc66f3936e34',3671),'SESsION.owl':('19b4182321de4ed30f61f4c602f7680a4e5b4d1c58252abdf93cf55a88fb7c6b','b3aef35fa8031144e51544e391b5c0fe4e626de8',153233)}
for n,(h,g,b) in files.items():
 data=(D/'originales'/n).read_bytes();assert len(data)==b and sha256(data).hexdigest()==h and sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==g
readme=(D/'originales/README.md').read_text();assert 'CC-BY v4.0' in readme and 'Greta Adamo' in readme and 'Max Willis' in readme and 'following two prior publications' in readme
# Parse contained XML only. No OWL reasoner, imports, or network.
ns={'owl':'http://www.w3.org/2002/07/owl#','rdf':'http://www.w3.org/1999/02/22-rdf-syntax-ns#','rdfs':'http://www.w3.org/2000/01/rdf-schema#','terms':'http://purl.org/dc/terms/'}
about='{'+ns['rdf']+'}about';resource='{'+ns['rdf']+'}resource';root=ET.fromstring((D/'originales/SESsION.owl').read_bytes());ont=root.find('owl:Ontology',ns);assert ont.find('terms:license',ns).text.endswith('https://creativecommons.org/licenses/by/4.0/legalcode') and ont.find('owl:versionInfo',ns).text=='This is version 1.0'
classes={e.get(about).split('#')[-1]:e for e in root.findall('owl:Class',ns) if e.get(about)};props={e.get(about).split('#')[-1]:e for e in root.findall('owl:ObjectProperty',ns) if e.get(about)}
def names(e,tag):return [x.get(resource).split('#')[-1] for x in e.findall(tag,ns) if x.get(resource)]
assert 'Endurant' in names(classes['Actor'],'rdfs:subClassOf') and 'Situation' in names(classes['ActionSituation'],'rdfs:subClassOf') and 'Event' in names(classes['Activity'],'rdfs:subClassOf')
assert names(props['involves'],'rdfs:domain')==['ActionSituation'] and names(props['involves'],'rdfs:range')==['Actor','InformationObject','Resource']
restriction=classes['ActionSituation'].find('rdfs:subClassOf/owl:Restriction',ns);assert restriction.find('owl:minQualifiedCardinality',ns).text=='2' and restriction.find('owl:onClass',ns).get(resource).endswith('#Actor')
assert names(props['performedBy'],'rdfs:domain')==['Activity'] and names(props['performedBy'],'rdfs:range')==['Actor']
assert names(classes['Role'],'rdfs:subClassOf')==['SocialObject'] and names(classes['FunctionalRole'],'rdfs:subClassOf')==['Role'] and names(classes['Resource'],'rdfs:subClassOf')==['Role']
assert names(classes['Governance'],'rdfs:subClassOf')==['CommitmentBasedService'] and 'ValueActivity' in classes['Governance'].find('rdfs:comment',ns).text
assert names(classes['ValuationRelationship'],'rdfs:subClassOf')==['Relator'];assert classes['ValuationRelationship'].find('rdfs:label',ns).text=='ValueAscription'
assert not ({'plays','playsRole','assigns','assignsRole','delegates','mandates'}&set(props))
print('OK original bytes/licence/IRI/anchors; static parsing only',len(classes),len(props))
