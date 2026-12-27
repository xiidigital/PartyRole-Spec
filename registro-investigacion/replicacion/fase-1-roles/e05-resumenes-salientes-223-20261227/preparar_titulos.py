from plan import *
Path('titulos').write_text(''.join(r['title']+'\n' for l in pro for r in l['results'] if r['id'].split('/')[-1] in base))
