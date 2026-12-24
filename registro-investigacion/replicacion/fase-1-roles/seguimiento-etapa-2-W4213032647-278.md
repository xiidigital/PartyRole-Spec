# Elegibilidad textual propuesta · E-CARGO · W4213032647 · ordinal 278

Ficha aditiva de segunda etapa para [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131). Conserva la observación y el estado de etapa 1 tal como están en la fuente de R2; esta propuesta no es inclusión consolidada ni modificación del protocolo.

| Campo | Registro |
| --- | --- |
| Fecha de cotejo | 2026-12-18 (America/Mexico_City) |
| Responsable | cesarbenjamindotnet |
| Identidad bibliográfica | OpenAlex **W4213032647** · DOI [10.1002/9781119693123.ch4](https://doi.org/10.1002/9781119693123.ch4) · Haibin Zhu, capítulo 4 “The E-CARGO Model”. La ficha de [Wiley](https://onlinelibrary.wiley.com/doi/10.1002/9781119693123.ch4) confirma autor, título, capítulo y primera publicación el 27-09-2021. |
| Procedencia y estado de origen | [screening-batch-06.csv fijado a #184, línea 39](https://github.com/xiidigital/PartyRole-Spec/blob/465404299015010c2c24b6c63ab327fb311614a5/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/screening-batch-06.csv#L39), blob Git **a07c2a66310d2dba6f81f5876febb99fd88b086f**. El registro dice **B6-consecutivo-241-300**, ordinal 278, DOI indicado, fecha 2021-09-27, SRC-0001 (W2038429440, p. 4, posición 37), etapa 1 **P**, solo título/metadatos; resumen y texto completo no se revisaron en B6, inclusión formal no decidida. Se conserva esa etiqueta; no se renombra como otro lote. |
| Fuentes y versión cotejada | La ficha editorial de Wiley se usó para verificar identidad, no para leer el pasaje. La página de [ResearchGate atribuida al autor](https://www.researchgate.net/publication/356393059_The_E-CARGO_Model) muestra el mismo DOI, título y autor, declara capítulo en *E-CARGO and Role-Based Collaboration*, pp. 103–140, y contenido subido por Haibin Zhu el 12-03-2023. Leí esa transcripción de texto del contenido de autor. La copia no identifica si es versión aceptada, publicada u otra; la coincidencia bibliográfica no demuestra equivalencia con la edición Wiley. No se guarda ni reproduce el capítulo y no se infiere permiso de redistribución. |
| Localizadores leídos | Copia atribuida al autor: §4.3.2, defs. 4.30–4.38, página impresa 18; §4.1.3 (Agents and Groups), definición 4.8 y nota contigua, página impresa 9. La ubicación se toma de los encabezados de página impresos en la transcripción. El cotejo de esta ficha se limita a la separación descrita abajo; no valida la notación renderizada de la ecuación 4.36. |
| Decisión textual propuesta | **P provisional para consideración en etapa 2**, únicamente por la distinción técnica entre cualificación/rol potencial, rol actual y operaciones del motor. No equivale a selección final o inclusión consolidada; la edición exacta de la copia leída sigue pendiente. |
| Evidencia pertinente | Defs. 4.30–4.31 separan el rol que el agente está jugando del rol para el que está cualificado pero que aún no juega. Defs. 4.33–4.34 describen la solicitud y aprobación tras evaluar cualificación; la aprobación añade el rol al conjunto potencial, no al actual. Def. 4.36 presenta en prosa una transferencia entre roles actuales con una condición de suficiencia de agentes. Defs. 4.37–4.38 describen despacho de mensajes a un agente y respuesta que completa un servicio dentro del role engine. |
| Límite de interpretación | Es un modelo de colaboración mediada por agentes de software; el propio capítulo describe al agente como entidad que representa a un usuario del sistema. Estos predicados no acreditan un nombramiento institucional, facultad jurídica, delegación externa, ejercicio de una party organizacional ni una observación empírica de personas. El vínculo potencial/current y la ejecución en el motor son conceptos del modelo, no equivalencias normativas. |
| Cardinalidad pendiente | En §4.1.3 (Agents and Groups), la nota junto a la def. 4.8 explica que Rᶜ representa que un agente puede tener más de un rol actual. En §4.3.2, el texto tras la def. 4.31 afirma que un agente solo puede jugar un rol actual. La copia consultada contiene ambas afirmaciones; no adopto una cardinalidad ni convierto la discrepancia en errata editorial. |
| Ecuación 4.36 pendiente | La transcripción de texto expone una secuencia algebraica aparentemente inconsistente con la prosa de la definición. No se comprobó la expresión matemática renderizada en la copia ni su correspondencia editorial. Por ello la ecuación no se usa para derivar regla, código o conclusión; permanece pendiente de verificación visual y de versión. |
| Próximo paso | Para cualquier decisión formal, verificar la edición concreta del texto compartido y revisar visualmente la ecuación 4.36 en esa versión; mantener abierta la discrepancia de cardinalidad hasta cotejar la presentación editorial. No inferir delegación o autoridad institucional a partir del modelo. |

```mermaid
flowchart LR
  Q["Cualificación del agente"] --> A["Solicitud y aprobación del rol"]
  A --> P["Rol potencial: aún no actual"]
  P -.->|la transición exacta no se deriva de la ecuación pendiente| C["Rol actual: agente lo está jugando"]
  C --> D["Despacho de mensaje en el role engine"]
  D --> S["Respuesta y servicio completado en el motor"]
  S -.-> N["No acredita acto ni autoridad externa"]
```

El diagrama resume relaciones descritas en la copia consultada; no pretende resolver la ecuación 4.36 ni la discrepancia de cardinalidad.

## Rectificación de localizador · 2026-12-24

La [revisión de #213](https://github.com/xiidigital/PartyRole-Spec/pull/213#discussion_r5048815923) identifica la definición 4.8 y la nota sobre múltiples roles actuales en §4.1.3 («Agents and Groups») de la copia autor-atribuida citada, no en §4.3.1 («The Relations among Roles»). Se corrigen los dos localizadores de esta ficha conforme a ese cotejo de revisión. No se realizó una nueva apertura del documento ni se comprobó la edición editorial. Los cortes históricos #217/#240 conservan la referencia anterior; para esta nota prevalece la rectificación. Sigue pendiente la discrepancia de cardinalidad frente a §4.3.2 y la ecuación 4.36 no se usa. P de origen y A por versión en el corte histórico permanecen intactas.
