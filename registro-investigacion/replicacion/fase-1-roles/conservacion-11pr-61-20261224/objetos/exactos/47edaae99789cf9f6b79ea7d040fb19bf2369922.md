# PR-12 · Cotejo de cuatro lecturas prioritarias del rastreo R1

**Fecha de cotejo:** 18 de diciembre de 2026 (Ciudad de México). **Seguimiento:** [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [paquete R1 #181](https://github.com/xiidigital/PartyRole-Spec/pull/181), [contraste #29](https://github.com/xiidigital/PartyRole-Spec/issues/29). **Resultado:** tres propuestas de segunda etapa y una obra pendiente de texto completo; cero inclusiones formales.

## Procedimiento reproducible

1. Partir del [cribado de 163 obras](https://github.com/xiidigital/PartyRole-Spec/blob/525fe2c770ea42ffb46386883edc3d9c81fa900b/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r1-20261218/cribado-163-obras.csv) y del [registro de pares semilla–citante](https://github.com/xiidigital/PartyRole-Spec/blob/525fe2c770ea42ffb46386883edc3d9c81fa900b/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r1-20261218/pares-semilla-citante.csv). Ubicar las cuatro obras por DOI, no por orden de recuperación.
2. Comparar autoría, título y edición con la ficha editorial. En cada copia de lectura ir a los pasajes indicados y distinguir la página del PDF de la página impresa.
3. Registrar del pasaje el mecanismo formal y una afirmación que **no** permita sostener. Conservar la decisión como propuesta hasta revisar la selección conforme al protocolo. Las exportaciones y los conteos de R1 no se modifican.

```mermaid
flowchart LR
  A["Cuatro candidatas de R1"] --> B{"¿Texto íntegro cotejable?"}
  B -->|"Sí: tres"| C["Localizar mecanismo y límite"]
  C --> D["Propuesta de segunda etapa"]
  B -->|"No: una"| E["Pendiente de texto: #203"]
```

## Resultados por obra

| Obra y nivel de lectura | Pasajes comprobables | Transferencia propuesta y límite |
|---|---|---|
| Adam Campbell y Annie S. Wu. [*Multi-Agent Role Allocation: Issues, Approaches, and Multiple Perspectives*](https://doi.org/10.1007/s10458-010-9127-4). *Autonomous Agents and Multi-Agent Systems* 22, 317–355 (2011); en línea 2010. Texto completo en [copia alojada en UCF](https://www.cs.ucf.edu/~ecl/papers/1004.jaamas.pdf#page=1). | §2.1, [hojas 3–4 de la copia UCF](https://www.cs.ucf.edu/~ecl/papers/1004.jaamas.pdf#page=3); §4.2.1, [hoja 12 de esa copia](https://www.cs.ucf.edu/~ecl/papers/1004.jaamas.pdf#page=12); §5.1.1. La paginación del volumen (317–355) es bibliográfica, no un localizador equivalente de este archivo. | Distingue rol, tarea y actividad, y compara mecanismos para asignar roles explícitos o implícitos a agentes. Sirve para contrastar estructura de asignación y cambios entre agentes, no para deducir identidad jurídica, autoridad o vigencia de un nombramiento. |
| Cristine Griffo, Tiago Prince Sales, Giancarlo Guizzardi y João Paulo A. Almeida. [*Legal Power-Subjection Relations: Ontological Analysis and Modeling Pattern*](https://doi.org/10.1007/978-3-031-17995-2_5). ER 2022, LNCS 13607, pp. 65–81. Texto completo en [copia de Twente](https://ris.utwente.nl/ws/files/300281715/978_3_031_17995_2_5.pdf). | §3, PDF p. 5 / impreso p. 70; §§3–4, axiomas A3–A4, PDF pp. 6–7 / impresas pp. 71–72. | El patrón separa titular de poder, posición correlativa, acto institucional y efecto jurídico. Sirve para evitar que una asignación operativa se modele como facultad jurídica. El patrón no prueba que se haya realizado un acto ni sustituye un modelo general de asignación de cargos. |
| Qingtan Shen, Artem Polyvyanyy, Nir Lipovetzky y Timotheus Kampik. [*Mining Role-based Behavioral Patterns From Event Data for Effective Process Simulation*](https://doi.org/10.1007/978-3-032-28117-3_6). CAiSE 2026, pp. 94–110. Texto completo en [postprint de abril de 2026](https://nirlipo.github.io/publication/shen-2026-mining/); sin afirmar identidad con el archivo editorial. | §4.1, PDF pp. 5–6; §4.2, tablas 3–4 y ejemplo Ag3, PDF pp. 7–8; §5, PDF pp. 10–14. | Infiere un rol por grupo y lo vincula a eventos observados; un mismo agente puede recibir roles inferidos distintos según el grupo. Sirve para contrastar evidencia de actividad e inferencia contextual, no para acreditar designación autorizada, representación o mandato. |
| Palash Bera, Andrew Burton-Jones y Yair Wand. [*Improving the representation of roles in conceptual modeling: theory, method, and evidence*](https://doi.org/10.1007/s00766-017-0275-9). *Requirements Engineering* 23(4), 465–491 (2018); en línea 2017. Lectura parcial: resumen y apéndice editorial. | [Apéndice 1, figs. 11 y 13](https://link.springer.com/article/10.1007/s00766-017-0275-9#:~:text=Appendix%201). [Solicitud #203](https://github.com/xiidigital/PartyRole-Spec/issues/203#issuecomment-7852544805). | La fig. 11 representa un tipo de rol común a persona y empresa con una clase contextual bancaria; la fig. 13 representa roles concurrentes y una especialización adicional. Los ejemplos no verifican identidad de la asignación ni ejercicio. Sin el cuerpo no puede cotejarse la formulación completa de las reglas ni su evaluación; queda pendiente, no excluida. |

**Lectura transversal para #29.** Una asignación computacional, una facultad jurídica y un rol inferido de eventos responden preguntas distintas. Pueden coexistir para la misma party, pero ni una etiqueta compartida ni una traza de actividad permiten sustituir la evidencia de una facultad o de una asignación autorizada. Esta lectura es una interpretación comparativa, no una afirmación de equivalencia entre los tres modelos.

## Evaluación propuesta de calidad para segunda etapa

Apliqué las [dimensiones del protocolo vigente](https://github.com/xiidigital/PartyRole-Spec/blob/525fe2c770ea42ffb46386883edc3d9c81fa900b/01-protocolo-investigacion/protocolo-investigacion.md#L39-L44) de forma separada, sin una puntuación agregada. Los localizadores, citas, fechas y versiones de la tabla anterior forman parte de esta evaluación. Es una recomendación, no una admisión formal.

| Obra | Autoridad y procedencia · versión · acceso | Propósito · transparencia conceptual · evidencia | Adecuación al alcance y recomendación |
|---|---|---|---|
| Campbell–Wu | Artículo de revista, DOI editorial y copia de lectura alojada por UCF. Cito por sección y hojas de esa copia, sin equiparar su paginación al rango de la revista. Redistribución no acreditada. | Compara mecanismos de asignación computacional; §2.1 separa rol, tarea y actividad; §4.2.1 y §5.1.1 explican asignación bajo diferentes condiciones. Es evidencia de diseño de sistemas multiagente. | Recomiendo para distinguir asignación computacional, tarea y actividad; no para afirmar identidad jurídica, vigencia de nombramientos o facultades. |
| Griffo et al. | Capítulo ER 2022, versión final identificada en depósito institucional Taverne; la política de depósito no autoriza republicación. | Patrón ontológico para poder y sujeción. §§3–4, A3–A4, separan el titular, la posición correlativa, el acto institucional y el efecto jurídico. El apoyo es formal, no documental de un acto observado. | Recomiendo como contraste entre facultad y participación operativa; no como modelo general de asignación ni prueba de ejercicio real. |
| Shen et al. | Capítulo CAiSE 2026, cotejo del postprint de abril enlazado por un coautor. No se presume identidad editorial ni derecho de redistribución. | Busca patrones de comportamiento para simulación. §§4.1–4.2, tablas 3–4 y ejemplo Ag3, distinguen grupos, roles inferidos y eventos; §5 evalúa el método con registros de actividad. | Recomiendo para contrastar evidencia de actividad con inferencia de rol contextual; no para inferir un nombramiento, mandato o autoridad. |
| Bera et al. | Resumen y ejemplos del apéndice editorial; el cuerpo y su versión de lectura íntegra siguen pendientes en #203. | Las figs. 11 y 13 muestran opciones de representación, no permiten verificar toda la formulación ni su evaluación experimental. | Lectura parcial; sin recomendación fundada de texto completo. Mantengo pendiente, no excluyo. |

## Conservación de las versiones consultadas

- Campbell–Wu: el [archivo de UCF](https://www.cs.ucf.edu/~ecl/papers/1004.jaamas.pdf#page=1) identifica DOI y derechos de autor; no se encontró licencia explícita de redistribución para esa copia.
- Griffo et al.: el [registro institucional de Twente](https://research.utwente.nl/en/publications/legal-power-subjection-relations-ontological-analysis-and-modelin/) identifica la versión final bajo Taverne. La [política de Twente](https://www.utwente.nl/en/service-portal/university-library/publication-archiving/open-access) distingue acceso abierto en ese depósito de redistribución en otros sitios. El registro es el localizador institucional de la copia exacta; no se vuelve a alojar aquí.
- Shen et al.: la [ficha de coautoría](https://nirlipo.github.io/publication/shen-2026-mining/) enlaza el postprint cotejado; no identifiqué una licencia explícita para republicarlo. Los [términos de manuscrito aceptado del editor](https://www.springernature.com/gp/open-science/policies/accepted-manuscript-terms) describen condiciones de autoarchivo, no un permiso general de redistribución.

Se mantienen los localizadores, versión y fecha del cotejo. Si cambia el archivo enlazado, no debe darse por reproducida la misma lectura sin nuevo cotejo. Queda pendiente verificar una vía de conservación autorizada para las copias exactas; no se publican archivos sin permiso comprobado.

No se incorporan copias de los textos, no se ejecutaron nuevas consultas por proveedor ni pruebas de software, no se enmienda el protocolo y no se declara saturación.
