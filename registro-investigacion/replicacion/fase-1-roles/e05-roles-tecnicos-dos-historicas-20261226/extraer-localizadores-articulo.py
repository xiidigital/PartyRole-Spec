#!/usr/bin/env python3
"""Enumera entradas bibliográficas no numeradas en las dos páginas de referencias."""
import argparse,csv,re,subprocess
from pathlib import Path
NAMES=['Abeyruwan','Abreu','Acosta Calderon','Agüero','Arias','Atkinson','Baldoni','Bayindir','Bravo','Campbell','Chen','Cravo','Cardoso','El Barachi','Esquivel-Flores','Fernandes','Fira','Garcia','Guarnizo','Hernández','Hilaire','Hwang','Hwang','Hwang','Jolly','Kendall','Kim','Klanþar','Kontes','Lau','Lauer','Lou','McMillen','Palamar','Riley','Shi','Stone','Stulp','Testart','Wang','Wu','Wu','Yang','Yu','Zhou','Zhu']
def extract(pdf):
 out=[]
 for n in (10,11):
  t=subprocess.check_output(['pdftotext','-f',str(n),'-l',str(n),'-raw',str(pdf),'-'],text=True)
  t=t.split('Referencias\n',1)[1] if n==10 else '\n'.join(t.splitlines()[1:])
  names=sorted(set(NAMES),key=len,reverse=True)
  patt=r'(?m)^('+'|'.join(re.escape(x) for x in names)+r')(?:,|\.)'
  starts=list(re.finditer(patt,t))
  for k,m in enumerate(starts):
   s=' '.join(t[m.start():starts[k+1].start() if k+1<len(starts) else len(t)].split())
   d=re.search(r'(?i)\bdoi:\s*(10\.\d{4,9}/\S+)',s)
   out.append(dict(origen_w='W2461318465',ordinal=len(out)+1,pagina_pdf=n,pagina_impresa=n+369,autor_inicial=m.group(1),referencia_bibliografica=s,doi_token_observado=d.group(1).rstrip('.,;') if d else ''))
 assert [x['autor_inicial'] for x in out]==NAMES
 return out
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--pdf',type=Path,required=True);a.add_argument('--salida',type=Path,required=True);z=a.parse_args()
 rows=extract(z.pdf);print(len(rows),'referencias impresas')
 with z.salida.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
