#!/usr/bin/env python3
"""Adenda reproducible: adjudicación E1 titular y prioridad de 37 mecanismos R5."""
import csv, hashlib, json
from pathlib import Path
R=Path(__file__).resolve().parent
ROOT=R.parents[3]

def read(path):
    with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()

# E-05 ante duda manda a texto. Estos títulos no afirman un mecanismo transferible
# ni fijan objeto/unidad con suficiente precisión para E1, por lo que quedan P.
OPEN={
'W3183471112':'La colaboración en sistemas ciberfísicos puede usar agentes/roles estructurados; el título no basta para separar ejecución de software de modelo de parties.',
'W4411614679':'La relación entre personas mayores y sus apoyos puede involucrar parties/roles; faltan resumen y definiciones para resolverla.',
'W4413680168':'Un marco colectivo de evaluación puede asignar funciones a participantes; no se conoce la estructura ni si es conceptual o solo procedimental.',
'W4415369499':'Una taxonomía de startups puede clasificar tipos de parties; el título no permite saber si modela entidades o solo categorías empíricas.',
'W7167806904':'El marco desde perspectiva del trabajador podría formalizar relaciones de plataforma; el título con lente de género no demuestra ni descarta un mecanismo transferible.',
'W7197011458':'El diálogo social nombra interacción entre trabajadores y organizaciones; sin resumen no se puede saber si formula relaciones/roles o solo recomienda política.'}

# Orden por impacto potencial en identidad/tipos de parties, relaciones organizacionales,
# asignación, autoridad/obligación y, después, mecanismos de agentes/servicios.
CORE_DIRECT={'W1751493610','W2792930145','W7208725494','W80044280','W2008588182','W2066516484','W115226266','W2075514678','W1591703124','W2257198024','W4243668134','W54407795','W2222225726','W1598846611','W2110775909','W3011860000','W4416361313','W4406052262'}
CORE=[
('W1751493610','Identidad de party','Contrastar organización con persona jurídica; resolver si son parties distintas, identidad colectiva o niveles relacionados.','Resumen que identifique entidades/relaciones; si lo confirma, texto con definición y pasaje.','Cambiaría la separación de party individual/colectiva y las condiciones de identidad.','Núcleo: comparación directa. No sustituye evidencia jurídica normativa.'),
('W2792930145','Relaciones jurídicas','Identificar sujetos/posiciones y tipos de relación jurídica.','Resumen de clases y relaciones; pasaje de texto si sostiene un mecanismo.','Podría precisar party, posición/rol jurídico y extremos de una relación.','Núcleo. Sin fusionar con la aplicación W7239533292.'),
('W7239533292','Aplicación de UFO-L','Comprobar cómo el núcleo legal se aplica entre dominios.','Resumen y pasaje de aplicación que nombre clases y mapping.','Podría corroborar o limitar transferencia del núcleo jurídico a contabilidad.','Contexto de aplicación; no sustituye definición del núcleo.'),
('W7208725494','Ontologías jurídicas','Fijar versión del entregable y entidades/relaciones legales incluidas.','Resumen/versionado del entregable; sección/cláusula de clases y relaciones.','Podría aportar tipos de actor, posición u obligación con versión fija.','Núcleo si el artefacto define estructura; identidad editorial ya localizada.'),
('W80044280','Requisitos jurídicos','Determinar si Nomos asigna obligaciones a titulares identificados.','Resumen y pasaje de modelo de requisito, titular, autoridad y rol.','Podría distinguir party obligada, capacidad/rol y requisito.','Núcleo; falta demostrar vínculo formal y alcance.'),
('W2008588182','Ontología empresarial','Precisar elementos constitutivos de empresa/party y sus relaciones.','Resumen y definición/pasaje de entidades, actor y vínculo.','Podría afectar identidad organizacional y composición.','Núcleo; no presumir que toda entidad empresarial sea party.'),
('W2066516484','Estrategia y operación empresarial','Ver si las relaciones conectan niveles de party/organización con funciones.','Resumen y pasaje de relación estratégica-operativa.','Podría aportar relación entre roles organizacionales y procesos.','Núcleo si las categorías son explícitas; no bastan relaciones genéricas.'),
('W115226266','Business modelling/arquitectura','Identificar constructos puente entre modelo empresarial y arquitectura.','Resumen y pasaje que defina actor, organización, rol o correspondencia.','Podría justificar una relación entre business party/rol y arquitectura.','Núcleo comparativo; no atribuir interoperabilidad sin pasaje.'),
('W2075514678','Organización de agentes','Revisar membresía y funciones en Oragent.','Resumen y pasaje sobre organización, miembro, rol y ejecución.','Podría aclarar asignación de rol dentro de organización de agentes.','Núcleo de agente; la ejecución de software no acredita acto real.'),
('W1591703124','Interoperabilidad multiagente organizacional','Ver si la ingeniería dirigida por modelos define organizaciones, miembros y roles.','Resumen; pasaje/metamodelo con tipos de agente y relaciones organizativas.','Podría afectar estructura de parties/agentes y reglas de interoperabilidad.','Núcleo técnico; distinguir agentes autónomos simulados de parties jurídicas.'),
('W2257198024','Organizaciones escalables de agentes','Comprobar entidad organizacional, membresía y reglas de escalado.','Resumen y pasaje de estructura/membresía/roles.','Podría aportar composición, delegación o asignación contextual.','Contexto de agentes; no se requiere junto con cada variante algorítmica.'),
('W4243668134','AOR y procesos orientados a agentes','Precisar constructos AOR y eventos/procesos vinculados.','Resumen y pasaje que defina actor, relación y compromiso/acción.','Podría aportar diferencias entre actor, acción y relación.','Núcleo conceptual de software; no prueba ejecución extracomputacional.'),
('W54407795','Object-Role Model','Ver qué adopta de ORM y cómo pasa de causalidad a objetos/roles.','Resumen; sección de definiciones y diagrama/pasaje ORM.','Podría precisar portador, tipo de rol y estructura relacional.','Núcleo conceptual; no asumir equivalencia con PartyRole.'),
('W2222225726','Roles funcionales/semánticos','Determinar portador, relación y condiciones de ambos tipos de rol.','Resumen y pasaje definitorio del lenguaje de modelado.','Podría introducir distinción formal entre rol funcional y semántico.','Núcleo; sin DOI confirmado, cotejar obra por título/autor/año.'),
('W1598846611','Roles como affordances','Ver si rol es propiedad/relación de objetos o asignación contextual.','Resumen y definición/pasaje de affordance y portador.','Podría cambiar si rol es relación, capacidad o función contextual.','Núcleo conceptual; no transferir metáfora sin definición formal.'),
('W2110775909','Lenguaje basado en modelo de roles','Revisar sintaxis/semántica de rol y sujeto de ejecución.','Resumen y pasaje/gramática de rol, asignación y ejecución.','Podría precisar rol tipado, asignado o ejecutado.','Núcleo de lenguaje; ejecución de programas no prueba autoridad real.'),
('W3011860000','ROP en entorno distribuido','Separar roles, objetos y permisos en OBAC.','Resumen y regla/pasaje que vincule role-object-permission con actor.','Podría precisar asignación, permisos y sujeto de autorización.','Núcleo técnico contextual; no equiparar permiso de software con autoridad jurídica.'),
('W7141548799','Identidad autosoberana','Revisar identidad, credenciales y participación de party.','Resumen y pasaje de sujeto/credencial/vínculo; full text si hay mecanismo.','Podría distinguir identificador, identidad y credencial de party.','Comparador cercano; solo núcleo si formaliza party y relación, no autenticación aislada.'),
('W4414985106','Conocimiento en organizaciones','Determinar si “quién sabe qué” modela party/capacidad/rol o solo recuperación.','Resumen y pasaje de entidades, capacidades y vínculo.','Podría aportar tipos de capacidad o rol organizacional.','Contexto; no imprescindible si solo evalúa consultas.'),
('W4416361313','Responsabilidad y supervisión humana','Ver si formaliza asignación de responsabilidad, sujeto y supervisión.','Resumen; pasaje de entidades/obligaciones/asignación y límites.','Podría distinguir responsable, supervisor y ejercicio.','Núcleo condicional; no inferir responsabilidad jurídica desde requisitos.'),
('W7197693621','Vendedor participante de plataforma','Comprobar si “seller participant” es tipo/rol asignado a una party.','Resumen y definición/pasaje de seller, participant, plataforma y asignación.','Podría aclarar tipo de party frente a rol/contexto.','Comparador contextual; título no acredita metamodelo formal.'),
('W4416414570','Intermediarios DeFi','Separar intermediario como tipo de party de arquetipo conductual.','Resumen y definición/pasaje de participantes, intermediación y taxonomy.','Podría aportar tipos de participantes; si solo arquetipos, no cambia modelo.','Contexto, no indispensable si es taxonomía conductual.'),
('W4417170182','Equipos humano–IA','Determinar actores, roles asignados y responsabilidades en teaming.','Resumen; pasaje del árbol de comportamiento y asignación de funciones.','Podría aportar roles de agente y distinguir agente artificial de party real.','Comparador técnico; no atribuir acto ni autoridad jurídica.'),
('W7242604840','Gemelo digital multiagente','Precisar qué entidades son agentes y cómo se relacionan con infraestructura.','Resumen y esquema/pasaje de agentes, organizaciones y enlaces.','Podría aportar tipos/relaciones de agentes en infraestructura.','Contexto técnico; no sustituye modelo de party de negocio.'),
('W1975495902','Colaboración en groupware','Identificar participantes y estructura formal de interacción.','Resumen; pasaje de entidades, colaboración y relación.','Podría modelar participantes/roles de trabajo.','Contexto; valorar si reitera W2148584286.'),
('W2148584286','Trabajo/productos colaborativos','Precisar participantes, funciones y relación con productos.','Resumen y definición/diagrama de actores, funciones y productos.','Podría separar party, actividad y producto en colaboración.','Comparador; posible solapamiento temático con W1975495902, no identidad.'),
('W1967415000','Role mining contextual','Comprobar si roles se asignan a usuarios/parties o a perfiles de recomendación.','Resumen; solo si estructura explícita, texto con regla de mining/asignación.','Podría contrastar rol asignado versus segmento latente/recomendación.','Contexto algorítmico; no esencial para el núcleo Party–Role.'),
('W1987823353','Role mining para recomendación','Distinguir role como perfil de recomendación de rol de party.','Resumen; regla de minería y sujeto de asignación si promete estructura.','Podría delimitar rol computado frente a rol organizacional.','Contexto; probable redundancia conceptual con el grupo de role mining.'),
('W2022138333','Role mining con MapReduce','Ver si el escalado conserva semántica de rol o solo clusterización.','Resumen; sección del algoritmo/representación si el resumen confirma rol formal.','Podría dar contraejemplo de rol latente sin party.','Contexto técnico; no prioritario frente a una obra representativa del grupo.'),
('W2029781600','Recomendación contextual basada en roles','Identificar qué entidad porta el rol y si es asignación o etiqueta.','Resumen; modelo/diagrama de sujeto, contexto y rol si explícito.','Podría separar rol contextual de preferencia algorítmica.','Contexto; variante de recomendación, no prueba independiente del núcleo.'),
('W2523020607','Role mining en cluster','Ver si actor, rol y contexto son tipos/relaciones explícitos.','Resumen; regla de role mining/asignación si el resumen confirma mecanismo.','Podría comparar implementación eficiente con W1967415000/W1987823353.','Contexto técnico; redundancia potencial por familia de recomendación.'),
('W2606728753','Actualización de roles contextuales','Aclarar persistencia/intervalo y cambio de asignación.','Resumen; regla de actualización, portador y contexto/tiempo.','Podría aportar vigencia temporal de roles computados.','Contexto; conceptual duplicación posible con W4246608295, IDs/DOI distintos.'),
('W2776146009','Actualización contextual para IoT','Ver si el rol cambia para una party/dispositivo o para perfil de servicio.','Resumen; regla temporal y sujeto de asignación.','Podría precisar actualización/vigencia, si el actor es una party.','Contexto IoT; no sumar como obra equivalente a otras variantes.'),
('W4246608295','Actualización de roles contextuales (capítulo)','Confirmar edición/relación con W2606728753 y quién porta el rol.','Resumen del capítulo y metadatos editoriales; texto solo si aporta distinción no duplicada.','Podría corroborar o diferenciar el mecanismo de actualización contextual.','Posible duplicación conceptual con W2606728753; no fusionar por título, DOI distinto.'),
('W1835068889','Descubrimiento jurídico ontológico','Ver si la ontología descubre relaciones/sujetos o solo clasifica textos legales.','Resumen y pasaje de representación de sujetos, relaciones y regla de descubrimiento.','Podría aportar extracción/descubrimiento de parties o posiciones.','Contexto jurídico; la inferencia automática no sustituye el modelo de identidad.'),
('W2181673868','Fenómenos colectivos','Determinar si el colectivo tiene miembros, identidad y roles formalizados.','Resumen con constructos; texto y pasaje si el resumen confirma un modelo estructurado.','Podría afectar party colectiva, membresía y participación.','Contexto conceptual; no indispensable si no define relaciones/identidad.'),
('W4406052262','Relationalism y ontología organizacional','Comprobar si la vista relacional define entidades, organización y relaciones constitutivas.','Resumen y pasaje que defina los relata y la relación organizacional.','Podría cambiar si la relación es ontológicamente primaria o depende de entidades ya tipadas.','Núcleo conceptual, con límite filosófico; transferencia requiere mapping explícito.')]

EVAL=read(R/'evaluacion-titular-integral-r5.csv')
DISP=read(R/'disposicion-editorial-r5.csv')
SCREEN=read(R/'cribado-r5.csv')
bydisp={x['citante_id']:x for x in DISP}
byeval={x['citante_id']:x for x in EVAL}
screen={x['citante_id']:x for x in SCREEN}
screen_locs={}
for row in SCREEN: screen_locs.setdefault(row['citante_id'],[]).append(f"{row['semilla_id']}:p{row['pagina']}:o{row['ordinal']}")
assert sum(x['decision_titular_aditiva']=='E1_PROPUESTA_TITULAR' for x in EVAL)==66
expected_mechanisms={x['citante_id'] for x in DISP if x['disposicion_editorial']=='MECANISMO_TECNICO_POTENCIAL'} | {x['citante_id'] for x in EVAL if x['decision_titular_aditiva']=='P_TITULAR_A_RESUMEN'}
assert len(OPEN)==6 and len(CORE)==37 and len({x[0] for x in CORE})==37 and {x[0] for x in CORE}==expected_mechanisms

adjud=[]
for cid in sorted(x['citante_id'] for x in EVAL if x['decision_titular_aditiva']=='E1_PROPUESTA_TITULAR'):
    x=byeval[cid]; d=bydisp[cid]; s=screen[cid]
    if cid in OPEN:
        decision='P_ABIERTA_E05_ANTE_DUDA'
        rationale=OPEN[cid]
        next_piece='Resumen textual de la edición identificada; si no resuelve sujeto y mecanismo, texto con pasaje localizado.'
        conclusion='No se formaliza E1: E-05 ordena pasar a texto cuando el título deja duda.'
    else:
        decision='E1_ETAPA1_ADJUDICADA_E05'
        rationale=x['motivo_titular']
        next_piece='No se exige PDF para E1 en etapa 1; conservar localizador y razón. Si aparece contraevidencia textual en una etapa posterior, reabrir con pasaje.'
        conclusion='El título identifica expresamente otro objeto/domino o tipo de publicación y no ofrece mecanismo party–role; E1 es admisible en etapa 1 por título/metadatos.'
    adjud.append({'id':cid,'doi_confirmado_en_registro':d['doi'],'titulo_exacto':d['titulo'],'autor_inicial':d['autor_inicial'],'anio':d['anio'],'localizador_r5':' ; '.join(screen_locs[cid]),'decision_historica_r5':s['decision_titular'],'propuesta_aditiva_previa':x['decision_titular_aditiva'],'dictamen_aditivo_e05':decision,'evidencia_admitida':'Título/metadatos del registro exacto; no se usó resumen ni texto completo. E-05 §Decisiones y control, protocolo-investigacion.md §§89–100.','causa_y_razonamiento':rationale,'consecuencia':conclusion,'pieza_minima_siguiente':next_piece,'limite':'Capa aditiva de etapa 1; no cambia el CSV de cribado ni la selección oficial; no es inclusión.'})

with (R/'adjudicacion-e1-titular-e05-r5.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(adjud[0]),lineterminator='\n');w.writeheader();w.writerows(adjud)

short=[]
for rank,(cid,mechanism,impact,piece,result,relation) in enumerate(CORE,1):
    d=bydisp.get(cid,{})
    e=byeval.get(cid,{})
    short.append({'orden':rank,'id':cid,'doi_si_consta':d.get('doi',''),'titulo_exacto':d.get('titulo',''),'clase_de_entrada':d.get('disposicion_editorial',''),'propuesta_titular':e.get('decision_titular_aditiva',''),'mecanismo_a_verificar':mechanism,'impacto_posible_en_parties_y_roles':impact,'pieza_minima_y_locator_requerido':piece,'resultado_que_cambiaria':result,'valor_para_modelo':'directo; prioridad de núcleo si el resumen confirma el mecanismo' if cid in CORE_DIRECT else 'contexto/comparación; no es requisito adquirir junto con todos los pares de su familia','prioridad_y_limite':relation})
with (R/'prioridad-37-mecanismos-r5.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(short[0]),lineterminator='\n');w.writeheader();w.writerows(short)

PREVIOUS_MISSING={'W1577370705','W2213201536','W2019546779','W2130485792','W2171475148','W4387492937','W4400020954','W4385073874','W4311858218','W4405376743','W7140189198','W4319881075','W3199651620','W2145906432','W2160536524'}
prior_path=ROOT/'registro-investigacion/replicacion/fase-1-roles/revision-preintegracion-20261221.md'
pilot_path=ROOT/'registro-investigacion/piloto.csv'
r5_summary=json.loads((R/'resumen-r5.json').read_text(encoding='utf-8'))
r5_seeds=set(r5_summary['seed_ids'])
assert r5_seeds==PREVIOUS_MISSING
receipt_paths=sorted((R/'datos').glob('W*-p*.json'))
receipts=[json.loads(p.read_text(encoding='utf-8')) for p in receipt_paths]
assert len(receipts)==17 and all(x['http_status']==200 and not x['error'] for x in receipts)
pilot_i={x['id'] for x in read(pilot_path) if x.get('etapa2')=='I'}
assert len(pilot_i)==30 and PREVIOUS_MISSING<=pilot_i
citation_block={'official_I_ids':len(pilot_i),'seed_receipts_before_this_r5_correction':15,'previously_missing_ids':sorted(PREVIOUS_MISSING),'r5_receipt_seed_ids':sorted(r5_seeds),'r5_seed_match_is_exact':True,'r5_pages_http_200':len(receipts),'r5_seed_receipts_added':len(r5_seeds),'seed_receipts_after_r5':30,'seed_receipt_coverage':'30/30 I tienen recibo entrante; R5 completó las 15 semillas que estaban sin recibo en la matriz anterior.','full_citation_round_complete':False,'why_not_complete':'E-05 §Cierre y comparación exige revisar referencias y citas entrantes de cada texto elegible y repetir sobre nuevas incorporaciones hasta una ronda completa sin obras elegibles nuevas. El lote R5 añade recibos pero no resuelve elegibilidad de sus candidatos, no acredita todas las salientes de textos elegibles y no constituye la ronda iterativa final.'}
source_paths=[R/'evaluacion-titular-integral-r5.csv',R/'disposicion-editorial-r5.csv',R/'cribado-r5.csv',R/'resumen-r5.json',prior_path,pilot_path,ROOT/'01-protocolo-investigacion/protocolo-investigacion.md',ROOT/'01-protocolo-investigacion/enmiendas.md',*receipt_paths]
summary={'corte':'adenda determinista sobre los datos archivados; no incorpora fuente externa','e05_operativo':'protocolo-investigacion.md §§71–106; en particular §91 admite E1 por título/metadatos y manda P ante duda; §100 requiere pasaje para decisiones de texto completo; §106 exige citas entrantes/salientes de textos elegibles y una ronda completa sin nuevas elegibles. E-08 en enmiendas.md §15 está pendiente de revisión y no se trata como regla operativa.','adjudicacion':{'propuestas_e1_revisadas':66,'e1_etapa1_adjudicadas':sum(x['dictamen_aditivo_e05']=='E1_ETAPA1_ADJUDICADA_E05' for x in adjud),'retenidas_p_por_duda':sum(x['dictamen_aditivo_e05']=='P_ABIERTA_E05_ANTE_DUDA' for x in adjud),'no_decisiones_e2_por_titulo':66,'seleccion_oficial_modificada':False,'historico_r5_modificado':False},'mecanismos':{'registros':len(short),'doi_presentes':sum(bool(x['doi_si_consta']) for x in short),'clases':dict(__import__('collections').Counter(x['clase_de_entrada'] for x in short)),'nucleo_directo_priorizado':len(CORE_DIRECT),'contexto_comparacion_o_posible_redundancia':len(short)-len(CORE_DIRECT),'nucleo_directo_ids':sorted(CORE_DIRECT),'texto_completo_necesario_para_inclusion':True},'citas_entrantes':citation_block,'ruta_cierre':{'cobertura':'La recuperación está conciliada en 22/22 celdas en main; 2.241 apariciones/1.915 claves son el corte operativo histórico, no obras. Mantener 7/100 histórico de Crossref-03 p2, con 11/100 como sensibilidad de relectura; los 300 resultados p3–p5 siguen excedente y el escenario p2=11 llega al tope de 500, no a agotamiento. No se requiere nueva página.','seleccion':'Conservar 60 E1 de etapa 1 como adjudicación aditiva, seis títulos de la antigua propuesta E1 como P por duda, 37 mecanismos priorizados y 277 ambiguos. Para el resto, asignar disposición con resumen; si propone mecanismo, exigir pasaje de texto completo antes de inclusión. Conciliar obras, duplicados, E1/E2/P, A/L e incluidos en el registro oficial con motivo y localizador. No convertir todos los P/ambiguous en textos completos.','citas':'Completar cotejo dirigido de referencias salientes solo para obras elegibles con bibliografía verificable, sin repetir las seis ya cotejadas. Sobre cada obra elegible hacer incoming cites con fecha de corte, registrar pares dirigidos, cribar resultados y repetir por incorporaciones hasta una ronda completa sin nuevas obras elegibles. Los recibos entrantes de 30/30 I ya están; eso no reemplaza la ronda completa.','microbloques':['Adjudicación de los seis P retenidos, empezando por títulos que implican entidad colectiva, equipo, plataforma/trabajador o diálogo social; resumen de edición exacta, texto solo si el resumen confirma mecanismo.','Recuperar primero resúmenes/versiones de los 18 mecanismos de prioridad directa; pedir texto/pasaje únicamente para los que sostengan distinción formal.','Procesar los 19 casos de contexto/posible solapamiento por resumen; comparar sin fusionar W2606728753 y W4246608295, DOI distintos, mismo título.','Resolver 277 ambiguos mediante resumen por obra/ID; si el resumen no resuelve, dejar A/P o adquirir solo el texto que puede cambiar una decisión. Los 62 D externos no son candidatos ni documentos pendientes.','Tras disposiciones textuales, revisar citas salientes de las nuevas obras elegibles y ejecutar el siguiente ciclo entrante solo para seeds recién elegibles; no repetir las 15 consultas R5 ni otras semillas cubiertas.']} ,'fuentes':[{'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p)} for p in source_paths]}
(R/'resumen-adjudicacion-prioridad-r5.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(summary['adjudicacion'],ensure_ascii=False))
print(json.dumps(summary['mecanismos'],ensure_ascii=False))
