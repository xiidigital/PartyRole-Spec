#!/usr/bin/env python3
import csv, io, collections, argparse, hashlib
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('--pilot',required=True,type=Path)
p.add_argument('--catalog',required=True,type=Path)
p.add_argument('--out',required=True,type=Path)
a=p.parse_args()
base=a.pilot.read_bytes();src=a.catalog.read_bytes()
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
assert blob(base)=='65ffd43fa359258c4c778ae2c43adc91db741e0f'
assert blob(src)=='52f30cc87319d946ad06ce63b41c419af9c153d0'
rows=[
['2026-12-26','César Benjamín','W2098162728','P','Título y lectura previa: representación de roles y relaciones en modelado de datos. Cotejo de SRC-0011, DOI 10.3233/APO-2007-029.','I','','','I parcial: §3 pp. impresas 93–94; §5 p. 100. Distingue tipo de rol, entidad portadora, lugar en relación y ocurrencia simultánea con estado específico. No demuestra identidad universal de asignación, facultad ni ejercicio real. Copia aportada en custodia privada; RQ-03/04/05/06.'],
['2026-12-26','César Benjamín','W2166117557','P','Título y lectura previa: fundamento semántico de roles en modelado empresarial, SRC-0013. DOI bibliográfico 10.1080/17517570903046292.','I','','','I parcial del manuscrito de autor cotejado (no equivalencia con edición editorial): §§3.1–3.2 hojas 7–9; §5 hojas 26–28 fig. 15. Distingue portador, rol contingente, relator social, descripción normativa y condiciones relacionales de participación; derechos, obligaciones y permisos no demuestran ejercicio real ni autoridad jurídica. RQ-03/04/05/06. Copia aportada privada.'],
['2026-12-26','César Benjamín','W3003503245','P','Título y lectura previa: tres facetas de roles en ontologías fundacionales; SRC-0014, alias W exacto en R2 (p. 4, posición 9); sin DOI acreditado.','I','','','I parcial, §§3.1–3.3 pp. físicas 3–6 y §4 pp. 6–8: requisitos de especificación, posición relativa a contexto, posesión de capacidad/poder y realización no equivalentes. Contraste DOLCE/GFO/BFO, no identidad universal de asignación, mandato ni autoridad. RQ-03/04/05/06; copia privada.'],
['2026-12-26','César Benjamín','SRC-029','P','Resumen exacto previo y metadatos de W2108234081: fundamentos ontológicos del modelado conceptual estructural. Identidad histórica SRC-029.','I','','','I parcial por lectura dirigida del PDF institucional de tesis Guizzardi 2005 (ISBN 90-75176-81-3), §7.1 pp. impresas 280–282 figs. 7.1–7.3 y §7.3: separa rol común, roles sortales admitidos, principios de identidad de portadores y dependencia relacional contextual. No acredita asignación efectiva, vigencia, autoridad ni ejercicio. Sin copia persistente por reserva de derechos; URL y huella observada documentadas. RQ-03/04/05/06.']
]
source=['SRC-0314','Giancarlo Guizzardi','2005','Ontological Foundations for Structural Conceptual Models','Tesis doctoral','','https://ris.utwente.nl/ws/files/6042428/thesis_Guizzardi.pdf','2026-12-26','PDF institucional 441 páginas; lectura dirigida de la manifestación exacta, acceso público comprobado; no se conserva copia por reserva de derechos.','Incluida etapa 2','RQ-03;RQ-04;RQ-05;RQ-06','SRC-029/W2108234081. University of Twente, CTIT PhD Thesis Series 05-74; ISBN 90-75176-81-3. §7.1 pp. 280–282 figs. 7.1–7.3 y §7.3; compara tipo abstracto, rol sortal, identidad del portador y dependencia contextual. I parcial, no autoridad, vigencia, mandato ni ejercicio. Huella observada en expediente.']
def gen(rs):
 out=io.StringIO(newline='');csv.writer(out,lineterminator='\n').writerows(rs);return out.getvalue().encode()
old=list(csv.DictReader(io.StringIO(base.decode('utf-8-sig'))))
assert len(old)==730 and collections.Counter(r['etapa2'] for r in old)['I']==201
assert not set(r[2] for r in rows)&{r['id'] for r in old}
cs=list(csv.DictReader(io.StringIO(src.decode('utf-8-sig'))))
assert len(cs)==296 and source[0] not in {r['id'] for r in cs}
assert base.endswith(b'\n') and not src.endswith(b'\n')
a.out.mkdir(exist_ok=True,parents=True)
(a.out/'pilot-addendum.csv').write_bytes(gen(rows));(a.out/'catalog-addendum.csv').write_bytes(gen([source]));(a.out/'piloto.csv').write_bytes(base+gen(rows));(a.out/'fuentes.csv').write_bytes(src+b'\n'+gen([source]))
new=list(csv.DictReader(io.StringIO((base+gen(rows)).decode('utf-8-sig'))));ns=list(csv.DictReader(io.StringIO((src+b'\n'+gen([source])).decode('utf-8-sig'))))
assert len(new)==734 and collections.Counter(r['etapa2'] for r in new)['I']==205 and len(ns)==297
print('pilot rows=734 I=205, catalog=297; fixed 677/2346 only if integrated')
