#!/usr/bin/env python3
"""Extrae locators y referencias de los dos PDF ya versionados; no usa red."""
import argparse, csv, hashlib, re, subprocess
from pathlib import Path

EXPECTED = {
 'SRC-0298_toyoshima-jansen-malfunctioning-artifacts.pdf':'6bd8dadda297052dae70d84149a81578f4bfd87b6cef3142aef4aab9be358a03',
 'SRC-0300_sartor-francesconi-wyner-legal-rule-ontologies.pdf':'3bc3124a5b39562038dccf0dd6aa5adc444366d8b9251897e41998884148a23a',
}
# DOI reparado solo cuando el propio registro lo trae, incluso con salto tipográfico.
DOI = {n:v for n,v in enumerate([],1)}
DOI.update({
 ('SRC-0300','1'):'10.1145/261618.261646',('SRC-0300','2'):'10.1111/j.1749-6632.1984.tb16513.x',('SRC-0300','3'):'10.1016/j.clsr.2025.106165',('SRC-0300','4'):'10.1016/j.eswa.2023.122836',('SRC-0300','5'):'10.48550/arxiv.2510.25386',('SRC-0300','6'):'10.1016/j.aap.2024.107620',('SRC-0300','8'):'10.1145/5689.5920',('SRC-0300','9'):'10.48550/arxiv.2506.08899',('SRC-0300','10'):'10.1787/3afe6ba5-en',('SRC-0300','11'):'10.4204/eptcs.371.5',('SRC-0300','12'):'10.1007/978-3-319-66845-1_4',('SRC-0300','13'):'10.1007/s12626-023-00147-x',('SRC-0300','14'):'10.1007/s10506-006-0002-1',('SRC-0300','15'):'10.1007/978-0-387-71611-4_13',('SRC-0300','16'):'10.1007/s10506-019-09252-1',('SRC-0300','17'):'10.1017/9781316761380',('SRC-0300','18'):'10.1007/s10506-022-09317-8',('SRC-0300','19'):'10.3233/ao-210256',('SRC-0300','20'):'10.1007/978-3-031-36819-6_27',('SRC-0300','21'):'10.1016/j.robot.2004.07.020',('SRC-0300','22'):'10.1109/ICAS.2008.10',('SRC-0300','23'):'10.1109/IVS.2014.6856556',('SRC-0300','24'):'10.1109/ACIRS.2019.8935984',('SRC-0300','25'):'10.1109/IVS.2011.5940415',('SRC-0300','26'):'10.1109/IAVVC61942.2025.11219515',('SRC-0300','27'):'10.1007/978-3-031-47240-4_22',('SRC-0300','28'):'10.1016/j.knosys.2024.112940',('SRC-0300','29'):'10.3390/electronics14142863',('SRC-0300','30'):'10.3233/978-1-60750-981-3-113',('SRC-0300','32'):'10.1007/978-3-031-77792-9_17'
})

def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--pdf-root',type=Path); a=ap.parse_args()
 out=Path(__file__).resolve().parent
 repo=Path(__file__).resolve().parents[4] if len(Path(__file__).resolve().parents)>4 else Path.cwd()
 pdfroot=a.pdf_root or repo/'ref'/'pub'
 rows=[]
 for src,filename in [('SRC-0298','SRC-0298_toyoshima-jansen-malfunctioning-artifacts.pdf'),('SRC-0300','SRC-0300_sartor-francesconi-wyner-legal-rule-ontologies.pdf')]:
  p=pdfroot/filename
  if hashlib.sha256(p.read_bytes()).hexdigest()!=EXPECTED[filename]: raise SystemExit(f'huella distinta: {filename}')
  text=subprocess.check_output(['pdftotext','-layout',str(p),'-'],text=True,errors='replace')
  active=False; cur=None; entries=[]
  for page_no,page in enumerate(text.split('\f'),1):
   for line in page.splitlines():
    if not active and re.match(r'^\s*References\s*$',line): active=True; continue
    if not active: continue
    m=re.match(r'^\s*\[(\d+)\]\s*(.*)$',line)
    if m:
     if cur: entries.append(cur)
     cur={'ordinal':m.group(1),'page':page_no,'raw':m.group(2).strip()}
    elif cur and line.strip(): cur['raw']+=' '+line.strip()
  if cur: entries.append(cur)
  if len(entries)!=34: raise SystemExit(f'{src}: se esperaban 34 entradas; hay {len(entries)}')
  for e in entries:
   doi=DOI.get((src,e['ordinal']),'')
   rows.append({'source':src,'ordinal':e['ordinal'],'page_pdf':e['page'],'doi_normalizado':doi,'identity_basis':'DOI' if doi else 'referencia bibliográfica (título/autoría/venue)','raw_reference':e['raw']})
 with (out/'referencias.csv').open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=['source','ordinal','page_pdf','doi_normalizado','identity_basis','raw_reference'],lineterminator='\n');w.writeheader();w.writerows(rows)
 print(f'{len(rows)} entradas; 34 SRC-0298 + 34 SRC-0300')
if __name__=='__main__':main()
