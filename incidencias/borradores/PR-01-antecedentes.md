# PR-01 — Consolidar antecedentes de PartyRole

## Planteamiento

La formulación inicial del proyecto reúne preguntas, propuestas y decisiones de enfoque surgidas en conversaciones previas. Para establecer una base investigable, esos antecedentes deben distinguirse de los resultados que solo podrán afirmarse tras revisar las fuentes.

## Propósito

Consolidar las conversaciones y documentos sobre PartyRole, Party Model, Party Archetype y los antecedentes de Party/Role en Terraforma, con registro de procedencia y separación entre preguntas, hipótesis, decisiones de enfoque y evidencia bibliográfica.

## Alcance

- Identificar antecedentes, referencias, propuestas, preguntas y decisiones.
- Separar las decisiones metodológicas que rigen hoy de las propuestas conceptuales y de implementación registradas en etapas previas.
- Distinguir el testimonio de las notas internas de la evidencia bibliográfica primaria.
- Actualizar `00-proyecto/antecedentes.md` y `00-proyecto/discusiones-previas.md` con procedencia, nivel de certeza y vacíos.

## Productos esperados

- Registro de antecedentes con fechas y procedencia identificable.
- Distinción entre propuestas preliminares y afirmaciones respaldadas por fuentes.
- Descripción de los límites de recuperación documental.

## Avance consolidado — 2026-12-12

La secuencia disponible se consolidó en `00-proyecto/discusiones-previas.md` y se sintetizó en `00-proyecto/antecedentes.md`. La reconstrucción cubre la exploración de un modelo Party general (marzo–mayo), una especificación preliminar para Django (julio), el replanteamiento conceptual (noviembre) y la prioridad del estado del arte (diciembre). La fuente de los periodos anteriores es una nota retrospectiva en `registro-investigacion/bitacora-sesiones.md`, asentada en el commit `d529d9b`; no se recuperaron transcripciones ni la especificación de julio. Por tanto, sus detalles quedan expresamente atribuidos a una fuente secundaria interna.

Quedan como orientación vigente estudiar el campo antes de proponer un modelo, no privilegiar una ontología o estándar de antemano, mantener abierta la necesidad de una contribución nueva y aplazar Django. Las listas de entidades, atributos, estándares y soluciones de las discusiones anteriores son propuestas por evaluar, no requisitos. Las fuentes SRC-0001–SRC-0003 son literatura primaria localizada sobre teorías de roles, pero aún no se han leído críticamente y no validan por sí solas las decisiones o conversaciones históricas.

**Pendiente:** cotejar transcripciones o documentos originales si se incorporan al espacio de trabajo; identificar versiones y citas oficiales para los estándares y sistemas mencionados; completar la lectura primaria antes de formular hallazgos teóricos.

Seguimiento vigente en [#4](https://github.com/xiidigital/PartyRole-Spec/issues/4).

## Cotejo parcial de julio

La especificación de implementación del 2026-07-12 permite precisar las distinciones entre parte y rol, la vigencia de las asignaciones y la prioridad histórica de los referentes. El [cotejo por afirmación](../../00-proyecto/discusiones-previas.md#cotejo-julio) delimita los detalles pendientes de julio. Las conversaciones restantes de marzo–noviembre siguen pendientes en [PR-01 · #4](https://github.com/xiidigital/PartyRole-Spec/issues/4).

## Cotejo parcial de noviembre

El [registro por fecha y afirmación](../../00-proyecto/discusiones-previas.md#cotejo-noviembre) distingue las hipótesis de la propuesta 0.5 del 11 de noviembre y el papel opcional de Arches discutido el día 14. [PR-01 · #4](https://github.com/xiidigital/PartyRole-Spec/issues/4) mantiene pendientes las atribuciones restantes.

## Cotejo de marzo–mayo

La [cronología de marzo–mayo](../../00-proyecto/discusiones-previas.md#cotejo-marzo-mayo) fecha las opciones de diseño y delimita qué atribuciones siguen pendientes. Se propone consolidar el registro de los pasajes disponibles. El cotejo de las discrepancias restantes continúa en [PR-01 · #4](https://github.com/xiidigital/PartyRole-Spec/issues/4).
