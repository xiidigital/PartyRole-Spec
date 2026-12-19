# Decisión de elegibilidad textual · W4404868183 · ordinal 392

Registro aditivo de segunda etapa para [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131). Recoge la decisión textual sustentada por el cotejo de fuente publicado en [#200, fila 392](https://github.com/xiidigital/PartyRole-Spec/blob/7accbef8881b531188c1c9360a3d0e4aa411f543/registro-investigacion/replicacion/fase-1-roles/cotejo-r2-211-394/cotejo-prioritario.md#L8). No modifica la observación histórica de etapa 1 ni decide inclusión consolidada.

| Campo | Registro |
| --- | --- |
| Fecha de decisión | 2026-12-18 (Ciudad de México) |
| Responsable | cesarbenjamindotnet |
| Identidad de la obra | OpenAlex **W4404868183** · DOI [10.1007/978-3-031-77908-4_17](https://doi.org/10.1007/978-3-031-77908-4_17) · “The Dual Nature of Organizational Policies”, Hans Weigand, Paul Johannesson y Giancarlo Guizzardi; congreso PoEM 2024, capítulo publicado en 2025 |
| Procedencia | Cohorte de citas entrantes R2, lote B8 consecutivo, ordinal 392. La fila de origen está en [screening-batch-08.csv, línea 33](https://github.com/xiidigital/PartyRole-Spec/blob/465404299015010c2c24b6c63ab327fb311614a5/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/screening-batch-08.csv#L33): semilla `SRC-0003:W3135634956@p1#4`. El blob del CSV fijado por #200 es `1a533123f5d5527aac1fc26c2734630e96fab188`. |
| Estado de etapa 1 | **P**, sin cambio. En B8 se preservaron título y metadatos; el resumen y el texto completo no se habían cotejado en ese cribado. |
| Decisión textual de etapa 2 | **P**: pasa como contraste conceptual para RQ-03/RQ-04. No equivale a inclusión consolidada en el corpus. |
| Versión y localizadores | Capítulo publicado en Springer, 2025, pp. 279–294, DOI indicado. El PDF editorial distingue el congreso PoEM 2024 del año de publicación 2025; conservo 2024 en los metadatos históricos de B8. El cotejo textual usa la versión publicada consultada en [University of Twente](https://ris.utwente.nl/ws/files/479471611/978-3-031-77908-4_17.pdf), sin adjuntar ni redistribuir el PDF: §3.3, fig. 3, pp. 288–289; §4, fig. 5, pp. 291–292, proposiciones 1–3. |
| `motivo_etapa2` | Los pasajes distinguen el nombramiento de una profesora, el acto autorizado del decano que le asigna una clase y el evento posterior de impartirla. La figura 3 también separa la autorización que crea una posición de la acción posterior. Esa separación ofrece un contraste formal para no colapsar rol/posición, asignación y acción. |
| Límite | Es un modelo conceptual y un ejemplo del capítulo; no prueba un nombramiento ni un acto reales, una facultad jurídicamente válida o vigente, ni que la clase se impartiera. El horario representa política y no acredita por sí mismo la impartición. No aporta una clave de identidad compartida entre organizaciones. |
| Próximo paso | Mantener separadas las referencias salientes del capítulo y las citas entrantes de E-05; identificar y cotejar versiones por título/DOI antes de vincular obras. Esta ficha no afirma que ese rastreo esté completo ni cambia protocolo o denominadores. |

```mermaid
flowchart LR
  subgraph modelo["Ejemplo conceptual del capítulo · §4, fig. 5"]
    N["Nombramiento de profesora"] --> A["Acto autorizado del decano asigna la clase"]
    A --> E["Evento posterior: impartirla"]
    P["Horario o documento de política"] -.->|no acredita impartición| E
  end
```

La secuencia resume el ejemplo citado, no una instancia observada ni una regla normativa. Se conservan la selección y el estado fuente de etapa 1; el ordinal 394 tiene otro DOI y no hereda esta evidencia.

## Referencias salientes del pasaje cotejado

Fecha: 2026-12-18, Ciudad de México. Dirección: **W4404868183 → obra citada**. La llamada [16, 17] del [inicio de §3.3, p. 288](https://ris.utwente.nl/ws/files/479471611/978-3-031-77908-4_17.pdf#page=10) cita las dos obras juntas como antecedente UFO-C y advierte que el patrón propuesto difiere de él. No atribuye cada relación o condición de la figura 3 a una cita distinta.

| Llamada | Identidad cotejada |
| --- | --- |
| [16] | Bringuente, Falbo y Guizzardi (2011), “Using a Foundational Ontology for Reengineering a Software Process Ontology”, *Journal of Information and Data Management* 2(3), p. 511 y ss. [Ficha de la revista, registro 140](https://periodicos.ufmg.br/index.php/jidm/article/view/140). DOI no indicado en los registros consultados; no se imputó uno. |
| [17] | Poletaeva, Guizzardi, Almeida y Abdulrab (2017), “Revisiting the DEMO Transaction Pattern with the Unified Foundational Ontology (UFO)”, pp. 181–195. La [ficha de Springer](https://link.springer.com/chapter/10.1007/978-3-319-57955-9_14) confirma DOI `10.1007/978-3-319-57955-9_14`, no consignado en la bibliografía del capítulo citante. |

En [§4, proposiciones 1–3, pp. 291–292](https://ris.utwente.nl/ws/files/479471611/978-3-031-77908-4_17.pdf#page=13), el nombramiento, la asignación de clase y el evento de impartirla son parte de la aplicación construida por los autores. Esos tres puntos no contienen llamadas bibliográficas explícitas: no se atribuye el caso universitario a [16] o [17]. El cotejo documenta dos enlaces del pasaje, no equivale a leer o incluir las dos obras, ni cubre todas las referencias del capítulo, la recuperación entrante o la saturación.
