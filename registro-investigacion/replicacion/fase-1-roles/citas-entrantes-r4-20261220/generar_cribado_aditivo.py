#!/usr/bin/env python3
"""Reconstruye el cribado aditivo R4 desde filas y recibos locales, sin red."""
import argparse,csv,json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
P=set('W1495712467 W33605851 W3199651620 W2145906432 W2059501804 W1555191384 W2076402187 W2790823473 W2130311044 W4250862576 W1515209525 W86882898 W2012264922 W2100180274 W3102588535 W2117520906 W2167427590 W1529717444 W2162152221 W2103912058 W2399729479 W1982283142 W1769989737 W2189000686 W1967195989 W2057509737 W2160536524 W2259473106 W10714571 W1584612305 W2324096654 W2325923102 W4200230695 W4319881075 W7140189198 W4317615175 W3206217478 W4390098418 W7214353445 W4417539639'.split())
E1=set('W4300385014 W7118894355 W7239611894 W4411343218 W4389299044 W4408003615 W4414674548 W4392974776 W4409166403 W4293088220 W4212960485 W4387898747 W4401395368 W4404927540 W4415431253 W7114795951 W7125636560 W7213568630 W7220149613 W7239622945 W7242637852 W7132897683 W7239526901'.split())
def topic(t):
 low=t.lower()
 for key,val in [('medical','interacciones medicamentosas'),('medic','interacciones médicas'),('autis','atención del autismo'),('aal','asistencia ambiental a personas mayores'),('school','evasión y desempeño escolar'),('biomed','gestión FAIR biomédica'),('manufact','manufactura'),('metaphor','metáforas religiosas'),('criminal','normas de derecho penal'),('risk','análisis de riesgo'),('newsletter','boletín de sistemas críticos'),('volume','un número completo de revista'),('visual','comprensión visual'),('interpretation','interpretación de información'),('security risk','gestión de riesgo de seguridad'),('sustainability','sostenibilidad empresarial'),('ethicality','requisitos de eticidad')]:
  if key in low:return val
 return 'un dominio de aplicación distinto al modelado de parties y roles'
def rationale(r,d,available):
 t=r['title']
 if d=='P':return f"Título: «{t}». La unidad explícita (roles/relaciones organizacionales, commitments, composición de roles, relator, tipos o ontología fundacional) ofrece un mecanismo formal comparable que requiere cotejo de texto completo; el resumen solo orienta y no acredita inclusión."
 if d=='E1':return f"Título: «{t}». El objeto declarado es {topic(t)}; no modela de forma visible una party ni el vínculo de una party con un rol. La ausencia de mecanismo se basa en el objeto explícito del título{'; el resumen disponible se conserva identificado por hash' if available else ''}, no en una palabra aislada."
 return f"Título: «{t}». El título y los metadatos disponibles no permiten fijar un mecanismo de identidad de party, asignación/ejercicio de rol o relación entre parties. Se mantiene dudoso para eventual consulta de texto; no se excluye por mera falta de resumen{'; el resumen está identificado por hash en el recibo' if available else ''}."
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=ROOT/'cribado-aditivo-resumen-r4.csv');a=ap.parse_args()
 src=list(csv.DictReader((ROOT/'cribado-r4.csv').open(encoding='utf-8')));unique={}
 for r in src:
  if r['stage1_decision']=='P':unique.setdefault(r['citing_openalex_id'],r)
 receipts={}
 for p in sorted((ROOT/'resumenes').glob('lote-*.json')):
  for x in json.loads(p.read_text(encoding='utf-8'))['results']:receipts[x['openalex_id']]={'receipt':p.name,**x}
 assert len(unique)==110 and set(receipts)==set(unique)
 assert P.isdisjoint(E1) and P|E1<=set(unique)
 out=[]
 for wid,r in unique.items():
  d='P' if wid in P else 'E1' if wid in E1 else 'D';a0=receipts[wid]
  loc=[f"{x['seed_id']}:p{x['page']}:o{x['ordinal']}" for x in src if x['citing_openalex_id']==wid]
  out.append({'openalex_id':wid,'doi':r['doi'],'title':r['title'],'publication_year':r['publication_year'],'author_initial':r['author_initial'],'apariciones_r4':'|'.join(loc),'cribado_aditivo':d,'base_evidencia':'título y resumen' if a0['abstract_available'] else 'título/metadatos; resumen ausente','recibo_resumen':a0['receipt'],'resumen_palabras':a0['abstract_words'],'resumen_sha256':a0['abstract_sha256'],'motivo':rationale(r,d,a0['abstract_available']),'estado':'pendiente de texto completo' if d=='P' else ('exclusión E1 de etapa 1' if d=='E1' else 'dudoso; sin exclusión definitiva')})
 a.output.parent.mkdir(parents=True,exist_ok=True)
 with a.output.open('w',encoding='utf-8',newline='') as f:w=csv.DictWriter(f,fieldnames=list(out[0]),lineterminator='\n');w.writeheader();w.writerows(out)
 print(f'generado {a.output}: {len(out)} IDs')
if __name__=='__main__':main()
