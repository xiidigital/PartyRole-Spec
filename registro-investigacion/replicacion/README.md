# Replicación de pruebas de Party y Role

Seguimiento: [#100](https://github.com/xiidigital/PartyRole-Spec/issues/100) y [PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29). Esta rama se preparó desde `main` en `accc0b13b9e67fc83ff65479b8682e25c87fa429`. Este índice no certifica la publicación ni la reproducción de una prueba por sí solo.

## Qué debe acompañar cada prueba

1. Fuente y versión fijadas; indicar si la evidencia es normativa, estática, manual, sintética u operacional.
2. Código ejecutado o pasos manuales exactos, datos de entrada, requisitos y comando reproducible.
3. Resultado esperado y observado por caso, traza, criterio para decidir y código de salida cuando corresponda.
4. Separar la corrida original de cualquier réplica posterior. Documentar los elementos que no se pudieron recuperar sin rellenarlos.

## Alcance y estado inicial

| Casos | Evidencia que se está documentando | Estado al crear el índice |
| --- | --- | --- |
| [#8](https://github.com/xiidigital/PartyRole-Spec/issues/8), [#73](https://github.com/xiidigital/PartyRole-Spec/pull/73) | Cotejo estático de dos OWL | Enlaces a fuentes y huellas; procedimiento por incorporar |
| [#75](https://github.com/xiidigital/PartyRole-Spec/issues/75), [#84](https://github.com/xiidigital/PartyRole-Spec/issues/84), [#85](https://github.com/xiidigital/PartyRole-Spec/issues/85) | Casos límite, correspondencias y composición | Resúmenes públicos; artefactos por cotejar |
| [#90](https://github.com/xiidigital/PartyRole-Spec/issues/90), [#95](https://github.com/xiidigital/PartyRole-Spec/issues/95), [#96](https://github.com/xiidigital/PartyRole-Spec/issues/96), [#97](https://github.com/xiidigital/PartyRole-Spec/issues/97), [#99](https://github.com/xiidigital/PartyRole-Spec/issues/99) | Ensayos sobre identificadores, omisiones, afirmaciones, cortes y tesauro | Resúmenes públicos; código, entradas y trazas por verificar en esta rama |
| [#87](https://github.com/xiidigital/PartyRole-Spec/issues/87), [#92](https://github.com/xiidigital/PartyRole-Spec/issues/92), [#93](https://github.com/xiidigital/PartyRole-Spec/issues/93), [#94](https://github.com/xiidigital/PartyRole-Spec/issues/94), [#98](https://github.com/xiidigital/PartyRole-Spec/issues/98) | Síntesis, revisión o método | Referenciar evidencia dependiente; no presentarlos como ensayos nuevos |

Los archivos de terceros no se redistribuyen aquí. Los casos sintéticos no demuestran comportamiento de proveedores. El trabajo independiente de UBL se sigue en [#89](https://github.com/xiidigital/PartyRole-Spec/issues/89).

```mermaid
flowchart LR
    A[Entradas y fuente fijadas] --> C[Código o procedimiento]
    C --> T[Traza esperada y observada]
    T --> V[Veredicto y límites por caso]
```
