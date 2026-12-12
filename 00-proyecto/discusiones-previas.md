# Antecedentes de discusión

Este registro distingue la orientación metodológica vigente de las propuestas exploratorias anteriores. La reconstrucción histórica se basa en notas internas, no en transcripciones completas; por ello, las atribuciones y fechas se presentan con el grado de certeza que permiten esos registros.

## 2026-03 a 2026-05 — Búsqueda de un modelo general

La bitácora retrospectiva del 2026-12-12 sitúa en este periodo la exploración de un modelo Party para CRM, ERP y sistemas de gestión pública. Resume el interés por representar una misma entidad como cliente, proveedor, contratista, funcionario o ciudadano, sin atar el concepto a identificadores nacionales como RFC o CURP; también registra las propuestas de separar Party de User, Identity y Account y permitir varios roles simultáneos. No se conservaron en el repositorio las conversaciones originales ni sus marcas de fecha; estas formulaciones se atribuyen a la síntesis retrospectiva, no a transcripciones cotejadas.

La misma síntesis enumera OASIS Open-edi, UN/CEFACT CCTS y UBL, ISO 20022, OMG ARTS Operational Data Model y TM Forum SID como materiales discutidos; señala que recomendaciones diferentes entre conversaciones generaron confusión. Odoo y ERPNext aparecen como referentes considerados. No hay en el corpus actual análisis de fuentes primarias que permita validar esas propuestas ni establecer que alguna selección se consolidara. Ninguna recibe prioridad por haber aparecido en la exploración.

## 2026-07 — Especificación preliminar de implementación

La bitácora retrospectiva del 2026-12-12 afirma que en julio se redactó, a petición del investigador, una especificación para una posible implementación en Django. Resume que separaba Party de roles, usuarios y tenants, e incluía asignaciones de rol, relaciones, identificaciones, contactos, direcciones y procedencia, con implementación por fases. La especificación no está entre los archivos recuperados y no se dispone de su versión o fecha exacta. Esta descripción tiene, por ello, carácter secundario. Aun si se recupera, su contenido será antecedente de implementación y no modelo conceptual validado.

## 2026-11 — Replanteamiento conceptual

La bitácora retrospectiva ubica en noviembre el retorno a la definición conceptual antes de la implementación y la decisión de no construir una plataforma ni elegir tecnología antes de reconstruir el problema. Registra como candidatos de comparación Party, RoleType, RoleAssignment, Relationship y OrganizationalPost, además de preguntas sobre contexto, temporalidad, roles acreditados y declarados y la diferencia entre asignación de rol y relación entre partes. Los nombres de entidades son inventario de propuestas, no terminología adoptada.

En una discusión sobre Arches, según la misma reconstrucción, se planteó que sus capacidades para personas, organizaciones y relaciones podrían no cubrir todas las cuestiones de roles contextualizados, temporalidad histórica, delegación y validación. La idea de usar Arches como proyección semántica con un núcleo independiente fue una sugerencia previa. No se presenta aquí como evaluación verificada de Arches ni como requisito tecnológico: ambas cuestiones requieren fuentes y análisis propios.

## 2026-12-12 — Del diseño preliminar a la investigación del estado del arte

La bitácora de la sesión fechada 2026-12-12 resume que la propuesta inicial de esta etapa contemplaba un modelo general para actores, identidades, roles, relaciones y participación, con una eventual biblioteca para Django. Registra la corrección de enfoque: no diseñar primero y buscar después justificación bibliográfica, sino examinar el estado del arte, sus fundamentos y la necesidad eventual de una contribución nueva. El archivo de bitácora es la fuente interna disponible; no equivale a una transcripción literal de esa conversación.

La bitácora registra también la posibilidad de un trabajo académico, sin anticipar originalidad, y el tratamiento de TM Forum SID y los patrones Party–Role como candidatos de estudio sin privilegio. La orientación vigente es determinar a partir de evidencia si se necesita una propuesta nueva.

## Preguntas abiertas conservadas

- ¿Qué compromisos ontológicos y semánticos distinguen las propuestas?
- ¿Qué sentidos adopta el concepto de rol y cómo se relacionan con su portador, el contexto y las relaciones?
- ¿Cómo se articulan identidad, identificación, representación, registro y credencial?
- ¿Qué formas de temporalidad, procedencia, incertidumbre y participación admiten los modelos?
- ¿Qué vacíos están respaldados por evidencia y cuáles reflejan únicamente necesidades iniciales del proyecto?

## Decisiones que rigen el trabajo actual

El estado documental vigente y las instrucciones del proyecto fijan estas decisiones de enfoque: (1) reconstruir el campo antes de proponer un modelo; (2) no asumir que Party, Role, PartyRole o PartyRelationship son conceptos fundamentales; (3) no privilegiar TM Forum SID ni otro estándar por familiaridad; (4) evaluar si una propuesta nueva está justificada, sin presuponerla; y (5) mantener Django fuera del alcance de investigación e implementación actual. Son decisiones sobre el proceso y el alcance, no conclusiones acerca de cuál ontología o modelo es correcto.

En cambio, las listas de clases, atributos, patrones, estándares y productos descritas en las secciones históricas son propuestas anteriores o candidatos de comparación. No se incorporan como decisiones vigentes. La selección y evaluación de cada uno dependen de las preguntas de investigación y de fuentes primarias.

<a id="seguimiento-pr-01"></a>

## Procedencia y límites de recuperación

[Incidencia PR-01 · #4](https://github.com/xiidigital/PartyRole-Spec/issues/4) · [Fila del índice](../incidencias/indice.md#pr-01) · [Estado](../STATUS.md#pr-01)

| Material | Procedencia disponible | Alcance probatorio | Vacío |
|---|---|---|---|
| Síntesis de conversaciones de marzo–mayo, julio y noviembre de 2026 | Bitácora de sesiones, entrada «Consolidación de antecedentes y criterio editorial», 2026-12-12; incorporada en el commit `d529d9b` | Fuente interna secundaria que documenta los antecedentes recuperados y resume propuestas | No están las transcripciones, fechas y participantes por intercambio ni enlaces a mensajes originales; falta la especificación de julio |
| Replanteamiento del 2026-12-12 | Bitácora de sesiones, misma entrada; documentos vigentes `00-proyecto/antecedentes.md`, `00-proyecto/preguntas-investigacion.md` y `01-protocolo-investigacion/protocolo-investigacion.md` | La bitácora permite reconstruir la corrección de alcance; los documentos del repositorio registran las decisiones metodológicas actuales | Sin transcripción no es posible citar literalmente ni reconstruir todos los intercambios |
| Exploración conceptual de roles | Fuentes SRC-0001 a SRC-0003; metadatos y nivel de lectura en `02-bibliografia/registro-fuentes.md` | Bibliografía primaria localizada que puede fundamentar el análisis conceptual una vez leída; no acredita por sí misma lo dicho en conversaciones | Los textos completos todavía no se han leído críticamente; no sostienen conclusiones de síntesis |
| Estándares y sistemas mencionados en etapas tempranas | Lista retrospectiva en esta nota | Evidencia de que fueron registrados como temas a explorar, no de sus contenidos, versiones o pertinencia | Faltan citas, versiones, fuentes oficiales y evaluación documental de cada material |

El repositorio conserva una reconstrucción suficiente para delimitar la investigación y evitar tratar diseños preliminares como requisitos. No conserva material primario suficiente para una historia exhaustiva de las conversaciones. Si aparecen exportaciones o documentos originales, PR-01 deberá cotejar fechas, atribuciones, formulaciones y versiones, corregir esta síntesis y añadir referencias verificables. Hasta entonces, las afirmaciones históricas se mantienen como reporte de una fuente interna secundaria.
