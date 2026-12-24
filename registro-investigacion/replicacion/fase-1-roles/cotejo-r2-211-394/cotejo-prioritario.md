# Cotejo prioritario: cualificación, asignación, autoridad y acto

Continuación del [registro por ordinal](README.md), [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#29](https://github.com/xiidigital/PartyRole-Spec/issues/29). Consulta: **2026-12-18**. Esta nota amplía la evidencia de las filas señaladas; no reemplaza los CSV de origen, no modifica sus estados y no declara inclusiones definitivas. En el cotejo inicial no se adjuntaban copias; posteriormente se conservó únicamente el ordinal 374 (SRC-0191), según el README.

| Ordinal | Fuente, versión y localizador | Mecanismo transferible y límite |
|---|---|---|
| 278 | Haibin Zhu, [capítulo 4, Wiley](https://onlinelibrary.wiley.com/doi/10.1002/9781119693123.ch4), DOI `10.1002/9781119693123.ch4`; [texto compartido por el autor](https://www.researchgate.net/publication/356393059_The_E-CARGO_Model), §§4.2.1 y 4.3.2, defs. 4.30–4.38. No se comprobó licencia de redistribución de esta copia. | La cualificación da acceso a un conjunto de roles potenciales, no a una asignación actual ni a una ejecución. Separa a la persona del agente de software. La prosa de §4.1.3 junto a la def. 4.8 (rectificación registrada en [#213](https://github.com/xiidigital/PartyRole-Spec/pull/213)) admite varios roles actuales; la que sigue a la def. 4.31 indica uno. Se conserva la discrepancia sin adoptar una cardinalidad. |
| 392 | Hans Weigand, Paul Johannesson y Giancarlo Guizzardi, [capítulo PoEM, versión publicada en Twente](https://research.utwente.nl/en/publications/the-dual-nature-of-organizational-policies/), DOI `10.1007/978-3-031-77908-4_17`, [§3.3, fig. 3, pp. 288–289](https://ris.utwente.nl/ws/files/479471611/978-3-031-77908-4_17.pdf#page=10). Acceso Taverne; no redistribuido. | El nombramiento previo, el evento de autorización que crea una posición para el agente y la acción posterior son distinguibles. Es un modelo conceptual, no evidencia de una delegación o un acto observados. |
| 394 | [Artículo de revista distinto](https://link.springer.com/article/10.1007/s10270-025-01356-4), DOI `10.1007/s10270-025-01356-4`; ficha y resumen, no texto completo cotejado. | No se transfiere evidencia del capítulo 392 al artículo. |
| 374 | Joris Hulstijn, [*Roles and Relationships*](https://link.springer.com/chapter/10.1007/978-981-96-5290-7_8), DOI `10.1007/978-981-96-5290-7_8`, cap. 8; CC BY 4.0. | Un marco de interacción vincula cualificación, expectativas y poderes del rol; no acredita por sí solo una asignación ni autoridad efectiva. |
| 383 | Orçun Oruç y Uwe Aßmann, [SocialRbSC](https://www.mdpi.com/2674-113X/5/4/55), DOI `10.3390/software5040055`, §§5.1–5.3 y tablas 13–14; CC BY 4.0. | Agente, contexto y vínculos de rol se representan y prueban en software. El escenario del artículo no acredita un acto externo. Este cotejo no reejecutó los casos del artículo. |
| 324 | [Caetano y Tribolet](https://link.springer.com/chapter/10.1007/978-3-642-27260-8_13), DOI `10.1007/978-3-642-27260-8_13`. Ficha recotejada el 18 de diciembre; lectura previa registrada de §§3, 3.1 y fig. 2 en la [copia IFIP](https://opendl.ifip-tc6.org/db/conf/i3e/i3e2011/CaetanoT11.pdf). | Es diseño de procesos: tipos de entidades desempeñan tipos de rol en una actividad. No aporta una instancia observada de asignación o ejercicio. No se atribuye una nueva lectura de esos pasajes el día de la comprobación de la ficha. |
| 216 y 241 | La [ficha ORBilu](https://orbilu.uni.lu/handle/10993/25052) de 216 apunta, mediante URL histórica, a la [ficha Dagstuhl](https://drops.dagstuhl.de/entities/document/10.4230/DagSemProc.08361.4) de 241, DOI `10.4230/DagSemProc.08361.4`. ORBilu indica cuatro autores y pp. 95–111; Dagstuhl, siete y pp. 1–17. | La redirección comprueba el destino del enlace, no la identidad de las ediciones. Se conservan ambos ordinales y no se transfieren autores ni lecturas. |

```mermaid
flowchart LR
  Q["Cualificación"] --> P["Rol potencial"]
  P -. "no implica" .-> C["Asignación actual"]
  S["Operación de software"] -. "no prueba" .-> E["Ejercicio institucional"]
  N["Nombramiento previo"] --> A["Evento de autorización"]
  A --> F["Posición o facultad"]
  F -. "no prueba" .-> E
```

**Para el modelo comparativo:** en RQ-03 se distinguen cualificación, asignación y acto; en RQ-04/RQ-05 se registra qué concede la autoridad y bajo qué límites; en RQ-06 una coincidencia de etiquetas o una traza de software no justifica equiparar asignación, autorización y ejercicio entre estándares.

**Controles propuestos, no ejecutados:** (1) un agente elegible sin vínculo actual no pasa el control de asignación; (2) un despacho en el motor sin instrumento ni registro externo no pasa el control de ejercicio institucional; (3) el control de autoridad distingue una etiqueta de «delegado» de un nombramiento y un evento de autorización respaldados, y exige evidencia aparte para el acto. No se convierte la cardinalidad discutida de E-CARGO en condición de los controles.

## Propuesta de segunda etapa, limitada a estos tres ordinales

- **392 · Weigand et al.** Priorizar para revisión de segunda etapa. La versión publicada localizada en Twente y §3.3, figura 3, pp. 288–289, dan un mecanismo diferenciable: nombramiento, autorización que constituye una posición y acción posterior. Es apoyo conceptual para RQ-03/RQ-04; no da evidencia de un acto observado.
- **278 · E-CARGO.** Conservar como contraste con pasaje y resolver la reserva de versión y cardinalidad antes de extraer una regla definitiva. §§4.2.1 y 4.3.2 distinguen cualificación, rol potencial, asignación y ejecución; ese aporte no elimina la discrepancia del texto ni prueba que sea la versión editorial.
- **394 · Ontología de políticas.** Mantener en metadatos/resumen. No hay pasaje del original documentado y no se traslada evidencia de 392 aunque comparta líneas temáticas o autores. No se propone una nueva búsqueda para resolver este bloque.

Las propuestas no modifican la clasificación por título ni las 184 filas del lote. No se asigna inclusión definitiva.
