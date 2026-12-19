# Decisión de elegibilidad textual · W7138911676 · ordinal 374

Registro aditivo de seguimiento de etapa 2 dentro de la fase 1. Recoge la decisión ya publicada en [#200, comentario 7859953808](https://github.com/xiidigital/PartyRole-Spec/pull/200#issuecomment-7859953808); no modifica el registro histórico de etapa 1 ni decide inclusión consolidada.

| Campo | Registro |
| --- | --- |
| Fecha de decisión | 2026-12-18 (hora de Ciudad de México) |
| Responsable | César Benjamín |
| Identidad de la obra | OpenAlex **W7138911676** · DOI [10.1007/978-981-96-5290-7_8](https://doi.org/10.1007/978-981-96-5290-7_8) · “Roles and Relationships”, Joris Hulstijn, 2026 |
| Procedencia | Cohorte de citas entrantes R2 fijada en [#184, commit 465404299015010c2c24b6c63ab327fb311614a5](https://github.com/xiidigital/PartyRole-Spec/tree/465404299015010c2c24b6c63ab327fb311614a5/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218), lote B8 consecutivo, ordinal 374. La fila de origen conserva la semilla `SRC-0001:W2038429440@p5#42` ([`screening-batch-08.csv`, línea 15](https://github.com/xiidigital/PartyRole-Spec/blob/465404299015010c2c24b6c63ab327fb311614a5/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/screening-batch-08.csv#L15)). |
| Estado de etapa 1 | **P**, sin cambio. En B8 la fila registra únicamente título y metadatos bibliográficos preservados; el resumen y el texto completo no se habían cotejado en ese cribado. |
| Decisión de texto (etapa 2) | **P**: pasa como contraste formal para RQ-03/RQ-04. Esta P no significa inclusión consolidada en el corpus. |
| Versión y nivel | Texto completo de “Roles and Relationships”, capítulo 8 de la edición editorial Springer, 2026, pp. 141–156; copia, ficha y procedencia están fijadas en [#200, head c45709a4dd14e141a41781b2caefb0e938a15388](https://github.com/xiidigital/PartyRole-Spec/tree/c45709a4dd14e141a41781b2caefb0e938a15388/02-bibliografia) ([ficha SRC-0182](https://github.com/xiidigital/PartyRole-Spec/blob/c45709a4dd14e141a41781b2caefb0e938a15388/02-bibliografia/SRC-0182.md)). |
| `motivo_etapa2` | §8.6, defs. 8.1–8.2, separa la condición de cualificación para desempeñar un rol del evento de entrada y de la relación temporal de ejercicio; §§8.1 y 8.3–8.4 sitúan las relaciones en contexto. El mecanismo formal es pertinente como contraste para RQ-03/RQ-04. |
| Límites de la evidencia | La exposición conceptual no acredita una clave de identidad compartida entre organizaciones, un instrumento jurídicamente válido de representación, una asignación observada ni el ejercicio efectivo o cumplimiento. |
| Pendiente | Incorporar esta decisión a la consolidación de etapa 2 y conciliar las referencias salientes y el rastreo entrante conforme al corte E-05. No iniciar consultas nuevas ni inferir inclusión por esta ficha. |

El significado de P como paso a la siguiente etapa, el registro separado de `motivo_etapa2` y la preservación de la acción pendiente siguen el [protocolo versionado en main](../../../01-protocolo-investigacion/protocolo-investigacion.md#L91-L100). La decisión y sus localizadores de texto corresponden al comentario de #200 enlazado arriba; el archivo es una ficha de seguimiento y no altera los CSV históricos.

## Mecanismo formal y límite

```mermaid
flowchart LR
  Q["Qᵣ(a): condición de cualificación"] -->|"precondición necesaria, no suficiente"| E["enact(a,r,t): evento de entrada"]
  E --> P["a :ₜ r: relación agente–rol en el tiempo"]
  P --> S["deact(a,r,t): evento de salida"]
```

La flecha de salida indica el límite de la relación, no que toda relación deba tener ya registrada su terminación. El diagrama representa el modelo conceptual de §8.6; no es evidencia de una asignación concreta ni de una facultad jurídica.
