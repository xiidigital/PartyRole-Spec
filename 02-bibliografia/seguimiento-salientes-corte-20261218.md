# PR-03 · Control de las referencias salientes ya inventariadas

[Seguimiento #3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · [Reclamo #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7853739918) · [Inventario de partida fijado](https://github.com/xiidigital/PartyRole-Spec/blob/525fe2c770ea42ffb46386883edc3d9c81fa900b/02-bibliografia/rastreo-semillas.md#referencias) · [Preguntas oficiales](../00-proyecto/preguntas-investigacion.md#preguntas-de-investigación). Cotejo documental: 18 de diciembre de 2026, Ciudad de México.

**Alcance.** Las 15 menciones corresponden a 14 obras del corte delimitado en el inventario; no son toda la bibliografía de las semillas. Este control registra lo ya cotejado y sus límites. Las claves M/O son locales a esta tabla: no son nuevos identificadores de fuente ni decisiones de selección. El orden de las filas no reproduce el orden de las llamadas dentro de una página. SRC-0001 no añade una saliente directa en su pasaje seleccionado: remite a la sección 2 del mismo artículo. No se amplía el corte ni se registran inclusiones o exclusiones formales.

```mermaid
flowchart LR
  A["Tres semillas y pasajes delimitados"] --> B["15 menciones del inventario"]
  B --> C["14 claves de obra"]
  C --> D["8 con cotejo directo documentado"]
  C --> E["6 sin cotejo directo registrado"]
  D -.-> F["Selección formal no decidida aquí"]
  E -.-> F
```

| Mención / obra | Localizador en la semilla | Referencia identificada | Cotejo del original | Aporte o límite |
|---|---|---|---|---|
| M01 / O01 | SRC-0002 §3.2, hoja 6, clasificación | Gangemi y Mika (2003), *Understanding the Semantic Web through Descriptions and Situations* | Cotejo dirigido, copia ISTC–CNR de versión no identificada; §2.1 y exposición de DOLCE+. [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3#issuecomment-7783470274) | RQ-04: contexto de descripciones y planes; no demuestra una extensión formal de la clasificación. |
| M02 / O02 | SRC-0003 §3.1, 166 | Donnelly (2005), *Relative places* | Cotejo dirigido, copia de autora; resumen, §§1–3. [Ficha](originales-rastreo.md#donnelly-2005-qué-procede-del-lugar-relativo) | RQ-03/04: posición y ocupante distinguibles; no habilita facultades organizativas. |
| M03 / O03 | SRC-0003 §3.2, 166 | Borgo et al. (2014), *Technical artifact: An integrated perspective* | Original sin cotejo registrado; diferido. | Aporte pendiente; la mención compara el artefacto técnico. |
| M04 / O04 | SRC-0003 §3.2, 166–167 | Turner (2011), *Specification* | Cotejo posterior al corte del 13-dic, pp. 144 y 147. [#82](https://github.com/xiidigital/PartyRole-Spec/issues/82#issuecomment-7716477249) | RQ-05: criterio de corrección de artefactos, no autoridad organizativa. |
| M05 / O05 | SRC-0003 §3.2, 166 | Turner (2005), *The foundations of specification* | Original sin cotejo registrado; diferido. | Aporte pendiente; no se hereda el cotejo de Turner (2011). |
| M06 / O06 | SRC-0003 §3.2, 167 | Duncan (2017), *Ontological distinctions between hardware and software* | Cotejo dirigido, copia de autor; §2.4, pp. 16–17. [Ficha](originales-rastreo.md#duncan-2017) | RQ-05: cumplir una especificación no equivale al comportamiento efectivo; contraste de artefactos. |
| M07 / O07 | SRC-0003 §3.2, 167 | Vieu et al. (2008), *Artefacts and roles: Modelling strategies in a multiplicative ontology* | Texto completo consultado, copia institucional de autores; §§3–4. [Ficha](salientes-prioritarias.md#vieu-borgo-y-masolo-2008-concepto-reificado-y-qua-entidad) | RQ-03/04/06: concepto y entidad dependiente se distinguen; no equivalen a una posición con ocupantes sucesivos. |
| M08 / O08 | SRC-0003 §3.3, 167 | Miranda et al. (2016), *An ontological analysis of capability modeling in defense enterprise architecture frameworks* | Original sin cotejo registrado; diferido. | Aporte pendiente; la semilla lo cita para capacidad como disposición. |
| M09 / O09 | SRC-0003 §3.3, 167 | Merrell et al. (2019), *Mental capabilities* | Original sin cotejo registrado; diferido. | Aporte pendiente; no se atribuye por separado lo que la semilla presenta como cita conjunta. |
| M10 / O10 | SRC-0003 §3.3, 167 | Röhl y Jansen (2011), *Representing dispositions* | Cotejo dirigido, copia editorial; relaciones 3–4 y disparador. [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3#issuecomment-7826197185) | RQ-06: reconocer una disposición no obliga a observar una realización ni acredita un mandato. |
| M11 / O11 | SRC-0003 §3.3, 167 | Barton et al. (2018), *The identity of dispositions* | Texto completo consultado, HAL v1; §§2–4. [Ficha](salientes-prioritarias.md#barton-et-al-2018-identidad-del-potencial) | RQ-03/04/06: base, disparador y realización distinguen potenciales; el marco determina qué se cuenta. |
| M12 / O12 | SRC-0003 §3.3, 167 (1 de 2; sin localizador fino propio) | Toyoshima (2020b), *Natural necessity: An introductory guide for ontologists* | Original sin cotejo registrado; diferido. El corte registra la repetición sin desglosar sus localizadores finos. | Aporte pendiente; no se fusiona con SRC-0012 ni SRC-0014. |
| M13 / O12 | SRC-0003 §3.3, 167 (2 de 2; sin localizador fino propio) | Toyoshima (2020b), *Natural necessity: An introductory guide for ontologists* | Original sin cotejo registrado; diferido. El corte registra la repetición sin desglosar sus localizadores finos. | Aporte pendiente; no se fusiona con SRC-0012 ni SRC-0014. |
| M14 / O13 | SRC-0003 §3.3, 167 | Bird (2016), *Overpowering: How the powers ontology has overreached itself* | Cotejo dirigido, manuscrito aceptado KCL; §§2.1–2.2 y §5. [Ficha](originales-rastreo.md#bird-2016-nivel-de-compromiso-del-potencial) | RQ-06: hablar de un potencial no obliga a tratarlo como entidad ni acredita su realización. |
| M15 / O14 | SRC-0003 §3.3, 167 | Guarino (2016), *BFO and DOLCE: So far, so close…* | Original sin cotejo registrado; diferido. | Aporte pendiente; la discusión de la semilla no sustituye el original. |

**Nivel del citante, separado del original.** Para M01–M15, el inventario histórico declara comprobadas la llamada y la entrada bibliográfica en la semilla. Este cotejo no volvió a leer el cuerpo de SRC-0003. Para M12 y M13 solo pudo corroborarse el localizador común (§3.3, p. 167), no separar las dos llamadas por frase o nota. Para M04, las pp. 144 y 147 pertenecen al **original citado**, no son páginas de la semilla; la comprobación en #82 no implica una nueva lectura del citante.

## Cómo repetir el control

Verificación de los denominadores y correspondencia de filas desde la raíz del repositorio, sin red:

```sh
p=registro-investigacion/replicacion/fase-1-roles/control-salientes-20261218
node "$p/verificar.mjs" > /tmp/control-salientes.json
cmp /tmp/control-salientes.json "$p/traza-esperada.json"
```

El verificador contrasta esta tabla con el inventario histórico fijado por su blob y rechaza cambios de claves, localizadores o denominadores. La traza se reprodujo dos veces ejecutando la función en memoria. Una mutación que elimina la segunda mención de O12 y otra que hace pasar su localizador fino por verificado son rechazadas. Además se fijaron las ocho claves con cotejo directo: intercambiar las etiquetas de Donnelly y Borgo conserva el total pero debe fallar; ese control negativo también se verificó en memoria. Esto prueba la conciliación de registros, no la página original. El lanzador se ejecutó dos veces desde la raíz Git de una copia limpia con checkout disperso, con Node v24.24.0. Las salidas coincidieron con la traza esperada y el verificador rechazó el inventario modificado en una copia separada. Véanse los [comandos, la huella y el resultado](https://github.com/xiidigital/PartyRole-Spec/pull/207#issuecomment-7858196030). No fue un checkout íntegro del corpus.

1. Contar las 14 filas de referencia del inventario fijado y conservar semilla, sección y página u hoja. Solo una fila explicita más de una ocurrencia: Toyoshima (2020b), §3.3 p. 167. Se desdobla para controlar denominadores, no para afirmar nuevas transcripciones. Mientras falten sus micro-localizadores, no asignar orden dentro del pasaje ni contexto distinto por ocurrencia.
2. Contrastar los originales con [cotejos versionados](originales-rastreo.md), [salientes prioritarias](salientes-prioritarias.md) y los comentarios enlazados. El estado pendiente de Turner (2011) del 13-dic se conserva como historia; el cotejo posterior de #82 lo actualiza, no se pide el texto otra vez. Una lectura documentada no acredita por sí sola la edición exacta (Gangemi–Mika) ni autoriza conservar copias.
3. Contar claves M (15), claves O únicas (14), y O con cotejo directo registrado (8: incluye lecturas dirigidas y no presupone 8 versiones editoriales). El complemento son 6 obras, no 7 obras, porque las dos menciones pendientes de O12 son de la misma referencia. Evaluar las etapas aplicables con [el protocolo](../01-protocolo-investigacion/protocolo-investigacion.md#criterios-de-inclusión-y-exclusión), no a partir de la etiqueta de prioridad. No se asignan motivos nuevos de exclusión.

**Límite de F-0001.** El corte permite contrastar posición, especificación y potencial sin tratarlos como equivalentes. No establece una condición común de identidad, asignación y ejercicio. Sigue pendiente la localización fina de O12 y, por separado, la selección conforme al protocolo. Esta tabla no completa el rastreo global de referencias salientes ni aporta prueba de saturación de las entrantes.
