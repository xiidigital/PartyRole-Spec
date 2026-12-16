# Protocolo de investigación — versión 1.0

2026-12-12 · Seguimiento en [#2](https://github.com/xiidigital/PartyRole-Spec/issues/2). Versión operativa previa al piloto de [PR-02](../incidencias/borradores/PR-02-protocolo.md). Se aplican las [preguntas vigentes](../00-proyecto/preguntas-investigacion.md).

## Propósito

Mapear y analizar críticamente la investigación, estándares, ontologías y modelos relevantes para representar actores, identidades, roles, relaciones y participación; identificar vacíos fundamentados y evaluar si se justifica formular una propuesta conceptual nueva.

## Diseño metodológico

El estudio sigue un diseño secuencial.

1. **Systematic Mapping Study (SMS)** para clasificar el espacio de investigación, sus temas y tipos de contribución (Petersen et al., 2008; actualización de Petersen, Vakkalanka y Kuzniarz, 2015).
2. **Revisión crítica focalizada** de propuestas clave seleccionadas mediante criterios explícitos, con extracción conceptual y comparación cualitativa. Solo se denominará SLR si se cumplen búsqueda, selección, evaluación y síntesis reproducibles.
3. **Multivocal Literature Review (MLR)** para documentos grises y artefactos normativos/técnicos que no suelen aparecer en bases académicas; reportar procedencia, autoridad, versión y calidad por separado.
4. **Scoping review** como orientación para delimitar amplitud y conceptos, no como etiqueta adicional del mismo resultado. Se limita a la delimitación inicial del vocabulario.
5. **Análisis ontológico y conceptual comparativo** aplicado a un corpus definido: categorías, criterios de identidad, dependencia, temporalidad, relacionalidad, contextualización, restricciones y supuestos.
6. **Reconstrucción histórica y snowballing** retrospectivo/prospectivo para genealogía; registrar semilla, dirección, fecha y decisión de inclusión.
7. **Design Science Research** queda reservado para una etapa posterior si emerge una contribución artefactual; no se declara iniciado en esta fase.

PRISMA 2020 podrá informar el reporte de identificación y selección cuando corresponda, pero no sustituye el diseño metodológico ni sus criterios de síntesis.

## Fuentes y búsqueda

Fuentes iniciales: OpenAlex, Crossref, Semantic Scholar y buscadores académicos accesibles; páginas editoriales, repositorios institucionales y organismos oficiales para textos primarios. Scopus y Web of Science se usarán solo si hay acceso efectivo, que deberá registrarse.

Familias de consulta iniciales: `party model`, `party role`, `party relationship`, `actor model`, `agent model`, `social role`, `role ontology`, `organizational ontology`, `identity and individuation`, `context-dependent role`, `institutional role`, `participation modeling`, `entity resolution`, `conceptual modeling`.

Registrar consulta literal, plataforma, fecha y hora de México (America/Mexico_City), filtros, resultados recuperados, exportación o URL de resultados y cambios de consulta en `registro-investigacion/bitacora-busquedas.csv`. Sin fecha inferior predefinida; corte superior inicial 2026-12-12.

## Criterios de elegibilidad

**Incluir:** trabajos que definan, formalicen, comparen o implementen conceptos de actor/agente/parte, identidad, rol, relación o participación; propuestas fundacionales, modelos empresariales, ontologías, estándares y estudios de caso con estructura conceptual inspeccionable; fuentes históricas necesarias para reconstrucción.

**Excluir:** usos de “role” sin relación con el objeto de investigación; material promocional sin definición verificable; duplicados sin contenido adicional; resúmenes no suficientes para sostener afirmaciones detalladas (se conservan como pistas con acceso limitado).

No se excluirán fuentes por antigüedad, idioma o tecnología por defecto. Las limitaciones idiomáticas y de acceso se registrarán.

## Selección y calidad

El cribado se realizará en dos pasos: título/resumen/metadatos y texto completo. Registrar decisión y razón de exclusión. En el piloto, los criterios se ajustarán y quedarán asentados antes de ampliar el cribado; las fuentes semilla son exploratorias y no se presentan como corpus final.

Evaluar por separado: autoridad/procedencia, claridad del propósito, transparencia conceptual, evidencia o formalización, adecuación al alcance, vigencia/versión y limitaciones de acceso. No usar una puntuación agregada automática ni excluir mecánicamente fuentes teóricas clásicas por no ser estudios empíricos.

## Extracción y síntesis

Aplicar `plantillas/plantilla-analisis-fuentes.md`. Extraer afirmaciones con ubicación verificable, compromiso ontológico, definiciones, estructura, identidad, rol, contexto, tiempo, relaciones, evidencia de validación, límites y vínculos con RQ. Distinguir afirmación de fuente, interpretación e inferencia.

La síntesis combinará clasificación temática, comparación conceptual argumentada y genealogía. No comparar propuestas de propósitos incompatibles sin explicar el eje de comparación. Marcar soporte explícito, derivable, parcial, extensión requerida, ausente, no aplicable o evidencia insuficiente.

## Reproducibilidad y enmiendas

Conservar consultas, fechas, filtros, decisiones, razones, versiones y acceso. Toda modificación de pregunta, estrategia, criterio o código de extracción se registra en `01-protocolo-investigacion/enmiendas.md` con fecha, motivo e impacto.

### Línea complementaria de evaluación institucional

La [enmienda E-07 · PR-11/#119](enmiendas.md#e-07-evaluacion-especificacion-abierta) delimita una evaluación exploratoria separada. Sus escenarios y documentos técnicos/institucionales oficiales no se incorporan al piloto académico ni modifican RQ-01–RQ-09, E-05/E-06, los criterios de selección o el alcance de PR-10 · #29. La posible necesidad de una especificación se evalúa antes que cualquier vía institucional; un resultado negativo es válido. Los requisitos actuales de una fundación se informan solo después de cotejar fuentes oficiales identificables y fechadas.

```mermaid
flowchart LR
  RQ[RQ-01–RQ-09 y corpus vigente] --> M[Trabajo metodológico existente]
  X[PR-11/#119, línea separada] --> G{¿Brecha sustentada?}
  G -->|No| Z[Sin nueva especificación]
  G -->|Sí| I[Comparación institucional posterior]
```

## Plan de ejecución

El mapeo responde a RQ-01 y separa la distribución de contribuciones de la evaluación de sus argumentos. El [balance del piloto](../registro-investigacion/balance-piloto.md#cotejo-de-guías-src-0004-y-src-0005-2026-12-12) delimita la lectura reportada de las dos guías. La [propuesta E-06](enmiendas.md#e-06--cotejo-con-las-guías-sms-y-ajustes-previos-a-la-ampliación-del-cribado) queda pendiente de ratificación. Para la recuperación sigue vigente E-05. Los límites, rutas y reglas siguientes son decisiones del proyecto.

### Recuperación

La recuperación siguiente rige para la fase 1 según la enmienda E-05 (2026-12-12), formulada tras ejecutar el piloto literal de la primera consulta de roles (S-0016 y S-0017, con precisión por título de 36 % en OpenAlex y 0 % en Crossref). El piloto ya ejecutado no se reclasifica.

En OpenAlex (/works) ejecutar por separado cada cadena del cuadro restringida a título y resumen, con el filtro `title_and_abstract.search` en vez del parámetro `search` sobre texto completo; la frase entrecomillada se conserva como frase dentro de ese campo. Usar `filter=to_publication_date:2026-12-12`, `per_page=100` y `cursor=*`. En Crossref (/works) no usar `query.bibliographic`, que no impone frase ni términos: usar `query.title` con los términos de la cadena y `query.container-title` solo cuando se busque una sede concreta, con `filter=until-pub-date:2026-12-12`, `rows=100` y cursor inicial `*`; Crossref actúa como contraste de cobertura por título, no como réplica de la consulta de OpenAlex, y ambas procedencias se conservan separadas.

Regla de parada: no seguir el cursor hasta agotar el total declarado cuando este supere los miles. Recuperar páginas de 100 en orden de relevancia, clasificar por título cada página completa y detenerse cuando una página completa arroje menos de 10 % de títulos pertinentes o cuando se alcancen 500 registros por consulta e índice, lo que ocurra primero; registrar la página de parada, su precisión y el total declarado como límite de cobertura, no como corpus agotado. Informar siempre el sesgo de ordenación por relevancia de cada índice: la precisión observada en el piloto se degradó de 70 % a 14 % entre el primer tramo y el tercero, de modo que la muestra recuperada sobrerrepresenta lo que el índice juzga relevante.

Exportar por página, en CSV bajo `registro-investigacion/exportaciones/`, orden, identificador del índice, DOI normalizado, título, año, autor inicial y clasificación por título; si se usa el parámetro de selección de campos (`select`) para hacer manejable la respuesta, declararlo en la bitácora como desviación instrumental y verificar que total y primer registro coinciden con la consulta sin `select`. Conservar la URL exacta, los filtros, el total declarado y la fecha y hora de México (America/Mexico_City) de la descarga. Deduplicar por DOI normalizado en minúsculas sin prefijo URL y, a falta de DOI, por título, autor inicial y año, conservando procedencias. Distinguir fallos de consultas sin resultados.

| Línea | Consultas literales independientes |
|---|---|
| Roles | `"social roles" ontology`, `"role" "conceptual modelling"`, `"role" "conceptual modeling"`, `"rol social" ontología` |
| Identidad | `"identity" "individuation" ontology`, `"agent" "organizational ontology"`, `"identidad" "modelado conceptual"` |
| Relaciones | `"party relationship" model`, `"party role" model`, `"participation" "foundational ontology"`, `"participación" ontología` |

Las familias iniciales sirven para ampliar el vocabulario mediante enmienda. Las consultas bilingües pueden omitir otras tradiciones. Para cada estándar o artefacto citado en un texto incluido, buscar su título exacto en el catálogo del emisor. Registrar edición vigente al corte, versiones históricas citadas, licencia y sección normativa. Separar normas, ejemplos e implementaciones. Contrastar las afirmaciones de proveedores con documentación técnica identificable.

### Decisiones y control

Agrupar por DOI normalizado en minúsculas sin prefijo URL. Si falta, cotejar título sin diferencias de caja o puntuación, autor inicial y año. Conservar procedencias y variantes con diferencias conceptuales. Registrar cada decisión con ID, etapa, fecha, responsable y motivo. En orden de prioridad aplicar D (duplicado), E1 (fuera de tema), E2 (sin estructura conceptual inspeccionable) o P (pasa). Ante duda pasar a texto completo. A (acceso pendiente) y L (traducción pendiente) permanecen abiertos.

Pilotar con SRC-0001 a 0003 y después con los diez primeros registros distintos de la primera consulta de roles en OpenAlex. Un responsable revisará de nuevo los dudosos y cada décimo registro por orden de ingreso antes de ampliar el corpus. Registrar discrepancias y su resolución con pasaje justificativo. Si cambia un criterio, repetir las decisiones afectadas. La segunda lectura del mismo responsable no permite estimar acuerdo entre revisores.

#### Registro de decisiones

El [instrumento de selección](../registro-investigacion/piloto.csv) conserva las siete columnas históricas en su orden original. Para leer exportaciones previas, tratar las dos columnas finales ausentes como vacías. Los lectores que exijan exactamente siete columnas pueden seleccionar las siete primeras por nombre.

- `motivo` documenta la decisión de título, resumen y metadatos. Si se asigna D, `duplicado_de` debe identificar directamente otra fila retenida del mismo registro. Conservar ambas procedencias y cotejar versiones antes de fusionar. En las demás filas se deja vacío.
- `motivo_etapa2` recoge el fundamento específico de una decisión de texto completo con el pasaje localizable cuando corresponda. Ante A o L, registrar el impedimento conocido al documentarlo. `pendiente` conserva la acción por realizar. En las tres semillas migradas se mantienen vacíos ambos campos nuevos: las filas históricas carecen de duplicado y de justificación de segunda etapa registrada por separado.

La [enmienda del instrumento](enmiendas.md#instrumento-de-selección) registra el fundamento. La [lista de reanudación](../registro-investigacion/balance-piloto.md#lista-de-reanudación) indica cómo conciliar las decisiones.

### Cierre y comparación

Para cada texto elegible revisar referencias y citas entrantes en OpenAlex mediante el filtro `cites` con su ID y el mismo corte. Registrar pares origen–destino y dirección. Repetir sobre incorporaciones hasta una ronda completa sin nuevas obras elegibles. Si faltan índices o textos, informar cobertura parcial y pendientes por separado. Conciliar recuperados con duplicados y registros únicos, y estos con excluidos por etapa, pendientes e incluidos.

Extraer de cada propuesta con definición o restricción explícita un pasaje localizado por concepto y sus excepciones. Para RQ-02 exigir vínculo documental para atribuir influencia. Para RQ-03–RQ-06 comparar por propósito y unidad de análisis, justificando cada celda con la ficha y registrando contraejemplos. Una inferencia exige premisas enumeradas. Reservar «ausente» para límites demostrados. Para RQ-07–RQ-08 revisar si un vacío persiste al incorporar fuentes de menor transparencia y variantes históricas. Si la conclusión cambia, comunicar ambas lecturas. Cerrar el mapa solo al conciliar recuentos y documentar la cobertura de cada línea.
