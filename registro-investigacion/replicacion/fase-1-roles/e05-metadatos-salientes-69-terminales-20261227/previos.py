from historial import *
def registros():
 target,rows=comprobar()
 prev={}
 for a in csv.DictReader((D/'hallazgos.csv').open()):
  f=Path(a['ruta']).name;h=a['blob']
  if re.fullmatch('W[0-9]+-p0*1.json',f):
   x=json.loads(git('cat-file','blob',h))
   for i,r in enumerate(x.get('data',x)['results']):
    k=r.get('citing_openalex_id') or r['id'].split('/')[-1]
    if k in target:
     assert r['title'] and r['publication_year']
     prev.setdefault(k,(a['ruta'],h,('$'+('.data' if 'data' in x else '')+'.results[%d]'%i),'CITANTE_TITULO_ANIO'))
  elif f in ('2026-12-12-openalex-social-roles-ontology-pagina-1.csv','openalex-06.csv','P643-742.csv'):
   for i,r in enumerate(csv.DictReader(io.StringIO(git('cat-file','blob',h).decode('utf-8-sig'))),2):
    for k in set(re.findall('W[0-9]+',' '.join(r.values())))&target:
     assert r['titulo'] and r['doi']
     if f=='P643-742.csv':
      assert 'OpenAlex HTTP200; ID https://openalex.org/'+k in r['observaciones']
      reason='CONSULTA_PREVIA_DOI_TITULO'
     else:
      assert r['anio'];reason='INDICE_TITULO_ANIO'
     prev[k]=(a['ruta'],h,'fila '+str(i),reason)
 return prev
def previos(out):
 prev=registros()
 w=csv.writer(out,lineterminator='\n')
 w.writerow(['W','ruta','blob','localizador','reserva'])
 for k,x in sorted(prev.items()):w.writerow([k,*x])
 print(len(prev),collections.Counter(x[-1] for x in prev.values()))
if __name__=='__main__':
 with (D/'previos.csv').open('w') as out:previos(out)
