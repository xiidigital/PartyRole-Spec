# Pasada acotada de textos R4 P/D · 2026-12-21

[#222](https://github.com/xiidigital/PartyRole-Spec/pull/222) · reclamo [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7904707282). Corte local en `c8397ab3a06534010868f61fa97770a3589fb2ed`; fecha de ejecución 21 de diciembre de 2026, Ciudad de México. Se conservaron los nombres fechados `20261222` de artefactos previos como historial; no se renombraron ni se les atribuye esta fecha de ejecución.

## Resultado

Se revisaron una vez las 24 filas P con `PENDIENTE_TEXTO` y los seis D marcados `PENDIENTE_REAL`, usando los textos completos y rutas directas que ya estaban registrados. No hubo consulta a índices, Scopus ni nueva búsqueda bibliográfica. E-05 se aplicó como lectura de evidencia textual: un P solo pasa a contraste; el paso no equivale a inclusión. Un D solo se resuelve como duplicado cuando identidad editorial y texto coinciden. La falta de acceso sigue siendo A pendiente; no equivale a E1/E2.

| Resultado de esta pasada | Cantidad | Consecuencia |
|---|---:|---|
| P con texto completo que pasa a contraste técnico | 4 | Contraste posterior; ninguna inclusión formal |
| P duplicado de obra con texto ya leído | 1 | Una obra, dos procedencias preservadas |
| P sin texto exacto disponible | 19 | Pendiente de acceso, sin exclusión temática |
| D realmente pendiente | 6 | Pendiente de texto/versión o metadatos exactos |
| Inclusiones formales añadidas | 0 | Selección integrada intacta |

Los cuatro textos leídos son: Tinnemeier (2011), *Organizing Agent Organizations: Syntax and Operational Semantics of an Organization-Oriented Programming Language*, tesis doctoral de Utrecht, pp. 49–58 y 120–125; Balzer (2011), *Rumer: A Programming Language and Modular Verification Technique Based on Relationships*, Diss. ETH 19851, DOI `10.3929/ethz-a-007086593`, §§3.2.1, pp. 39–50; Baldoni et al. (2008), *Adding Organizations and Roles as Primitives to the JADE Framework*, Dagstuhl Seminar Proceedings 08361, DOI `10.4230/DagSemProc.08361.4`, pp. 1–17; y Pradel (2008), *Roles and Collaborations in Scala*, tesis de diploma, TU Dresden, pp. 21–31 y 39–46. Los cuatro exponen mecanismos técnicos comparables (roles organizacionales y enactment; participantes tipados en relaciones; separación organización/rol/jugador y ciclo de estado; rol como vista contextual y colaboración), pero sus límites de software no acreditan autoridad jurídica ni ejercicio real. Pasan a contraste, no a inclusión.

El P W1529717444, *Adding Organizations and Roles as Primitives to JADE Framework*, es la misma obra que W2399729479: la ficha editorial y el PDF coinciden en título, año, DOI, paginación y los siete autores. Se conserva el ID/procedencia original como duplicado y se cuenta una sola obra. La evidencia fila por fila, los autores iniciales registrados, título, año, DOI, edición/páginas, ruta directa, mecanismo, pregunta abierta, límites y clasificación están en [`pasada-textual-r4-p-d-pendientes-20261221.csv`](pasada-textual-r4-p-d-pendientes-20261221.csv).

## Documentos que aún hacen falta

La tabla CSV es la lista mínima de recuperación: por cada una de las 19 P y seis D indica título, autor inicial del registro, año, DOI cuando existe, edición/páginas conocidas o no verificadas, ruta directa registrada y la pregunta técnica que el texto podría resolver. No se convirtió una página editorial, abstract, preprint de otra edición o trabajo de autoría distinta en texto completo del registro objetivo.

| ID | Obra y dato editorial ya identificable | Qué dato/texto resolvería la decisión |
|---|---|---|
| W2059501804 | Lorenzo Bettini, 2010, *Delegation by Object Composition*, DOI `10.1016/j.scico.2010.04.006` | Si composición/delegación conserva identidad del objeto y contexto del rol, o solo despacha métodos. |
| W1555191384 | Matteo Baldoni et al., 2008, capítulo Springer, DOI `10.1007/978-3-540-87805-6_4` | Texto exacto para cotejar el ciclo organización–rol–jugador y poderes con JADE. |
| W2076402187 | Annabelle Klarl et al., 2014, APSEC/IEEE, DOI `10.1109/ASWEC.2014.26` | Si la evolución de ensembles formaliza rol/membresía o solo composición de componentes. |
| W4250862576 | Matteo Baldoni et al., 2007, capítulo Springer, DOI `10.1007/978-3-540-75698-9_32`, pp. 440–448 | Cómo una relación que posee roles identifica participantes a través del vínculo. |
| W86882898 | Fernando Sérgio Barbosa y Ademar Aguiar, 2012, capítulo IOS Press, DOI `10.3233/978-1-61499-125-0-124`, pp. 124–145 | Texto para decidir si JavaStage modela rol identificable o interfaz de programación. |
| W2012264922 | Tetsuo Tamai y Supasit Monpratarnchai, 2014, APSEC, DOI `10.1109/APSEC.2014.25`, pp. 110–117 según ficha de autor | Reglas propias de contexto, especificación del rol y ejecución; la ficha/paginación no bastan. |
| W2100180274 | Friedrich Steimann, 2011, OOPSLA, DOI `10.1145/1985793.1985854` | Contrato semántico de identidad, asignación de rol y contexto en la refactorización. |
| W2117520906 | Supasit Monpratarnchai y Tetsuo Tamai, 2011, EASE, DOI `10.1109/EASE.2011.12`, pp. 69–78 | Texto para separar transición del rol y estructura de ejecución observada. |
| W2167427590 | Matteo Baldoni et al., 2010, capítulo Springer, DOI `10.1007/978-3-642-11623-0_24` | Relación entre rol, relación y objeto; mecanismo de identidad/transferencia. |
| W2162152221 | Fernando Sérgio Barbosa et al., 2013, AOSD, DOI `10.1145/2451436.2451449` | Si roles transversales tienen identidad/asignación contextual o son modularización. |
| W2103912058 | Michael Pradel, 2008, *Explicit Relationships with Roles – A Library Approach*; edición/DOI no verificados | Referencia bibliográfica exacta y texto para distinguir relación, rol y participante. |
| W1982283142 | Jean-Baptiste Fasquel et al., 2011, *Journal of Systems and Software*, DOI `10.1016/j.jss.2011.01.026` | Si el patrón médico modela actores/participación o solo arquitectura de componentes. |
| W1769989737 | Matteo Baldoni et al., 2007, *Adding Roles to Relationship Patterns*; DOI/edición no verificados | Texto/edición exactos para saber qué agrega el rol al patrón relacional y si persiste identidad. |
| W2057509737 | Fernando Sérgio Barbosa et al., año 2011 en R4, DOI `10.1145/2578903.2579149` | Edición y año correctos más texto para decidir modelo de variabilidad frente a reutilización de código. |
| W2259473106 | Fernando Barbosa y Ademar Aguiar, año 2012 en R4, ENASE/SciTePress, DOI `10.5220/0003972600130022`, pp. 13–22 | Texto y fecha editorial verificable: la página devuelve fechas contradictorias; resolver identidad temporal y estructura rol–objeto. |
| W10714571 | Fernando Sérgio Barbosa et al., 2013, capítulo Springer, DOI `10.1007/978-3-642-45422-6_2`, pp. 16–32 | Si unidades de composición preservan identidad, pertenencia/contexto y transiciones. |
| W1584612305 | Fernando Sérgio Rodrigues de Brito da Mota Barbosa, 2013, *Generic Roles: Reducing Code Replication*, DOI `10.34626/wjy7-xn06` | Texto de autor para separar semántica de rol de mera reutilización de código. |
| W4200230695 | Giancarlo Guizzardi et al., 2021, *Applied Ontology*, DOI `10.3233/AO-210256` | Texto y páginas para evaluar distinciones formales fundacionales transferibles a party/role. |
| W3206217478 | Ivars Blums y Hans Weigand, 2021, ER 2021, DOI `10.1007/978-3-030-89022-3_25`, pp. 315–329 | Cuerpo de la edición 2021 para cotejar capacidad, compromiso, rol y liquidación; extensión posterior no sustituye esta versión. |
| W15871500 | Fernando Sérgio Barbosa, 2013, capítulo Springer, DOI `10.1007/978-3-642-54092-9_7`, pp. 94–109 | Texto de edición exacta para separar semántica de composición/rol de reducción de código. |
| W4417469616 | Hosna Hooshyar et al., CAiSE 2026, capítulo Springer, DOI `10.1007/978-3-032-28117-3_20`, pp. 348–365 | Cotejo editorial del preprint: relación persistente frente a participación dependiente del evento. |
| W4401395332 | Jaroslav Pokorný et al., 2024, IADIS, DOI `10.33965/is2024_202401l010`, pp. 78–86 | Texto para verificar preservación de etiquetas de rol entre tipo, instancia e instanciación. |
| W7111630975 | Cauã Roca Antunes, 2025, *Uma representação de disposições baseada em vetores*; DOI/edición/páginas no verificados | Texto portugués exacto para distinguir disposiciones del portador de roles adquiridos. El artículo inglés de otros autores no lo sustituye. |
| W7125630934 | Paul Hampton et al., 2025, *Mixin Things Up!*, SCSC 33(3), DOI `10.65391/r3311`; páginas no verificadas | Texto para separar restricciones de identidad/rol de divulgación de un metamodelo. |
| W7163814251 | Hans Weigand et al., 2026, capítulo Springer, DOI `10.1007/978-3-032-28274-3_19`, pp. 296–311 | Cuerpo para comprobar qué semántica de rol/relación sobrevive a separar vistas. |

Las rutas y respuestas negativas ya registradas no se reintentaron. Para W1555191384, W2167427590, W1769989737 y W2057509737 la captura de esta pasada no conservó código HTTP ni cuerpo; se registra expresamente esa limitación y no se transforma en una afirmación de 403/404. Otros bloqueos confirmados (W2076402187, W2100180274, W2162152221, W1982283142 y W4200230695) tampoco se reintentaron. No se identificó un issue documental separado para estas obras en los artefactos consultados; el seguimiento permanece en [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76)/[#222](https://github.com/xiidigital/PartyRole-Spec/pull/222), sin abrir solicitudes nuevas.

## Comparación de los cuatro textos completos con el contraste integrado

El modelo de trabajo que guía la comparación conserva separadas (a) identidad del portador, (b) tipo/clasificación de rol, (c) relación de asignación o participación y su contexto/intervalo, (d) poder o habilitación, y (e) ejercicio/acto observado. Estas dimensiones corresponden a los ejes RQ-03–RQ-06 de [`semillas.md`](../../../02-bibliografia/semillas.md#matriz-de-ejes-analíticos-relacionados-con-rq-03-rq-06); no se declaran como una ontología final ni como un modelo PartyRole adoptado.

| Obra y pasaje cotejado | Distinción que aporta o corrobora | Contraste con I ya registrada en `piloto.csv` | Propuesta en esta rama y límite |
|---|---|---|---|
| Tinnemeier, §§2.5 y 5.1–5.1.3, tesis, pp. 49–58 y 120–125 (W1495712467) | Distingue rol, posición, jugador/agente y organización; el enactment y la semántica operacional conectan la estructura con operación. Es principalmente asignación/enactment de software, no prueba de identidad legal ni de acto. | Corrobora [W1577370705](../../piloto.csv#L23) (afiliación, jugador y organización), [W7134900205](../../piloto.csv#L18) (§4.2.2: actor/rol/tarea) y [W2133727307](../../piloto.csv#L21) (§§2–4: jugador, institución y rol). La separación entre definición/posición y ocupante también es compatible con [W4404868183](../../piloto.csv#L16) (nombramiento/asignación/acto). | **Contraste**, sin propuesta de inclusión adicional: añade semántica operacional, pero la distinción organizacional ya está representada por las I citadas; no agrega autoridad ni ejercicio externo. |
| Balzer, §3.2.1, tesis, pp. 42–44 (W2790823473) | Hace explícita la relación como instancia, tipa sus participantes y encapsula invariantes entre objetos. Aporta identidad/estructura de vínculo y restricciones conjuntas, no solo un atributo de rol en el objeto. | Extiende [W3199651620](../../piloto.csv#L36) (relación y roles en el ejemplo de alquiler) y [W4400020954](../../piloto.csv#L29) (§§3.3–3.4: vínculo de compromisos separado de su ocurrencia). No afirma que un modelo de software establezca quién es una party jurídica. | **Propuesta de inclusión como comparador técnico**: la relación reificada con participantes tipados e invariantes es una distinción formal útil que no queda sustituida por el ejemplo de alquiler. La propuesta no crea una I oficial. |
| Baldoni et al., §§3–4, Dagstuhl, pp. 3–14 (W2399729479) | Organización, rol y jugador son agentes diferenciados; enactment asocia AID de organización, tipo de rol y jugador. Distingue estados (enacted/active/deactivated/deacted), requisitos pedidos y poderes invocados/ejecutados. | Corrobora directamente [W2133727307](../../piloto.csv#L21) (§§2–4: jugador/institución/rol/poder/llamada), [W2160536524](../../piloto.csv#L38) (§IV: asumir, activar y ejecutar) y [W2145906432](../../piloto.csv#L37) (§§2.3–2.6: enlace persistente, activación y desvinculación). W1529717444 se preserva como alias bibliográfico de esta misma obra, no como segunda corroboración. | **Contraste y corroboración**, no nueva propuesta: separa asignación, estado y habilitación, pero no ofrece una distinción nueva frente a las I técnicas señaladas. Poder programado no es mandato legal; invocar no prueba un acto real. |
| Pradel, §§3.1–3.3, tesis, pp. 21–31 y 39–46 (W2189000686) | Presenta roles como vistas/contextos de objetos; trata binding/transferencia y modela colaboraciones como relaciones entre objetos rol. Añade la multiplicidad entre roles participantes y su enlace dinámico. | Complementa [W2145906432](../../piloto.csv#L37) (vínculo/activación/desvinculación), [W2160536524](../../piloto.csv#L38) (transiciones de rol) y [W7138911676](../../piloto.csv#L15) (§§8.1, 8.3–8.4, 8.6: cualificación, entrada/enactment y relaciones temporales). Es más explícito sobre colaboración entre objetos rol, no sobre intervalos legales. | **Propuesta de inclusión como comparador técnico**: las relaciones entre objetos rol y el binding contextual justifican conservar este contraste separado. No se extrapola identidad de party, poder real, mandato o ejercicio externo. |

En los cuatro casos, “poder”, “ejercicio” y “enactment” describen semántica de agentes, programas o modelos. No documentan por sí solos nombramiento jurídico, autoridad vigente ni realización de un acto fuera del software. Las dos propuestas de inclusión son recomendaciones de esta lectura, no cambios a `piloto.csv`, no decisiones formales de selección y no evidencia de ejercicio.

```mermaid
flowchart LR
  P[Identidad del portador] --> R[Relación de asignación/participación]
  T[Tipo o definición del rol] --> R
  R --> C[Contexto e intervalo]
  H[Poder o habilitación] -. no implica .-> X[Ejercicio / acto observado]
  R -. enactment de software no prueba .-> X
```

## Prioridad de la lista de 25 expedientes

El orden se basa en qué distinción técnica podría cambiar el contraste: identidad/reificación del vínculo, participantes tipados, asignación/contexto, separación tipo–instancia y relación temporal; después, casos de implementación próximos a comparadores ya leídos. “Solicitar ahora” significa que el documento sería el siguiente objeto útil para una futura solicitud; **no se envió ninguna solicitud en este bloque**. “Redundante para prioridad” solo difiere la recuperación por solapamiento temático con otro expediente; no cierra, excluye ni adjudica el trabajo. “Confirmar metadatos primero” requiere fijar la obra/edición antes de pedir un archivo.

| Orden | ID | Prioridad | Razón de orden |
|---:|---|---|---|
| 1 | W2167427590 | Solicitar ahora | La interacción de relaciones, roles y objetos puede cambiar qué unidad tiene identidad propia. |
| 2 | W4250862576 | Solicitar ahora | Puede formalizar cómo una relación con roles conserva a sus participantes. |
| 3 | W2103912058 | Confirmar metadatos primero | El título es central, pero falta confirmar autoría, edición y DOI antes de pedir el documento exacto. |
| 4 | W1769989737 | Solicitar ahora | Puede definir qué añade el rol a un patrón relacional y si es separable de este. |
| 5 | W2100180274 | Solicitar ahora | Puede aportar reglas de identidad del objeto al refactorizar a objetos rol. |
| 6 | W86882898 | Solicitar ahora | JavaStage puede aclarar si el rol es entidad identificable o interfaz dependiente de contexto. |
| 7 | W15871500 | Solicitar ahora | La comparación de composición puede distinguir rol semántico de reutilización de implementación. |
| 8 | W4401395332 | Solicitar ahora | Puede mostrar si etiquetas/roles sobreviven a instanciar modelos OntoUML. |
| 9 | W7163814251 | Solicitar ahora | Puede resolver qué relaciones y dependencias de rol sobreviven a separar vistas. |
| 10 | W4417469616 | Solicitar ahora | El capítulo editorial debe precisar relación persistente frente a participación/evento. |
| 11 | W2012264922 | Solicitar ahora | El marco contexto–rol adaptativo puede precisar asignación y transición formales. |
| 12 | W4200230695 | Solicitar ahora | El texto puede cambiar distinciones fundacionales entre entidad, relación y categoría. |
| 13 | W3206217478 | Solicitar ahora | El cuerpo de la edición 2021 puede precisar capacidad, compromiso, rol y liquidación. |
| 14 | W1584612305 | Solicitar ahora | Puede distinguir semántica de rol genérico de la mera reducción de código. |
| 15 | W2059501804 | Solicitar ahora | Puede aclarar identidad y delegación bajo composición de objetos. |
| 16 | W1555191384 | Redundante para prioridad | JADE ya tiene un texto leído (W2399729479); esta publicación distinta sigue abierta porque puede diferir. |
| 17 | W2117520906 | Redundante para prioridad | El caso adaptativo se solapa con W2012264922; no se descarta el expediente. |
| 18 | W2076402187 | Redundante para prioridad | Ensembles y composición se solapan con el bloque de composición priorizado. |
| 19 | W2162152221 | Redundante para prioridad | Roles transversales se solapan con comparadores técnicos ya integrados. |
| 20 | W1982283142 | Redundante para prioridad | El patrón rol/componente en software médico es próximo al cotejo de modularización. |
| 21 | W10714571 | Redundante para prioridad | Roles como unidades de composición se solapa con W1584612305 y W2259473106; no se declara duplicado. |
| 22 | W7111630975 | Confirmar metadatos primero | Falta fijar DOI, edición y páginas del texto portugués exacto. |
| 23 | W2057509737 | Confirmar metadatos primero | El año del inventario y la edición indicada por DOI/editor deben reconciliarse. |
| 24 | W2259473106 | Confirmar metadatos primero | La ficha tiene fechas de publicación discordantes; confirmar edición y fecha antes de solicitar. |
| 25 | W7125630934 | Confirmar metadatos primero | La paginación y referencia editorial de la pieza no están confirmadas. |

Las citas, autores, DOI, edición, páginas conocidas, rutas ya cotejadas y preguntas técnicas por fila están en el CSV de esta adenda. No se identificó un issue documental específico para estos 25 casos en los artefactos revisados; #76 y #222 son los seguimientos existentes. La prioridad se puede reproducir con el mismo verificador offline; no cambia los 25 estados `ACCESO_PENDIENTE`.

## Reproducción

Desde la raíz del repositorio:

```sh
python3 -B registro-investigacion/replicacion/fase-1-roles/verificar_pasada_textual_p_d_r4.py
```

El script no accede a red. Verifica exactamente las cohortes de entrada (24 P y 6 D), 30 IDs únicos y sin intersección, cuatro pases, un duplicado, 19 P y seis D pendientes, cero inclusiones formales, y ausencia de cambios a etiquetas/selección. Comprueba en memoria negativos de omisión, duplicación y alteración del dictamen. El JSON incluye SHA-256 de los tres insumos, balance, fecha CDMX y la limitación de captura.

Las ocho entradas de `SHA256SUMS` añadidas/actualizadas para este corte pasan. El manifiesto completo conserva una discrepancia anterior en `registro-investigacion/replicacion/fase-1-roles/auditoria-alcance-E08.md`: el hash listado `241c1c75…d2bf07` no coincide con el archivo `25bdd5ce…7292145`; el archivo es byte-idéntico al del head previo `ccae9d8`. No se tocó esa evidencia E-08 ni se ocultó el fallo histórico del manifiesto.

```mermaid
flowchart LR
  P[24 P pendientes] -->|texto íntegro: 4| C[Contraste posterior]
  P -->|misma obra: 1| D[Doble procedencia, una obra]
  P -->|sin cuerpo exacto: 19| A[Acceso pendiente]
  Q[6 D pendientes] -->|sin texto/versión suficiente: 6| A
  C -. no es inclusión formal .-> I[Selección permanece intacta]
```
