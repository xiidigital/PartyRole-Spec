#!/usr/bin/env python3
"""Adenda determinista de la revisión de texto disponible para los 35 P pendientes."""
import csv,hashlib
from pathlib import Path
R=Path(__file__).resolve().parent
INV=R/'cola-r4-resuelta-main-20261221.csv'
ADD=R/'citas-entrantes-r4-20261220'/'cribado-aditivo-resumen-r4.csv'
OUT=R/'evaluacion-textual-r4-p-pendientes-20261221.csv'
EXPECTED={
 'cola-r4-resuelta-main-20261221.csv':'2f927720062d40c60fddc003e53d88413bee8d823f65a3727b88ba79df947f28',
 'citas-entrantes-r4-20261220/cribado-aditivo-resumen-r4.csv':'c51934a5abd559e46cf1b0cb463d858cf1580fc8b28fcff8da4008d7513f5f9d',
}
# Dictámenes existentes en las tres tandas, con texto/artefacto y pasaje individualizable.
REVIEW={
 'W33605851':('COMPARACION_CONTROL','cotejo-texto-r4-tanda-03-20261220.md','copia de taller EMAS; definiciones 2–3','Compromisos posibles y compatibilidad al asumir rol.','La compatibilidad no demuestra asignación ni cumplimiento; reserva entre copia de taller y edición Springer.'),
 'W2130311044':('COMPARACION_CONTROL','cotejo-texto-r4-tanda-03-20261220.md','ECTICON 2008, §§II–III, fig. 1','Jugador, rol y contexto; vinculación habilita despacho de operaciones.','Antecedente de NextEJ; no transferirle reglas posteriores ni contar doble evidencia.'),
 'W1515209525':('COMPARACION_CONTROL','cotejo-texto-r4-tanda-03-20261220.md','manuscrito ProMAS §§3.2–3.4, fig. 4; Springer 2010 pp. 100–117 para identidad/refs.','Requisito, alta, activación e invocación de poderes son estados distintos.','Los poderes JADE no prueban autoridad jurídica; localizadores internos son del manuscrito, no páginas editoriales.'),
 'W3102588535':('COMPARACION_CONTROL','cotejo-texto-r4-tanda-03-20261220.md','PoEM 2020 pp. 211–227, §§4.4–4.6 y ref. 4','Relator y contexto organizan vistas; el capítulo antecede al artículo 2022 de clustering.','Control genealógico, no heredar evaluación ni contar las dos obras como corroboraciones independientes.'),
 'W1967195989':('COMPARACION_CONTROL','cotejo-texto-r4-tanda-03-20261220.md','WOA 2009, fig. 6 y descripción de despacho/sesión','Identidad autenticada, rol activo y despacho de la aplicación son elementos distintos.','Aplicación derivada de powerJava; no confirma por sí sola la edición ACM ni prueba acto real.'),
 'W2324096654':('COMPARACION_CONTROL','cotejo-texto-r4-tanda-03-20261220.md','Oragent 2012, pp. 2923–2936, §3.2.1','Pertenencia a grupo y transiciones asumir/dejar/activar/desactivar rol.','Misma familia técnica que OragentL; conservar ambos DOI sin doble corroboración.'),
 'W2325923102':('COMPARACION_CONTROL','cotejo-texto-r4-tanda-03-20261220.md','DR 2011, pp. 2020–2035, §§3.1.1–3.1.3','Separación entre objeto fuente y objeto rol durante creación y reenvío de mensajes.','Delegación de software no equivale a representación legal ni prueba acto de negocio.'),
 'W4317615175':('COMPARACION_CONTROL','cotejo-texto-r4-tanda-03-20261220.md','copia de autor, §§4.1.1 y 4.1.4, figs. 3 y 6','Puesto, titular y rol desempeñado se distinguen; participación en transformación es componente de evento.','Copia con paginación provisional; no afirmar identidad página a página con edición final.'),
 'W4390098418':('CONTEXTO','cotejo-texto-r4-tanda-03-20261220.md','publicación/artefacto editorial p. 634','Distingue tipos de individuos y tipos de tipos.','Una página es la publicación registrada; no aporta regla de asignación, facultad ni ejercicio.'),
 'W7214353445':('CONTEXTO','cotejo-texto-r4-tanda-03-20261220.md','arXiv:2609.28810v1, §§1–2, ejemplo 1, fig. 1','Distingue subtipado/clasificación entre niveles (tipo y metatipo).','No aporta mecanismo comparable de asignación contextual, facultad o ejercicio.'),
 'W4417539639':('COMPARACION_CONTROL','cotejo-texto-r4-tanda-03-20261220.md','arXiv:2506.17085v2, §§2.1–2.3 y 4, elucidaciones 1–2, defs. 7–8','Distingue disposición, rol, portador, concretización y proceso de realización.','Propuesta de cambio de BFO; no representa BFO 2020 vigente ni mandato.'),
}
FIELDS=['id_openalex','doi_normalizado','titulo','procedencia_r4','evidencia_previa','fuente_y_localizador','mecanismo','dictamen','limite_o_faltante','decision_inclusion']
def read(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def build(inv,add):
 pending=[r for r in inv if r['cribado_aditivo_r4']=='P' and r['estado_reutilizacion']=='SIN_DECISION_ETAPA2_MAIN']
 if len(pending)!=35 or len({r['id_openalex'] for r in pending})!=35:raise ValueError('la cola P pendiente no suma 35 IDs únicos')
 aid={r['openalex_id']:r for r in add}
 out=[]
 for r in pending:
  ident=r['id_openalex']; a=aid.get(ident)
  if not a:raise ValueError(f'{ident}: falta fila en cribado aditivo')
  if ident in REVIEW:
   status,source,locator,mechanism,limit=REVIEW[ident]
   evidence=f"{a['base_evidencia']}; recibo {a['recibo_resumen']}"
   decision='NO_NUEVA_I; evidencia para comparación/control' if status=='COMPARACION_CONTROL' else 'NO_NUEVA_I; contextual'
  else:
   status='PENDIENTE_TEXTO';source='';locator='';mechanism='No se formula desde título/resumen.'
   evidence=f"{a['base_evidencia']}; recibo {a['recibo_resumen']}"
   limit='No hay texto completo ni pasaje verificable en los artefactos revisados; localizar manifestación y obtener páginas/secciones. Mantener P, no excluir por falta de acceso.'
   decision='SIN_DECISION; no inclusión ni exclusión temática'
  out.append({'id_openalex':ident,'doi_normalizado':r['doi_normalizado'],'titulo':r['titulo'],'procedencia_r4':r['apariciones_r4'],'evidencia_previa':evidence,'fuente_y_localizador':(source+' · '+locator).strip(' ·'),'mecanismo':mechanism,'dictamen':status,'limite_o_faltante':limit,'decision_inclusion':decision})
 if set(REVIEW)-{r['id_openalex'] for r in out}:raise ValueError('dictamen fijo no corresponde a la cola pendiente')
 return out
def main():
 paths=[INV,ADD]; hashes={p.name if p==INV else 'citas-entrantes-r4-20261220/'+p.name:sha(p) for p in paths}
 if hashes!=EXPECTED:raise ValueError('huellas de insumo no corresponden al corte')
 rows=build(read(INV),read(ADD))
 for name,change in [('omision',lambda x:x.pop()),('duplicacion',lambda x:x.append(dict(x[0])) )]:
  bad=[dict(x) for x in rows];change(bad)
  try:
   if len(bad)!=35 or len({r['id_openalex'] for r in bad})!=35:raise ValueError('detectado')
  except ValueError:continue
  raise ValueError('control negativo no detectado: '+name)
 with OUT.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=FIELDS,lineterminator='\n');w.writeheader();w.writerows(rows)
 from collections import Counter
 print('VERIFICADO:',len(rows),'P pendientes; dictámenes',dict(Counter(r['dictamen'] for r in rows)),'sin nueva inclusión; negativos omisión/duplicación detectados; huellas de insumos coinciden.')
if __name__=='__main__':main()
