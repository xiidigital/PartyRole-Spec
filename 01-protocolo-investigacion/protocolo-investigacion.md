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

Registrar consulta literal, plataforma, fecha/hora y zona horaria, filtros, resultados recuperados, exportación o URL de resultados y cambios de consulta en `registro-investigacion/bitacora-busquedas.csv`. Sin fecha inferior predefinida; corte superior inicial 2026-12-12.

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

## Plan de ejecución

El mapeo responde a RQ01 y separa la distribución de contribuciones de la evaluación de sus argumentos. Esta distinción se apoya en el resumen de [SRC-0005](../02-bibliografia/registro-fuentes.md). SRC-0004 es un antecedente bibliográfico. Falta cotejar ambas guías completas. Los límites, rutas y reglas siguientes son decisiones del proyecto.

### Recuperación

En OpenAlex (/works) ejecutar por separado cada cadena del cuadro con el parámetro `search`. Usar `filter=to_publication_date:2026-12-12`, `per_page=100` y `cursor=*`. Seguir cada cursor hasta agotar resultados. En Crossref (/works) repetir con `query.bibliographic`, `filter=until-pub-date:2026-12-12`, `rows=100` y cursor inicial `*`. Para controlar el ruido de coincidencias parciales en Crossref, conservar solo los primeros 100 por relevancia de cada consulta como contraste. Informar el sesgo de ordenación. Conservar identificadores por página, orden, total declarado y fecha de descarga. Distinguir fallos de consultas sin resultados.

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

Extraer de cada propuesta con definición o restricción explícita un pasaje localizado por concepto y sus excepciones. Para RQ02 exigir vínculo documental para atribuir influencia. Para RQ03–RQ06 comparar por propósito y unidad de análisis, justificando cada celda con la ficha y registrando contraejemplos. Una inferencia exige premisas enumeradas. Reservar «ausente» para límites demostrados. Para RQ07–RQ08 revisar si un vacío persiste al incorporar fuentes de menor transparencia y variantes históricas. Si la conclusión cambia, comunicar ambas lecturas. Cerrar el mapa solo al conciliar recuentos y documentar la cobertura de cada línea.
