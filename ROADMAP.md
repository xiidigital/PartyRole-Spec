# Hoja de ruta

| Fase | Entregable | Criterio de avance | Estado | Seguimiento |
|---|---|---|---|---|
| 0. Consolidación y protocolo | Antecedentes, preguntas, protocolo e instrumentos | Alcance, búsqueda, selección, extracción y síntesis documentados | Completada · 2026-12-16 | [Verificación de salida](registro-investigacion/salida-fase-0.md#verificación-final-y-relevo-a-fase-1) |
| 1. Estado del arte | Corpus trazable y análisis de fuentes | Búsqueda reproducible y fuentes primarias analizadas | En curso · E-05 vigente | [PR-03 y siguientes](incidencias/indice.md) |
| 2. Análisis crítico | Compromisos, capacidades, límites y contradicciones | Afirmaciones vinculadas a evidencia | Pendiente | Abrir incidencia al iniciar |
| 3. Síntesis | Taxonomías, genealogía y vacíos | Síntesis comparativa justificada | Pendiente | Abrir incidencia al iniciar |
| 4. Formulación teórica | Marco conceptual posible | Evidencia suficiente y necesidad demostrada | Pendiente | Condicionada a resultados de fase 3 |
| 5. Validación conceptual | Preguntas de competencia y escenarios | Evaluación de consistencia, cobertura y parsimonia | Pendiente | Abrir incidencia al iniciar |
| 6. Especificación | Especificación neutral a tecnología | Modelo resultante definido y evaluado | Pendiente | Abrir incidencia al iniciar |
| 7. Implementación | Librería u otro artefacto | Autorización explícita y diseño justificado | Fuera de alcance actual | No iniciada |

<a id="linea-complementaria-119"></a>

## Línea complementaria de fase 0

[PR-11 · #119](https://github.com/xiidigital/PartyRole-Spec/issues/119) evalúa de forma separada si la evidencia llegara a justificar una especificación abierta y, después, una posible vía institucional. Está delimitada por la [enmienda E-07](01-protocolo-investigacion/enmiendas.md#e-07-evaluacion-especificacion-abierta) y el [documento de alcance](00-proyecto/evaluacion-especificacion-abierta.md). Al 2026-12-15 no se ha realizado el contraste técnico ni institucional; el issue permanece en Backlog, sin milestone ni iteración. Esta línea no modifica PR-10 · #29 ni las preguntas RQ-01–RQ-09. Un resultado negativo es aceptable y no inicia diseño o candidatura.

```mermaid
flowchart LR
  C[Contraste documentado] --> D{¿Brecha transversal sustentada?}
  D -->|No| N[Sin propuesta de especificación]
  D -->|Sí| I[Evaluar opciones institucionales]
```
