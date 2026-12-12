# Protocolo de investigación — borrador 0.1

Fecha: 2026-12-12. Estado: borrador para piloto, todavía no congelado.

## Propósito

Mapear y analizar críticamente la investigación, estándares, ontologías y modelos relevantes para representar actores, identidades, roles, relaciones y participación; identificar vacíos fundamentados y evaluar si se justifica formular una propuesta conceptual nueva.

## Diseño metodológico

Se propone un **diseño secuencial**, no una mezcla indiferenciada:

1. **Systematic Mapping Study (SMS)** para clasificar el espacio de investigación, sus temas y tipos de contribución (Petersen et al., 2008; actualización de Petersen, Vakkalanka y Kuzniarz, 2015).
2. **Revisión crítica focalizada** de propuestas clave seleccionadas mediante criterios explícitos, con extracción conceptual y comparación cualitativa. Solo se denominará SLR si se cumplen búsqueda, selección, evaluación y síntesis reproducibles.
3. **Multivocal Literature Review (MLR)** para documentos grises y artefactos normativos/técnicos que no suelen aparecer en bases académicas; reportar procedencia, autoridad, versión y calidad por separado.
4. **Scoping review** como orientación para delimitar amplitud y conceptos, no como etiqueta adicional del mismo resultado. Su utilidad y compatibilidad se revisarán al cerrar el protocolo.
5. **Análisis ontológico y conceptual comparativo** aplicado a un corpus definido: categorías, criterios de identidad, dependencia, temporalidad, relacionalidad, contextualización, restricciones y supuestos.
6. **Reconstrucción histórica y snowballing** retrospectivo/prospectivo para genealogía; registrar semilla, dirección, fecha y decisión de inclusión.
7. **Design Science Research** queda reservado para una etapa posterior si emerge una contribución artefactual; no se declara iniciado en esta fase.

PRISMA 2020 podrá informar el reporte de identificación y selección cuando corresponda, pero no sustituye el diseño metodológico ni sus criterios de síntesis.

## Fuentes y búsqueda

Fuentes iniciales: OpenAlex, Crossref, Semantic Scholar y buscadores académicos accesibles; páginas editoriales, repositorios institucionales y organismos oficiales para textos primarios. Scopus y Web of Science se usarán solo si hay acceso efectivo, que deberá registrarse.

Familias de consulta iniciales: `party model`, `party role`, `party relationship`, `actor model`, `agent model`, `social role`, `role ontology`, `organizational ontology`, `identity and individuation`, `context-dependent role`, `institutional role`, `participation modeling`, `entity resolution`, `conceptual modeling`.

Registrar consulta literal, plataforma, fecha/hora y zona horaria, filtros, resultados recuperados, exportación o URL de resultados y cambios de consulta en `registro-investigacion/bitacora-busquedas.csv`. Sin fecha inferior predefinida; corte superior inicial 2026-12-12.

## Criterios provisionales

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

Conservar consultas, fechas, filtros, decisiones, razones, versiones y acceso. Toda modificación de pregunta, estrategia, criterio o código de extracción se registra en `01-protocolo-investigacion/enmiendas.md` con fecha, motivo e impacto. Este borrador no autoriza declarar exhaustividad; definir cierre/saturación operacional antes de la síntesis final.
