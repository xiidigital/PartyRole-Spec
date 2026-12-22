# Cotejo de issues para recuperación documental R4 · 2026-12-21

[#222](https://github.com/xiidigital/PartyRole-Spec/pull/222) · [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [adenda y pasajes por ID](pasada-textual-r4-p-d-pendientes-20261221.md) · [matriz reproducible](solicitudes-documentales-prioridad-r4-20261221.csv) · [generador y controles](verificar_solicitudes_documentales_r4.py) · [reporte](solicitudes-documentales-prioridad-r4-20261221.json).

## Resultado

Se cotejaron los 14 expedientes que la adenda ordena como prioridad documental inmediata. Las búsquedas de issues ya realizadas cubrieron DOI exacto cuando estaba registrado, título exacto y variantes distintivas de autor/título, sin filtro de estado (abiertos y cerrados). No se encontró issue documental específico para ninguna de estas obras. Los resultados amplios que sí aparecieron son asuntos de coordinación (#3, #29, #76 y #131) o tratan obras distintas: #187 y #189 son otros trabajos de Guizzardi; #220 es *A core ontology of organizational policies*, DOI `10.1007/s10270-025-01356-4`, no la obra de Weigand W7163814251. No se cuentan como duplicados.

La primera creación, para W2167427590, fue rechazada por la revisión automática. El motivo devuelto dijo que crear el issue público contradice una restricción de no abrir solicitudes y mandó reutilizar #76/#131/#222 o dejar la referencia en artefactos. No se creó issue ni se recibió URL. Para respetar el bloqueo no se intentó crear los otros 11 casos con identificación suficiente ni se usó otra vía. El resultado de la cohorte es por tanto: **0 issues creados o reutilizados; 1 intento rechazado; 11 no intentados después del rechazo; 2 retenidos antes de intentar por identidad editorial incompleta o contradictoria.**

| ID OpenAlex | Identificación y motivo técnico ya cotejados | Resultado de issue |
|---|---|---|
| W2167427590 | Baldoni et al. (2010), *The Interplay between Relationships, Roles and Objects*, Springer, DOI `10.1007/978-3-642-11623-0_24`; puede cambiar el análisis de identidad de relación/rol/objeto. | Creación intentada una vez y rechazada por auto-review; no hay issue. |
| W4250862576 | Baldoni et al. (2007), *Relationships Meet Their Roles in Object Oriented Programming*, Springer, DOI `10.1007/978-3-540-75698-9_32`, pp. 440–448; puede precisar si la relación que posee roles conserva participantes e identidad. | No intentado tras el rechazo; no hay issue. |
| W1769989737 | Baldoni, Boella y van der Torre (2007), *Adding Roles to Relationship Patterns*, ORBilu `10993/25077`; no hay DOI, actas/editor ni páginas confirmados en las fichas registradas. | Retenido. Falta fijar edición publicada y paginación; no se pide una versión ambigua. |
| W2100180274 | Steimann (2011), *Refactoring to Role Objects*, DOI `10.1145/1985793.1985854`; el texto puede precisar identidad y asignación al refactorizar. | No intentado tras el rechazo; no hay issue. |
| W86882898 | Barbosa y Aguiar (2012), *Modeling and Programming with Roles: Introducing JavaStage*, DOI `10.3233/978-1-61499-125-0-124`, pp. 124–145; puede distinguir rol identificable de interfaz de programación contextual. | No intentado tras el rechazo; no hay issue. |
| W15871500 | Barbosa (2013), *Comparing Two Class Composition Approaches*, DOI `10.1007/978-3-642-54092-9_7`, pp. 94–109; puede distinguir semántica del rol de composición/reutilización. | No intentado tras el rechazo; no hay issue. |
| W4401395332 | Pokorný et al. (2024), *Instantiation of OntoUML Models in Multi-Labeled Graph Databases*, DOI `10.33965/is2024_202401l010`, pp. 78–86; puede comprobar persistencia de roles entre tipo e instancia. | No intentado tras el rechazo; no hay issue. |
| W7163814251 | Weigand et al. (2026), *Separation of Concerns in Ontology-Driven Conceptual Modeling*, DOI `10.1007/978-3-032-28274-3_19`, pp. 296–311; puede mostrar qué semántica de rol/relación sobrevive a separar vistas. | No intentado tras el rechazo; #220 es otra obra y no se reutiliza. |
| W4417469616 | Hooshyar et al. (2026), *Time and Relations into Focus: Ontological Foundations of Object-Centric Event Data*, DOI `10.1007/978-3-032-28117-3_20`, pp. 348–365; puede distinguir relación persistente de participación dependiente de evento. | No intentado tras el rechazo; no hay issue. |
| W2012264922 | Tamai y Monpratarnchai (2014), *A Context-Role Based Modeling Framework for Engineering Adaptive Software Systems*, DOI `10.1109/APSEC.2014.25`; el cuerpo puede decidir cómo se formalizan contexto, asignación y transición. | Retenido. El índice de actas sugiere pp. 103–110 por el siguiente artículo en p. 111; la lista del autor da pp. 110–117. Resolver páginas/edición con fuente editorial antes de pedirlo. |
| W4200230695 | Guizzardi et al. (2021), *UFO: Unified Foundational Ontology*, DOI `10.3233/AO-210256`; el texto/páginas puede precisar distinciones fundacionales transferibles a party/role. | No intentado tras el rechazo; #187 y #189 corresponden a obras distintas. |
| W3206217478 | Blums y Weigand (2021), *Consolidating Economic Exchange Ontologies for Corporate Reporting Standard Setting*, DOI `10.1007/978-3-030-89022-3_25`, pp. 315–329; puede distinguir capacidad, compromiso, rol y liquidación. | No intentado tras el rechazo; no hay issue. |
| W1584612305 | Barbosa (2013), *Generic Roles: Reducing Code Replication*, DOI `10.34626/wjy7-xn06`; el texto puede separar semántica de rol de reutilización de código. | No intentado tras el rechazo; no hay issue. |
| W2059501804 | Bettini (2010), *Delegation by Object Composition*, DOI `10.1016/j.scico.2010.04.006`; el texto puede cambiar la comparación de identidad del objeto base y componente delegado. | No intentado tras el rechazo; no hay issue. |

Los datos bibliográficos y las preguntas técnicas remiten a fichas, enlaces y pasajes que ya estaban registrados en la adenda; no se hicieron búsquedas nuevas en índices ni reintentos de rutas de acceso. Las dos retenciones son de identidad editorial, no exclusiones temáticas. Los otros 11 expedientes de la lista de 25 siguen fuera de este corte y no se marcan como cerrados por prioridad.

## Reproducción

Desde la raíz del repositorio:

```sh
python registro-investigacion/replicacion/fase-1-roles/verificar_solicitudes_documentales_r4.py
```

El verificador lee la matriz de pasada textual y produce CSV/JSON deterministas con 14 IDs únicos, 12 títulos de issue preparados pero no publicados, dos retenciones por metadatos y cero URLs atribuidas. Prueba en memoria controles negativos de omisión, duplicación y cambio de estado. El reporte conserva la huella SHA-256 del insumo. No altera la matriz de selección, las etiquetas históricas, E-05 ni `piloto.csv`.

## Trabajo independiente de documentos pendientes

Puede avanzarse el bloque de **citas salientes** desde los cuatro textos completos ya cotejados (Tinnemeier, Balzer/Rumer, Baldoni/JADE y Pradel/Scala): extraer y reconciliar referencias explícitas hacia obras ya identificadas, guardando dirección fuente→referencia y localizador del pasaje. Ese trabajo no depende de recibir los 12 textos priorizados ni debe convertir referencias bibliográficas en inclusión o en una nueva consulta a índices.
