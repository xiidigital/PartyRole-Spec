#!/usr/bin/env python3
"""Render a separate, non-adjudicated title-stop sensitivity from fixed rows."""
import argparse, csv, io, pathlib, sys
ROOT=pathlib.Path(__file__).parent
SOURCE=ROOT/'datos/crossref-03.csv'
OUTPUT=ROOT/'sensibilidad-parada-crossref03-p2.csv'
TITLE_ORIGINAL='Título con mecanismo formal/modelo ontológico y concepto del alcance con transferencia plausible; decisión titular heredada.'
TITLE_CANDIDATE='El título nombra organización de agentes junto con estructura, jerarquía, e-contratación, negociación o control de ejecución; señal candidata, no evidencia de autoridad jurídica o ejercicio.'
BASE='https://github.com/xiidigital/PartyRole-Spec/pull/240#issuecomment-'
proposals={
 115:('MULTI-AGENT ORGANIZATIONAL MODEL FOR eCONTRACTING','El título nombra modelo organizativo para eContracting; contraste técnico candidato. El pasaje p.491 citado sobre especificación/instancia no pudo reabrirse en el cotejo posterior.','pasaje localizado pero no reproducido en comprobación posterior; ficha editorial confirma sanciones/obligaciones/permisos, no cuenta como cotejo a texto','7879597501;7879819887;7879964662;7880328578'),
 118:('Organizational Principles for Multi-Agent Architectures','El título vincula principios organizativos y arquitectura multiagente.','resumen del capítulo pp.9–41 menciona asignación de trabajos a agentes y reasignación de responsabilidades; no se registra lectura de texto completo','7879597501;7880328578'),
 126:('Multi-Agent Architectures as Organizational Structures','El título propone arquitectura multiagente como estructura organizativa.','resumen editorial sobre dependencias y delegación; no se registra cotejo de texto completo','7879597501;7879964662'),
 127:('Multi-Agent Interactions under Organizational Hierarchy','El título nombra interacción multiagente bajo jerarquía organizativa.','sin comprobación textual equivalente reportada','7879597501'),
 130:('An Agent Execution Control Layer for Organizational Multi-Agent Systems','El título nombra control de ejecución en sistema multiagente organizativo.','sin comprobación textual equivalente reportada','7879597501'),
 190:('AOPOA - Organizational Approach for Agent Oriented Programming','El título nombra enfoque organizativo para programación orientada a agentes.','cotejo reproducido: diseño agrupa tareas en roles, distingue protocolos e instancia agentes al final; no prueba ejercicio efectivo','7879597501;7879819887'),
 191:('Integrative negotiation in complex organizational agent systems','El título nombra negociación integrativa en sistemas de agentes organizativos.','sin comprobación textual equivalente reportada','7879597501'),
 196:('Multi-Agent Organizational Structure: specification and validation','El título nombra estructura organizativa multiagente, especificación y validación.','cotejo reproducido: relación agente–rol muchos-a-muchos y autorizaciones en redes de Petri; simulación no acredita ejercicio real','7879597501;7879819887'),
 199:('Adaptive organizational changes in agent-oriented methodologies','El título nombra cambios organizativos adaptativos en metodologías orientadas a agentes.','sin comprobación textual equivalente reportada','7879597501'),
 200:('Integrating organizational control into multi-agent learning','El título nombra control organizativo integrado en aprendizaje multiagente.','sin comprobación textual equivalente reportada','7879597501'),
}

TEXT_STATUS={
 115:'pasaje localizado, no reproducido al recotejar; ficha editorial no equivale a texto completo',
 118:'resumen de capítulo; sin lectura completa reportada',
 126:'resumen editorial únicamente; sin texto completo reportado',
 127:'sin comprobación textual reportada',
 130:'sin comprobación textual reportada',
 190:'cotejo de texto completo reproducido; no acredita ejercicio real',
 191:'sin comprobación textual reportada',
 196:'cotejo de texto completo reproducido; simulación no acredita ejercicio real',
 199:'sin comprobación textual reportada',
 200:'sin comprobación textual reportada',
}

original_p={
 147:'El título nombra enfoque ontológico aplicado a ingeniería de sistemas multiagente; la etiqueta P histórica se conserva.',
 155:'El título nombra entorno operativo multiagente guiado por ontología; la etiqueta P histórica se conserva.',
 156:'El título vincula ontología de dominio con modelado de servicios orientado a agentes; la etiqueta P histórica se conserva.',
 164:'El título nombra sistema diagnóstico multiagente basado en ontología para gestión empresarial; la etiqueta P histórica se conserva.',
 169:'El título nombra ontología de workflow basada en agentes y composición dinámica de procesos; contraste plausible, no evidencia de asignación/ejecución.',
 183:'El título nombra ontología de coordinación para decisión distribuida basada en agentes; contraste plausible, no evidencia de asignación/ejecución.',
 184:'El título nombra ontología para ingeniería de dominio y aplicación multiagente; la etiqueta P histórica se conserva.'}
TEXT147='Cotejo reportado pp.46, 51–52: distingue Agent, Role y Action y separa tutor humano del agente que asume funciones en el modelo; no acredita acto registrado.'
TEXTNOT='No se reporta cotejo textual equivalente para este P original.'

def render():
 with SOURCE.open(encoding='utf-8-sig',newline='') as f: all_rows=list(csv.DictReader(f))
 rows=[r for r in all_rows if r['pagina']=='2']
 if len(all_rows)!=200 or len(rows)!=100: raise ValueError(f'Crossref-03 debe conservar 200 filas totales y 100 en p2; observado {len(all_rows)}/{len(rows)}')
 by={int(r['ordinal']):r for r in rows}
 if set(by)!=set(range(101,201)): raise ValueError('ordinales fijados de p2 no son 101–200')
 counts={label:sum(r['clasificacion']==label for r in rows) for label in ('PERTINENTE_TITULO','DUDOSO_TITULO','AJENO_TITULO')}
 if counts!={'PERTINENTE_TITULO':7,'DUDOSO_TITULO':83,'AJENO_TITULO':10}: raise ValueError(f'conteo original p2 no es 7/83/10: {counts}')
 original_ids={n for n,r in by.items() if r['clasificacion']=='PERTINENTE_TITULO'}
 if original_ids!={147,155,156,164,169,183,184}: raise ValueError('los siete P originales no coinciden con el corte fijado')
 if any(by[n]['clasificacion']!='DUDOSO_TITULO' for n in proposals): raise ValueError('una de las diez candidatas no era D original')
 fields=['pagina','ordinal','proveedor','consulta_literal','id_proveedor','doi','titulo','anio','autor_inicial','etiqueta_titular_original','propuesta_titular','grupo','criterio_titular_literal','rastro_decision_titular','evidencia_texto_completo_estado','evidencia_texto_completo_resumen','texto_completo_suma_al_numerador_titular','referencias_comentarios','archivo_origen']
 output=[]
 for n in sorted(original_ids|set(proposals)):
  r=by[n]
  if n in original_ids:
   if n==147: ev,detail,refs='cotejo textual reportado; separado de decisión titular',TEXT147,'7879964662'
   else: ev,detail,refs='sin cotejo textual equivalente reportado; etiqueta titular heredada sin cambios','No se reporta comprobación de texto completo comparable para este P original.','7879964662'
   row_crit=TITLE_ORIGINAL; rationale=original_p[n]; proposed='PERTINENTE_TITULO';group='P original conservada';textstate=ev
  else:
   title,rationale,detail,comment_ids=proposals[n]
   if r['titulo']!=title: raise ValueError(f'título de origen cambiado en #{n}')
   row_crit=TITLE_CANDIDATE;refs=comment_ids;proposed='PERTINENTE_TITULO';group='D→P propuesto, no adjudicado';textstate=TEXT_STATUS[n]
  row={'pagina':r['pagina'],'ordinal':str(n),'proveedor':r['proveedor'],'consulta_literal':r['consulta_literal'],'id_proveedor':r['id_proveedor'],'doi':r['doi'],'titulo':r['titulo'],'anio':r['anio'],'autor_inicial':r['autor_inicial'],'etiqueta_titular_original':r['clasificacion'],'propuesta_titular':proposed,'grupo':group,'criterio_titular_literal':row_crit,'rastro_decision_titular':rationale,'evidencia_texto_completo_estado':textstate,'evidencia_texto_completo_resumen':detail,'texto_completo_suma_al_numerador_titular':'no','referencias_comentarios':';'.join(BASE+x for x in refs.split(';')),'archivo_origen':'datos/crossref-03.csv'}
  output.append(row)
 buf=io.StringIO(newline='');w=csv.DictWriter(buf,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerows(output)
 return buf.getvalue(),counts

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--output',type=pathlib.Path,default=OUTPUT);args=ap.parse_args()
 try: text,counts=render()
 except ValueError as e: print(f'ERROR: {e}',file=sys.stderr);return 1
 args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(text,encoding='utf-8',newline='')
 print(f'PROPUESTA reproducida: 100 filas de origen p2; original P/D/A={counts}; 7 P originales + 10 candidatas D→P; sensibilidad 17/100, no adjudicada.')
 return 0
if __name__=='__main__':raise SystemExit(main())
