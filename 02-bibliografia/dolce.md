# DOLCE-Lite y DnS — el rol como concepto definido por una descripción

[PR-04 · #8](https://github.com/xiidigital/PartyRole-Spec/issues/8) · RQ03–RQ06 · 2026-12-13, hora de México

Tercer contraste fundacional de PR-04, junto a [BFO 2020](SRC-0006.md) y [gUFO](SRC-0007.md). Artefactos oficiales del Laboratory for Applied Ontology (LOA-ISTC), ingeniería OWL de Aldo Gangemi, versión 397 en ambos archivos: [DOLCE-Lite](https://www.loa.istc.cnr.it/ontologies/DOLCE-Lite.owl) (SRC-0142, SHA-256 `e14a8ada…d3140`) y [ExtendedDnS](https://www.loa.istc.cnr.it/ontologies/ExtendedDnS.owl) (SRC-0143, SHA-256 `70a4d509…b1ef`), consultados el 2026-12-13. Los artefactos no declaran licencia en su cabecera; a petición expresa de César Benjamín el 2026-12-14 se copian a `ref/pub/` como `SRC-0142_DOLCE-Lite.owl` y `SRC-0143_ExtendedDnS.owl`, descargados de las URL citadas y verificados por SHA-256 contra la huella registrada. Las líneas remiten a esa copia. La lectura es focalizada y no se extrapola a la teoría DOLCE completa ni a sus versiones en lógica de primer orden.

<a id="seguimiento-pr-04"></a>

## Evidencia primaria

| ID | Localización | Lectura |
|---|---|---|
| E8.1 | ExtendedDnS, líneas 468–497 | `role` es subclase de `concept`, disjunta de `parameter` y `course`, y todo rol está definido por alguna `description` (restricción existencial sobre `defined-by`). La anotación lo presenta como concepto que clasifica endurantes —que es «desempeñado por» ellos— en el uso de una descripción, y advierte que la tipología de roles es todavía preliminar. |
| E8.2 | ExtendedDnS, líneas 920–968 | `concept` es un objeto social no agentivo, disjunto de `description` y de `situation`, definido por una descripción y cuya función es clasificar entidades de una ontología base para construir situaciones que satisfagan esa descripción. |
| E8.3 | ExtendedDnS, líneas 2235–2245 y 1525–1535 | `played-by` es subpropiedad de `classifies`, con dominio `role` y rango `endurant`; su inversa `plays` tiene dominio `endurant` y rango `role`. La anotación de ambas dice que un rol clasifica la posición de un endurante dentro de un contexto (descripción) y que los roles pueden ordenarse, ser interdependientes y situarse en capas distintas. |
| E8.4 | ExtendedDnS, líneas 93–109 y 518–532 | `social-role` es subclase de `role` y depende genéricamente de algún `collective`; su anotación lo define como rol creado y mantenido por una sociedad. `status` especializa a `social-role` y a `agent-driven-role` e involucra responsabilidad, deberes y derechos. `symmetric-role` se anota como rol desempeñado exactamente por dos objetos al mismo tiempo, pero esa cardinalidad figura solo en la anotación, sin restricción OWL que la imponga. |
| E8.5 | ExtendedDnS, líneas 1070–1118 y 2708–2715 | `situation` es un objeto social no agentivo, disjunto de `concept` y `description`, que satisface alguna descripción y es escenario (`setting-for`) de al menos un particular. La anotación añade que el tiempo y el espacio de la situación son los de los perdurantes de su escenario. |
| E8.6 | DOLCE-Lite, líneas 1374–1392 y 877–902 | En el núcleo DOLCE-Lite no hay clase `role`: la participación vincula endurantes con perdurantes, puede ser constante o temporal, y la anotación remite el «rol temático» tradicional a la participación funcional, no a una entidad rol. |
| E8.7 | ExtendedDnS, líneas 253–268 | `social-object` es subclase de objeto no físico y depende genéricamente de algún evento de comunicación; su anotación incluye descripciones, conceptos, figuras, colecciones y objetos de información entre los objetos socialmente construidos. |

## Contraste con BFO y gUFO

**Evidencia.** Los tres artefactos sitúan «rol» en niveles distintos. En BFO (E6.1–E6.2) el rol es un continuante específicamente dependiente de un único portador. En gUFO (E7.1–E7.2) `Role` y `RoleMixin` son tipos antirrígidos que clasifican instancias, con o sin principio de identidad propio. En DnS (E8.1–E8.3) el rol es un concepto —un objeto social no físico, E8.2 y E8.7— definido por una descripción, que clasifica la posición de un endurante dentro de ese contexto mediante `plays`/`played-by`.

**Inferencia.** La diferencia no es solo de nivel (particular dependiente frente a tipo o concepto), sino de anclaje: en DnS la identidad del rol remite a la descripción que lo define, de modo que dos descripciones distintas pueden definir posiciones homónimas sin que el artefacto las identifique, y una misma descripción puede definir un rol que ninguna situación satisfaga todavía. Esto último se sigue de E8.1 y E8.5: la definición del rol no exige una situación satisfaciente ni un desempeñante, a diferencia del rol particular de BFO, que por E6.2 depende de su portador. La posición vacante, abierta en SRC-0006 para F-0001, tiene así en DnS una representación directa —concepto definido sin clasificar aún a nadie—, sin que ello pruebe que esa sea la representación adecuada fuera de este marco.

**Interpretación.** Para la pregunta de qué comparten dos estudiantes, DnS desplaza la respuesta: comparten el concepto definido por la descripción escolar y difieren en la relación `plays` de cada uno y en las situaciones que satisfacen la descripción. Contar roles exige entonces declarar si se cuentan conceptos definidos, relaciones de desempeño o situaciones, una tercera unidad junto a las dos ya distinguidas en SRC-0007.

**Límites.** `played-by` no lleva índice temporal en el artefacto: la anotación de `classifies` (líneas 2098–2110) menciona un índice de tiempo referido a parte de la vida del particular clasificado, pero la propiedad OWL no lo representa, así que la vigencia de un desempeño y la continuidad tras una reinscripción quedan sin resolver en este artefacto, igual que en E7.3. La dependencia genérica del rol social respecto de un colectivo (E8.4) tampoco se axiomatiza más allá de la restricción existencial. No se evaluaron consistencia global, la extensión de participación funcional ni las versiones formales de DOLCE.

## Consecuencia para F-0001

**Interpretación preliminar.** El contraste refuerza F-0001 con una tercera faceta documentada: rol como concepto definido por una descripción (DnS), junto al rol particular dependiente (BFO) y al tipo antirrígido (gUFO). Sigue sin probar incompatibilidad entre marcos: cada artefacto responde a una unidad de comparación distinta y la correspondencia entre unidades es trabajo de síntesis, no de esta lectura. La revisión de F-0001 de PR-03 permanece en el PR #72; este ciclo no la modifica.
