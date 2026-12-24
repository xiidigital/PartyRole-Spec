#!/usr/bin/env python3
"""Regenerate the homogeneous title-only re-screen matrix for Crossref-03 p2."""
import argparse, csv, hashlib, io, pathlib, sys
ROOT=pathlib.Path(__file__).parent
SOURCE=ROOT/'datos/crossref-03.csv'
DEFAULT=ROOT/'dictamen-titular-crossref03-p2.csv'
EXPECTED_SOURCE_SHA256='2de53767fc7305c8ed9fc800e399d594dc0f384b51f9db6a4f1260fc7fa12825'
RUBRIC_ID='TITULAR-AGENTE-ORG-MECANISMO-v1'
CRITERION=('P solo si el título nombra por sí mismo un mecanismo técnico/formal que organiza o conecta agentes/participantes mediante modelo organizativo, estructura, jerarquía, workflow/composición, coordinación, negociación, incentivos o control. '
           'D si el título es cercano a agentes, organización, ontología o identidad pero no explicita ese mecanismo: incertidumbre abierta, no exclusión. '
           'A si el título se centra en una aplicación, artefacto, dominio o tema social/fenomenológico y no presenta estructura de participantes. '
           'No usar resúmenes ni texto completo para decidir la etiqueta titular.')
P_REASONS={
 115:'El título nombra un modelo organizativo multiagente aplicado a contratación electrónica; el mecanismo de organización contractual está explícito.',
 126:'El título identifica arquitecturas multiagente como estructuras organizativas; estructura formal explícita.',
 127:'El título vincula interacciones multiagente con jerarquía organizativa; relación y estructura explícitas.',
 130:'El título identifica una capa de control de ejecución para sistemas organizativos multiagente; control explícito.',
 169:'El título nombra workflow basado en agentes y composición dinámica de procesos; mecanismo de composición explícito.',
 183:'El título nombra ontología de coordinación entre agentes en decisión distribuida; relación formal explícita.',
 189:'El título identifica negociación entre agentes en un sistema multiagente; mecanismo de interacción explícito aunque el ámbito sea transporte.',
 191:'El título identifica negociación integrativa en sistemas de agentes organizativos; mecanismo de interacción explícito.',
 194:'El título identifica mecanismos de incentivos en sistemas organizativos multiagente; mecanismo de participación explícito.',
 196:'El título identifica estructura organizativa multiagente, especificación y validación; mecanismo formal explícito.',
 200:'El título identifica control organizativo integrado en aprendizaje multiagente; mecanismo de control explícito.'}
A_FOCI={
 109:'mapeo de conflictos de valores mediante un agente de IA',113:'aplicación de un agente al juego Go',124:'relato de práctica profesional de cambio organizacional',125:'relato de práctica profesional de cambio organizacional',
 131:'análisis de datos para metas organizativas',132:'objetos de aprendizaje y estándar LOM',133:'generación automática de ontologías con perspectiva organizativa',134:'evolución dialéctica/creativa del desarrollo organizativo',135:'revisión filosófica de la cultura organizacional',136:'transferencia de conocimiento entre organizaciones',137:'modelo semántico de componentes organizativos y técnicos',138:'gestión del conocimiento y cuestiones filosóficas',139:'estatus moral de la corporación',140:'estatus moral de la corporación',
 141:'perfilado de usuarios en un servicio informativo personalizado',142:'gestión terminológica',143:'inventario de recursos',144:'recopilación de información',145:'agente de asistencia',146:'construcción de ontología de dominio para razonamiento',
 148:'transporte urbano de carga',149:'diseño colaborativo naval',150:'gestión energética de edificios',151:'sistema geográfico',152:'filtrado web',153:'gobierno de un buque',154:'sistema difuso en cascada',158:'coevolución de ontologías',160:'población de ontologías desde código',161:'similitud de ontologías para comunicación de software',162:'sistema de bicicletas compartidas',163:'clasificación de ondas respiratorias',165:'despliegue de plataforma JADE',167:'consulta federada',168:'shell de agente informativo',
 171:'minería web de viajes',172:'alineación estructural de ontologías para comunicación',173:'construcción/recomendación de ontologías',174:'enriquecimiento ontológico interlingüístico',176:'observatorio virtual',177:'rastreo de páginas con ontología de dominio',181:'recuperación de información',185:'consulta conjuntiva para comunicación entre agentes',186:'minería de datos y evolución de ontologías',188:'simulación de transporte'}
# All remaining ordinals are explicitly D: adjacent title vocabulary without a named role/participant mechanism.
FIELDS=['rubrica_id','pagina','ordinal','proveedor','consulta_literal','id_proveedor','doi','titulo','anio','autor_inicial','etiqueta_original','dictamen_titular','cambio_vs_original','criterio_aplicado','motivo_titular_por_fila','aporte_al_numerador_titular','texto_completo_usado','referencias_comentarios_previos','estado','fuente']

def render():
 data=SOURCE.read_bytes()
 if hashlib.sha256(data).hexdigest()!=EXPECTED_SOURCE_SHA256:raise ValueError('hash del CSV de entrada cambió; no regenerar contra otro corte')
 with SOURCE.open(encoding='utf-8-sig',newline='') as f: all_rows=list(csv.DictReader(f))
 rows=[r for r in all_rows if r['pagina']=='2']
 if len(all_rows)!=200 or len(rows)!=100:raise ValueError(f'entrada requiere 200 filas y p2 completa de 100; observado {len(all_rows)}/{len(rows)}')
 by={int(r['ordinal']):r for r in rows}
 if set(by)!=set(range(101,201)):raise ValueError('ordinales p2 deben ser exactamente 101–200')
 old={lab:sum(r['clasificacion']==lab for r in rows) for lab in ('PERTINENTE_TITULO','DUDOSO_TITULO','AJENO_TITULO')}
 if old!={'PERTINENTE_TITULO':7,'DUDOSO_TITULO':83,'AJENO_TITULO':10}:raise ValueError(f'etiquetas originales no son 7/83/10: {old}')
 pset=set(P_REASONS); aset=set(A_FOCI); dset=set(by)-pset-aset
 if len(pset)!=11 or len(aset)!=45 or len(dset)!=44 or pset&aset or pset|aset|dset!=set(by):
  raise ValueError(f'partición inválida P/D/A={len(pset)}/{len(dset)}/{len(aset)}')
 out=[]
 for n,r in sorted(by.items()):
  label='PERTINENTE_TITULO' if n in pset else ('AJENO_TITULO' if n in aset else 'DUDOSO_TITULO')
  original=r['clasificacion']
  change='sin cambio' if original==label else f'{original}→{label}'
  previously_proposed={115,118,126,127,130,190,191,196,199,200}
  original_p={147,155,156,164,169,183,184}
  comments=('https://github.com/xiidigital/PartyRole-Spec/pull/240#issuecomment-7879597501' if n in previously_proposed else ('https://github.com/xiidigital/PartyRole-Spec/pull/240#issuecomment-7879964662' if n in original_p else ''))
  if n in pset:reason=P_REASONS[n]
  elif n in aset:reason=f'El título se centra en {A_FOCI[n]}; no formula mecanismo de estructuración de participantes, asignación de roles o control de actuación.'
  else:reason=f'El título «{r["titulo"]}» menciona un dominio o artefacto cercano a agentes/ontología/organización, pero no explicita por sí mismo quién participa, qué rol ocupa ni un mecanismo de asignación, jerarquía, coordinación, negociación o control; se mantiene D por incertidumbre y no se excluye.'
  out.append({'rubrica_id':RUBRIC_ID,'pagina':r['pagina'],'ordinal':str(n),'proveedor':r['proveedor'],'consulta_literal':r['consulta_literal'],'id_proveedor':r['id_proveedor'],'doi':r['doi'],'titulo':r['titulo'],'anio':r['anio'],'autor_inicial':r['autor_inicial'],'etiqueta_original':original,'dictamen_titular':label,'cambio_vs_original':change,'criterio_aplicado':CRITERION,'motivo_titular_por_fila':reason,'aporte_al_numerador_titular':'sí' if label=='PERTINENTE_TITULO' else 'no','texto_completo_usado':'no','referencias_comentarios_previos':comments,'estado':'DICTAMEN_UNIFORME_NO_ADJUDICADO','fuente':'datos/crossref-03.csv'})
 buf=io.StringIO(newline='');w=csv.DictWriter(buf,fieldnames=FIELDS,lineterminator='\n');w.writeheader();w.writerows(out)
 return buf.getvalue(),old,{'P':len(pset),'D':len(dset),'A':len(aset)}

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--output',type=pathlib.Path,default=DEFAULT);args=ap.parse_args()
 try: rendered,old,new=render()
 except ValueError as exc:print(f'ERROR: {exc}',file=sys.stderr);return 1
 args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(rendered,encoding='utf-8',newline='')
 print(f'DICTAMEN reproducido: p2=100 filas; original 7/83/10; rúbrica uniforme P/D/A={new["P"]}/{new["D"]}/{new["A"]}; numerador 11/100; E-05 si se adoptara: no parar p2 (<10% no se cumple). Corte histórico no adjudicado ni alterado.')
 return 0
if __name__=='__main__':raise SystemExit(main())
