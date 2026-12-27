from historial import *
def censo(d):
 def leer(f,h):
  b=(d/f).read_bytes()
  assert sha(b)==h
  return list(csv.DictReader(io.StringIO(b.decode())))
 todos=leer('censo-destinos-9687.csv','22678d46ca3f4bf0a3ab5d5f402b8918af316e39f03092479cba1b72ef6209b9')
 cola=leer('cola-metadata-pendiente.csv','aa14eae28310685cc7f49627ea1a62969b0d0cfd009f0e78b2762159729c5367')
 target,rows=comprobar()
 assert len(todos)==len(rows) and {x['W'] for x in todos}==rows.keys()
 assert [r['W'] for r in cola]==(D/'cola-salientes-destinos-9481.txt').read_text().splitlines()
 for x in todos:
  r=rows[x['W']]
  assert set(r['origenes'].split('|'))==set(x['origenes'].split('|'))
  assert (x['metadata_titulo_fecha']=='SI')==(x['W'] not in target)
 assert [r for r in todos if r['W'] in target]==cola
 assert collections.Counter(r['prioridad'][0] for r in cola)=={'4':3,'5':1169,'6':8309}
 print('Censo original y orden comprobados')
if __name__=='__main__':censo(Path(sys.argv[2]))
