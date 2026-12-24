#!/usr/bin/env python3
"""Adjudicación offline de 13 respuestas exactas; no consulta servicios."""
import csv,pathlib
PKG=pathlib.Path(__file__).resolve().parent
D=PKG/'consultas-dirigidas-openalex-13-20261223'
DEC={
'W137437123':('P','El resumen describe organizaciones virtuales como colecciones dinámicas de entidades, formaliza contratos por compromisos y analiza estructura/contingencias. Es un mecanismo organizativo-contractual potencialmente pertinente; no atribuye por sí solo mandato jurídico a una parte.','Texto completo exacto y pasajes que definan tipos de entidad/actor, compromisos, asignación y ejecución.','Sí'),
'W1498444112':('P','El artefacto evoluciona una taxonomía de roles y asigna agentes según rendimiento observado; el resumen califica los roles como descriptivos, no normativos. Mecanismo explícito de rol/asignación contextual.','Texto exacto para revisar criterios de asignación, temporalidad, reglas de evolución y límites entre rol descriptivo y autoridad.','Sí'),
'W1496126757':('P','Respuesta exacta confirma ID, DOI y título, pero no incluye resumen. El título orienta a agentes conscientes de la organización; no basta para exclusión ni inclusión.','Texto/resumen primario de la edición exacta; analizar estructura de organización, rol y asignación.','No'),
'W1485087672':('P','El resumen describe admisión a sociedades de agentes por evaluación de competencia, un Authority Agent que recibe rol solicitado y comprueba competencias/protocolos, y concesión de acceso. Mecanismo explícito de rol, autoridad y contexto.','Texto exacto para distinguir solicitud, asignación del rol, acceso, protocolo y alcance de la autoridad.','Sí'),
'W1554807277':('P','El resumen ofrece un modelo formal que contrasta interacciones, estructura organizativa y coordinación; pertinencia potencial para relaciones organización/agente, sin especificar por sí solo un rol de parte.','Texto completo exacto y pasajes con definiciones del modelo, participantes, restricciones, autoridad y ejercicio.','Sí'),
'W1564001577':('P','Respuesta exacta confirma ID, DOI y título, pero no incluye resumen. El título menciona gestión contextual de interacciones y organizaciones dinámicas; queda pendiente.','Texto/resumen primario exacto; comprobar qué contexto altera organización e interacción.','No'),
'W1574699459':('P','El resumen define modos de comportamiento mediante roles que componentes pueden adoptar dinámicamente, con autómatas de adaptación y gestor HELENA. Mecanismo técnico directo de rol contextual.','Texto exacto para extraer condición de adopción, transición, persistencia y relación entre componente y rol.','Sí'),
'W1594773397':('P','Respuesta exacta confirma ID, DOI y título, pero no incluye resumen. El título apunta a modelado/navegación de datos por roles; falta inspección de mecanismo.','Texto/resumen primario exacto, definiciones y pasajes de relación rol-entidad y navegación.','No'),
'W1597487941':('P','Respuesta exacta confirma ID, DOI y título, pero no incluye resumen. El título trata agentes en contexto organizativo; mantener pendiente.','Texto/resumen primario exacto y pasajes que indiquen si hay asignación, autoridad o solo diseño de agentes.','No'),
'W1677686081':('P','El resumen en español presenta ROMAS para sistemas multiagente normativos, con entidades con derechos/deberes/restricciones y roles/organizaciones dentro de estructura social formal; formaliza normas/contratos y procesos. Evidencia directa de mecanismo, no sustituye lectura textual ni prueba atribución jurídica general.','Texto de tesis para distinguir participante, rol, organización, norma, contrato, autoridad y cumplimiento; localizar capítulos/páginas.','Sí'),
'W1711794216':('P','El resumen formaliza propiedades y disparadores de transiciones de una organización de agentes; menciona objetos estructurales, pero no precisa identidad de parte ni asignación de rol.','Texto completo exacto para identificar estructura, criterios de continuidad y si roles/capacidades afectan transiciones.','Sí'),
'W1502679004':('P','Respuesta exacta confirma ID, DOI y título, pero no incluye resumen. El título alude a dependencias en ejecución de actividades de contratos electrónicos; no adjudicar por el título.','Texto/resumen primario exacto; extraer participantes, actividad, compromiso/dependencia y condiciones de ejecución.','No'),
'W111219300':('P','Respuesta exacta confirma ID, DOI y título, pero no incluye resumen. El título apunta a patrones de interacción organizativa para tareas compartidas; conservar P.','Texto/resumen primario exacto, con definiciones de roles, miembros, tareas y transiciones.','No')}
def norm(v):
 v=(v or '').strip().lower()
 for p in ('https://doi.org/','http://doi.org/','https://dx.doi.org/','http://dx.doi.org/'):
  if v.startswith(p):v=v[len(p):];break
 return v.rstrip('/')
def main():
 rs=list(csv.DictReader(open(D/'resultados-13.csv',encoding='utf-8')))
 if len(rs)!=13 or {x['id_solicitado'] for x in rs}!=set(DEC):raise SystemExit('conjunto no es los 13 IDs autorizados')
 out=[]
 for r in rs:
  ident=r['id_solicitado']; decision,reason,missing,abstract_ok=DEC[ident]
  if r['http']!='200' or r['id_openalex_respuesta']!=f'https://openalex.org/{ident}':raise SystemExit('HTTP/ID no válido '+ident)
  if norm(r['doi_respuesta'])!=norm(r['doi_esperado']):raise SystemExit('DOI no coincide con captura '+ident)
  if r['titulo_respuesta']!=r['titulo_capturado']:raise SystemExit('título no coincide con captura '+ident)
  if (r['resumen_presente']=='sí')!=(abstract_ok=='Sí'):raise SystemExit('presencia del resumen no coincide con lectura '+ident)
  out.append({'id_openalex':ident,'doi':norm(r['doi_respuesta']),'titulo_exacto':r['titulo_respuesta'],'http':r['http'],'publication_date':r['fecha_publicacion'],'tipo':r['tipo'],'resumen_presente':r['resumen_presente'],'decision_e05':'P','etapa':'1; pasa a texto/lectura dirigida','lectura_del_resumen':reason,'evidencia_faltante':missing,'sha256_resumen_utf8':r['sha256_resumen_utf8'],'archivo_json':r['archivo_json'],'sha256_respuesta':r['sha256_respuesta'],'inicio_cdmx':r['inicio_cdmx'],'fin_cdmx':r['fin_cdmx'],'reintentos':'0'})
 with (D/'dictamenes-e05-13.csv').open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(out[0]),lineterminator='\n');w.writeheader();w.writerows(out)
 print('Dictámenes E-05:',len(out),'P conservadas;',sum(x['resumen_presente']=='sí' for x in out),'resúmenes; sin exclusiones nuevas.')
if __name__=='__main__':main()
