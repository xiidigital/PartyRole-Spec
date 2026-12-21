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

Las rutas y respuestas negativas ya registradas no se reintentaron. Para W1555191384, W2167427590, W1769989737 y W2057509737 la captura de esta pasada no conservó código HTTP ni cuerpo; se registra expresamente esa limitación y no se transforma en una afirmación de 403/404. Otros bloqueos confirmados (W2076402187, W2100180274, W2162152221, W1982283142 y W4200230695) tampoco se reintentaron. No se identificó un issue documental separado para estas obras en los artefactos consultados; el seguimiento permanece en #76/#222, sin abrir solicitudes nuevas.

## Reproducción

Desde la raíz del repositorio:

```sh
python3 -B registro-investigacion/replicacion/fase-1-roles/verificar_pasada_textual_p_d_r4.py
```

El script no accede a red. Verifica exactamente las cohortes de entrada (24 P y 6 D), 30 IDs únicos y sin intersección, cuatro pases, un duplicado, 19 P y seis D pendientes, cero inclusiones formales, y ausencia de cambios a etiquetas/selección. Comprueba en memoria negativos de omisión, duplicación y alteración del dictamen. El JSON incluye SHA-256 de los tres insumos, balance, fecha CDMX y la limitación de captura.

```mermaid
flowchart LR
  P[24 P pendientes] -->|texto íntegro: 4| C[Contraste posterior]
  P -->|misma obra: 1| D[Doble procedencia, una obra]
  P -->|sin cuerpo exacto: 19| A[Acceso pendiente]
  Q[6 D pendientes] -->|sin texto/versión suficiente: 6| A
  C -. no es inclusión formal .-> I[Selección permanece intacta]
```
