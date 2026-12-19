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
| Pendiente | Incorporar esta decisión a la consolidación de etapa 2 y completar el rastreo saliente del capítulo y conciliar el rastreo entrante conforme al corte E-05. No iniciar consultas nuevas ni inferir inclusión por esta ficha. |

El significado de P como paso a la siguiente etapa, el registro separado de `motivo_etapa2` y la preservación de la acción pendiente siguen el [protocolo versionado en main](../../../01-protocolo-investigacion/protocolo-investigacion.md#L91-L100). La decisión y sus localizadores de texto corresponden al comentario de #200 enlazado arriba; el archivo es una ficha de seguimiento y no altera los CSV históricos.

## Mecanismo formal y límite

```mermaid
flowchart LR
  Q["Qᵣ(a): condición de cualificación"] -->|"precondición necesaria, no suficiente"| E["enact(a,r,t): evento de entrada"]
  E --> P["a :ₜ r: relación agente–rol en el tiempo"]
  P --> S["deact(a,r,t): evento de salida"]
```

La flecha de salida indica el límite de la relación, no que toda relación deba tener ya registrada su terminación. El diagrama representa el modelo conceptual de §8.6; no es evidencia de una asignación concreta ni de una facultad jurídica.

## Referencias salientes de §8.6

Cotejé las llamadas del [texto editorial, §8.6](https://link.springer.com/chapter/10.1007/978-981-96-5290-7_8#Sec6) con la [bibliografía del mismo capítulo](https://link.springer.com/chapter/10.1007/978-981-96-5290-7_8#Bib1). Dirección: **SRC-0182 → obra citada**. Fecha de cotejo: 2026-12-18, Ciudad de México.

| Obra efectivamente citada | Función del pasaje y control de identidad |
| --- | --- |
| Steimann (2000) · DOI [10.1016/S0169-023X(00)00023-9](https://doi.org/10.1016/S0169-023X(00)00023-9) | Contextualiza el modelado formal de roles en el primer párrafo. El DOI coincide con [SRC-0001](../../../02-bibliografia/semillas.md). La llamada no atribuye a esta obra la fórmula de cualificación de la def. 8.2. |
| Boella, Damiano, Hulstijn y van der Torre (2006) · DOI [10.1109/IAT.2006.119](https://doi.org/10.1109/IAT.2006.119) | Dos menciones, un mismo par saliente: introducción multiagente y párrafo anterior a la tabla 8.3, sobre responsabilidades y poderes asociados al rol. No es el [trabajo de dos autores y DOI 10.1007/s10506-007-9030-8](../../../02-bibliografia/pases-piloto.md), ni hereda de él su decisión de lectura. |
| Allen (1983) · DOI [10.1145/182.358434](https://doi.org/10.1145/182.358434) | Def. 8.1: antecedente de relaciones entre intervalos. No es una cita que atribuya el modelo de roles de la def. 8.2. |
| Castelfranchi (1998) · DOI [10.1016/S0004-3702(98)00056-3](https://doi.org/10.1016/S0004-3702(98)00056-3) | Párrafo posterior a def. 8.2: antecedente para responsabilidades normativas. No se atribuye a esta llamada la regla de cualificación o sus eventos. |

| Schank y Abelson (1977) · *Scripts, plans, goals and understanding* | Encuadre de situaciones sociales, primer párrafo; sin DOI en la bibliografía del capítulo. |
| Goffman (1981) · *Forms of talk* | Metáfora escénica, primer párrafo; sin DOI en esa bibliografía. |
| Wooldridge (2009) · *An introduction to multiagent systems*, 2.ª ed. | Contexto de sistemas multiagente, primer párrafo; conservar la edición citada. |
| McBurney y Parsons (2002) · DOI [10.1023/A:1015586128739](https://doi.org/10.1023/A:1015586128739) | Contexto multiagente, primer párrafo. El capítulo cita también otra obra de los mismos autores de 2009 fuera de §8.6; no se fusionan. |
| Bresciani et al. (2004) · DOI [10.1023/B:AGNT.0000018806.20944.ef](https://doi.org/10.1023/B:AGNT.0000018806.20944.ef) | TROPOS como ejemplo de enfoque de especificación de sistemas multiagente, segundo párrafo. |
| Partsakoulakis y Vouros (2004) · *Roles in MAS*, pp. 133–154 | Estructura de agentes, grupos, roles, relaciones y entorno, tercer párrafo; sin DOI en esa bibliografía. |
| Austin (1962) · *How to do things with words* | Ejemplo ilustrativo de efecto institucional en el párrafo sobre poderes; no es una afirmación jurídica de este registro. |
| Malone y Crowston (1994) · DOI [10.1145/174666.174668](https://doi.org/10.1145/174666.174668) | Dependencias y coordinación, penúltimo párrafo. |

Son **13 llamadas correspondientes a 12 pares salientes** de §8.6; no es el recuento de todo el capítulo. Se conserva título, edición o DOI según lo que cita el capítulo; no se heredan lecturas de obras parecidas. No leí de nuevo ni incluí las obras citadas. En los párrafos que introducen `Qᵣ(a)`, `enact` y `deact` no hay llamada directa a una obra; no imputo ese constructo a un antecedente por proximidad. No consulté citas entrantes ni declaré saturación.
