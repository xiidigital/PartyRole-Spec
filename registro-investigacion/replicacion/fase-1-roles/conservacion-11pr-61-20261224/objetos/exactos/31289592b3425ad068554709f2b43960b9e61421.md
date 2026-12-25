# B1: propuestas de selección por texto

**Balance:** 2026-12-18. [Seguimiento #131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [resúmenes #185](https://github.com/xiidigital/PartyRole-Spec/pull/185), [lecturas y ediciones](README.md). Apliqué las reglas de [decisión de etapa 2](https://github.com/xiidigital/PartyRole-Spec/blob/525fe2c770ea42ffb46386883edc3d9c81fa900b/01-protocolo-investigacion/protocolo-investigacion.md#L89-L103) a los cotejos ya documentados. Las [preguntas oficiales](https://github.com/xiidigital/PartyRole-Spec/blob/525fe2c770ea42ffb46386883edc3d9c81fa900b/00-proyecto/preguntas-investigacion.md) no cambian. Esta es una propuesta para revisión, no contiene decisiones finales de selección ni reasigna los estados del cribado original.

| Identidad | Pasaje y mecanismo aplicable | Propuesta y límite |
|---|---|---|
| `W2130485792`, Guizzardi et al. (2004), [DOI 10.1007/978-3-540-25975-6_10](https://doi.org/10.1007/978-3-540-25975-6_10), [#187](https://github.com/xiidigital/PartyRole-Spec/issues/187#issuecomment-7843089126) | §3.4, tabla 1; §4, figs. 5–6. Distinción entre tipo de rol, mezcla de roles y clases que aportan principios de identidad (RQ-03/04). | Pasar a revisión formal. El perfil UML no acredita una asignación organizacional, una vigencia ni un acto. |
| `W3161906559`, Guizzardi et al. (2021), [DOI 10.1016/j.datak.2021.101891](https://doi.org/10.1016/j.datak.2021.101891) | §§3, 4.1–4.2 y figs. 6–8. Diferencia entre rol sortal y `roleMixin`; restricciones de identidad y dependencia (RQ-03/04/06). | Pasar a revisión formal. La taxonomía no identifica qué parte fue asignada a una posición ni cuándo. |
| `W2057020862`, Kühn et al. (2015), [DOI 10.1145/2814251.2814255](https://doi.org/10.1145/2814251.2814255), [#188](https://github.com/xiidigital/PartyRole-Spec/issues/188#issuecomment-7843098564) | Resumen y ficha sugieren un mecanismo formal de contexto y roles relacionales (RQ-03/04), pero falta el pasaje de la edición. | Pendiente. No usar la copia con autoría discordante ni el informe extendido como sustituto del artículo. |
| `W1803729400`, Guizzardi (2006), [DOI 10.1007/11738817_9](https://doi.org/10.1007/11738817_9), [#189](https://github.com/xiidigital/PartyRole-Spec/issues/189#issuecomment-7843092148) | §§4–5, ecuaciones 10–12 y fig. 6 del texto atribuido al autor: rol, portador y relator permiten contrastar individuación y dependencia (RQ-03/04/06). | Pendiente de cotejar la versión. No atribuyo al capítulo editorial afirmaciones verificadas solo en esa copia. |
| `W1994210842`, Bögel et al. (2014), [DOI 10.1108/BPMJ-07-2013-0094](https://doi.org/10.1108/BPMJ-07-2013-0094), [#190](https://github.com/xiidigital/PartyRole-Spec/issues/190#issuecomment-7843358162) | Resumen: modelos de rol para procesos colaborativos y mención de tipos dinámicos (RQ-03/05). | Pendiente de texto completo. El resumen declara que aún no se había probado el prototipo; no demuestra el mecanismo ni su ejercicio. |
| `W1577370705`, Boella y van der Torre (2006), [DOI 10.1007/11961536_6](https://doi.org/10.1007/11961536_6), [#133](https://github.com/xiidigital/PartyRole-Spec/issues/133) y [#134](https://github.com/xiidigital/PartyRole-Spec/pull/134) | Edición Springer (DOI): §4, defs. 1–2, C1–C2 y fig. 1, pp. 83–87, ontología formal de roles y organizaciones (RQ-03/04/06). La formalización de poderes corresponde exclusivamente a las notas de taller (localizador de taller en #134), no al capítulo editorial. Véase [adjudicación de cohorte](../adjudicacion-cohorte-15-20261220/README.md). | Pasar a revisión formal con el cotejo existente, sin contarlo como lectura nueva. El alcance conceptual de un poder no demuestra que alguien lo ejerció. |
| `W2171475148`, Fukazawa et al. (2006), [DOI 10.1007/11926078_58](https://doi.org/10.1007/11926078_58), [#191](https://github.com/xiidigital/PartyRole-Spec/issues/191#issuecomment-7843094309) | §3.4, fig. 6 y tabla 1. Se registran clics o selecciones vinculados a una tarea y a un rol para recomendar servicios (RQ-03/05/06). | Pasar a revisión formal por el mecanismo técnico. Seleccionar un servicio no prueba que el servicio se ejecutó ni que el usuario recibió una autoridad. |
| `W2121939662`, Loebe (2007), [DOI 10.3233/APO-2007-031](https://doi.org/10.3233/APO-2007-031), [#192](https://github.com/xiidigital/PartyRole-Spec/issues/192#issuecomment-7843096461) | §2.2 y fig. 2; §§3.2–3.3 y 3.5. Distingue identidad del rol y del portador y describe contexto y cambio (RQ-03/04/06). | Pasar a revisión formal por el mecanismo conceptual. Poder adquirir o perder un rol en el modelo no demuestra la vigencia de una asignación real. |

```mermaid
flowchart LR
  B["Ocho prioridades B1"] --> P["5 con pasaje cotejado: propuestas para revisión"]
  B --> W["3 pendientes: 2 sin lectura válida de texto completo, 1 con edición sin conciliar"]
  P -. "no equivale a inclusión final" .-> F["Decisión de etapa 2 aún abierta"]
  W --> F
```

La revisión no introduce citas de segunda mano como lecturas, no reabre búsquedas ni cambia el protocolo. No hay PDFs añadidos. El límite es el mismo en las ocho fichas: una distinción del modelo no equivale a observar una asignación, una facultad o un acto.

## Claridad del propósito de las cinco propuestas

Esta dimensión se registra por separado, como pide el [protocolo vigente](https://github.com/xiidigital/PartyRole-Spec/blob/525fe2c770ea42ffb46386883edc3d9c81fa900b/01-protocolo-investigacion/protocolo-investigacion.md#L39-L44), sin puntuaciones ni una lectura adicional.

- **Guizzardi et al. (2004):** el propósito es dar fundamento ontológico a un perfil UML. Sus reglas se evalúan como ayuda de representación conceptual, no como un procedimiento operativo de asignación.
- **Guizzardi et al. (2021):** el propósito es formalizar categorías de tipos y sus restricciones. La distinción entre rol sortal y `roleMixin` se lee en ese marco, no como una taxonomía de permisos.
- **Fukazawa et al. (2006):** el propósito es ayudar a navegar o recomendar servicios según la tarea y el rol. Los registros de selección informan la recomendación, no demuestran la ejecución del servicio.
- **Loebe (2007):** el propósito es distinguir teóricamente categorías de roles y sus dependencias. Su condición de semilla de citas no lo convierte en una obra citante nueva.
- **Boella y van der Torre (2006):** el propósito es modelar organizaciones y roles ontológicamente. Para el poder institucional modelado se remite exclusivamente a las notas de taller distinguidas en #134, no a la edición Springer; no se contabiliza una lectura adicional.

Se mantienen cinco propuestas y tres pendientes. No se cambia el nivel de evidencia por versión ni se resuelve la conservación de las copias.

## Conservación de las copias leídas

No se incorporan PDF al árbol. El acceso público prueba lectura en el alcance descrito, no permiso de copia en otro repositorio.

| Lectura | Versión y custodia comprobables | Límite de conservación |
|---|---|---|
| Guizzardi et al. (2004) | [Copia en B-TU](https://www-docs.b-tu.de/fg-internet-technologie/public/publications/wagner/CAiSE2004-LNCS3084.pdf), portada y paginación coincidentes con la ficha Springer; no se identificó AAM/VOR. | La copia indica © Springer-Verlag; no se verificó permiso de archivo en otro repositorio ni de republicación. |
| Guizzardi et al. (2021) | [Twente](https://research.utwente.nl/en/publications/types-and-taxonomic-structures-in-conceptual-modeling-a-novel-ont/) identifica la versión final publicada y la conserva por Taverne. | La [política institucional](https://www.utwente.nl/en/service-portal/university-library/publication-archiving/open-access) permite el acceso en ese depósito, no volver a alojar su copia en PartyRole-Spec. |
| Fukazawa et al. (2006) | [Copia alojada por UZH](https://files.ifi.uzh.ch/ddis/iswc_archive/iswc/pps/web/2006/lsdis.cs.uga.edu/iswc06/items/Fukazawa2006qy.pdf), título y cuatro autores coincidentes con Springer; edición de la copia sin identificar. | No se verificó licencia explícita ni permiso de nuevo depósito. |
| Loebe (2007) | [Copia alojada en Onto-Med](https://www.onto-med.de/sites/www.onto-med.de/files/files/uploads/Publications/2007/loebe-f-2007-127-a.pdf), portada y páginas identificadas; no se cotejó equivalencia binaria con la editorial. | La portada indica derechos reservados; no se verificó permiso para copiar el archivo a otro repositorio. |

Se pueden reproducir los localizadores mientras los archivos del origen se mantengan. El depósito identificado para la obra de 2021 no sustituye la comprobación de conservación de las otras tres, ni se heredan derechos de un archivo a otro. El cotejo previo de Boella se mantiene en #134 y no se vuelve a contar.

## Conciliación con el piloto (24-12-2026)

Este documento conserva las cinco propuestas y tres pendientes del corte B1 de 18 de diciembre. En el [piloto de main fijado](https://github.com/xiidigital/PartyRole-Spec/blob/e3414b37a9171c74069407a39328d5fcdcd23162/registro-investigacion/piloto.csv), las cinco identidades W2130485792, W3161906559, W1577370705, W2171475148 y W2121939662 ya constan con P histórica e I en etapa 2; no se duplican ni se adjudican nuevas decisiones. W2057020862, W1803729400 y W1994210842 no figuran por ID en ese piloto; se mantienen sus pendientes de versión/texto. Los issues #187, #191 y #192 cerraron el acceso de lectura; ello no resuelve la custodia de copias. Se conserva P1 de custodia de las cuatro fuentes cotejadas; ni Taverne ni acceso público acreditan permiso para republicar. No se incorporaron binarios ni se hicieron consultas nuevas.
