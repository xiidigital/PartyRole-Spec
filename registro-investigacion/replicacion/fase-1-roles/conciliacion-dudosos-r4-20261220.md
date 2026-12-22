# R4 · Ruta de trabajo para los 47 dudosos

20-12-2026, Ciudad de México. Extraigo los 47 IDs con `cribado_aditivo=D` de [la relectura fijada](https://github.com/xiidigital/PartyRole-Spec/blob/72213fb0c0caa43dce04eb1720283ce02670b0f1/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r4-20261220/cribado-aditivo-resumen-r4.csv), blob `95f4d1d4826a75305b558e4fe5243b882fea7e57`. Los cruzo por `openalex_id=id_openalex` con [la cola conciliada](cola-r4-cotejada-20261220.csv), blob `64076e078373668f78364c2f814bc0c0472c0369`. Los cuatro fuera de esa cola ya tienen aristas de citas previas; retornan al expediente existente pero su decisión no se da por supuesta. PSD2 ya tiene lectura dirigida; los dos IDs Fonseca retienen sus aristas pero comparten un único expediente. Los 47 IDs son distintos; cotejar DOI y relaciones editoriales impide tratarlos como 47 estudios nuevos. No se reconsultaron los índices.

## Cotejos nuevos

- **W4405376743, Core-O.** Calhau et al., [PDF del artículo en Twente](https://ris.utwente.nl/ws/portalfiles/portal/480982690/FAIA-394-FAIA241289.pdf), DOI 10.3233/FAIA241289, §§2, 4–5, fig. 5. **P para contraste**: distingue una competencia exigida por la ocupación, la capacidad personal con evidencia y la tarea en que se manifiesta, incluyendo producto y resultado. Un certificado de competencia no demuestra nombramiento, autoridad ni ejecución de una tarea concreta.
- **W4417469616, Time and Relations into Focus.** Hooshyar et al., [edición CAiSE 2026](https://link.springer.com/chapter/10.1007/978-3-032-28117-3_20), DOI 10.1007/978-3-032-28117-3_20; [prepublicación de autores](https://arxiv.org/html/2512.14425), §§4–5, fig. 3 y ejemplo de supervisión del §1. **P para contraste** con reserva de manifestación: distingue relaciones persistentes entre objetos y participación como parte del evento. En una compra se pueden distinguir comprador, comerciante y artículo sin declararlos a todos partes jurídicas ni inferir un mandato a partir del evento. No se cotejó cada página de Springer con el preprint.
- **W4401023541 → W4390048845.** El [PDF oficial de IJCAI 2024](https://ijcai.org/proceedings/2024/0925.pdf), nota inicial y §1, identifica el [trabajo original](https://journals.sagepub.com/doi/10.3233/FAIA231122) de Barcelos et al. El primero tiene DOI propio y es un resumen extendido del estudio, no un segundo aporte independiente. Conservo ambos registros y reviso el mecanismo una sola vez desde el original. No confundir inferencia de la categoría de una clase con asignación de un rol a una persona.

```mermaid
flowchart LR
D["47 IDs dudosos"] --> E["4: expediente previo"]
D --> P["1: reusar lectura PSD2"]
D --> A["1: alias de Fonseca"]
D --> R["41: expedientes dirigidos"]
R --> T["2: P técnico"]
R --> S["1: resumen que remite al original"]
R --> X["38: cotejo pendiente"]
```

## Matriz de rutas

| ID | DOI reportado | Apariciones R4 | Ruta |
| --- | --- | --- | --- |
| W2272042402 | 10.1007/978-3-662-45234-9_8 | W2133727307:p1:o16 | Reabrir expediente de citas previo |
| W1702147533 | 10.1007/978-3-642-02655-3_4 | W2133727307:p1:o33 | Reabrir expediente de citas previo |
| W15871500 | 10.1007/978-3-642-54092-9_7 | W2133727307:p1:o48 | Reabrir expediente de citas previo |
| W2740307432 |  | W2133727307:p1:o53 | Reabrir expediente de citas previo |
| W4400020954 | 10.1016/j.datak.2024.102325 | W3161906559:p1:o2 | Pendiente de cotejo |
| W4385073874 | 10.1007/s10270-023-01115-3 | W3161906559:p1:o5 | Pendiente de cotejo |
| W4417469616 | 10.1007/978-3-032-28117-3_20 | W3161906559:p1:o6 | P técnico; cotejo abajo |
| W4312367825 | 10.1007/978-3-031-17995-2_1 | W3161906559:p1:o9 | Pendiente de cotejo |
| W4387492937 | 10.1016/j.is.2023.102293 | W3161906559:p1:o10 | Pendiente de cotejo |
| W4390048758 | 10.3233/faia231131 | W3161906559:p1:o11 | Pendiente de cotejo |
| W4412097889 | 10.1016/j.datak.2025.102483 | W3161906559:p1:o12 | Pendiente de cotejo |
| W4385709040 | 10.1016/j.datak.2023.102210 | W3161906559:p1:o15 | Pendiente de cotejo |
| W4400614535 | 10.1016/j.datak.2024.102342 | W3161906559:p1:o19 | Pendiente de cotejo |
| W4411292743 | 10.1007/s10270-025-01295-0 | W3161906559:p1:o20 | Pendiente de cotejo |
| W4285187782 | 10.1007/978-3-031-05760-1_22 | W3161906559:p1:o22 | Pendiente de cotejo |
| W4405775388 | 10.1016/j.datak.2024.102404 | W3161906559:p1:o23 | Reusar cotejo PSD2 |
| W7135479442 |  | W3161906559:p1:o25 | Pendiente de cotejo |
| W4405376743 | 10.3233/faia241289 | W3161906559:p1:o26 | P técnico; cotejo abajo |
| W4416739650 | 10.1007/978-3-032-12063-2_8 | W3161906559:p1:o28 | Pendiente de cotejo |
| W4381163589 | 10.1109/access.2023.3287796 | W3161906559:p1:o30 | Pendiente de cotejo |
| W4390048733 | 10.3233/faia231115 | W3161906559:p1:o33 | Pendiente de cotejo |
| W4390048845 | 10.3233/faia231122 | W3161906559:p1:o34 | Pendiente de cotejo |
| W4411096111 | 10.1007/978-3-031-94590-8_17 | W3161906559:p1:o37 | Pendiente de cotejo |
| W4312659764 | 10.1007/978-3-031-17995-2_4 | W3161906559:p1:o43 | Pendiente de cotejo |
| W4377249609 | 10.1007/978-3-031-33080-3_4 | W3161906559:p1:o45 | Pendiente de cotejo |
| W4388201860 | 10.1007/978-3-031-47112-4_19 | W3161906559:p1:o46 | Pendiente de cotejo |
| W4284964619 | 10.3233/ao-220269 | W3161906559:p1:o47 | Pendiente de cotejo |
| W3211870718 | 10.1007/978-3-030-91279-6_5 | W3161906559:p1:o48 | Pendiente de cotejo |
| W4401023541 | 10.24963/ijcai.2024/925 | W3161906559:p1:o49 | Resumen derivado; reusar original W4390048845 para juzgar aporte |
| W4405376833 | 10.3233/faia241308 | W3161906559:p1:o50 | Pendiente de cotejo |
| W7135899607 |  | W3161906559:p1:o51 | Pendiente de cotejo |
| W4396617375 | 10.1007/978-3-031-59468-7_3 | W3161906559:p1:o52 | Pendiente de cotejo |
| W4311858218 | 10.3389/fcomp.2022.1020168 | W3161906559:p1:o53 | Pendiente de cotejo |
| W3208680605 |  | W3161906559:p1:o57 | Reusar W7135479442 (misma obra) |
| W4321371992 | 10.17587/it.29.72-83 | W3161906559:p1:o59 | Pendiente de cotejo |
| W4390048787 | 10.3233/faia231132 | W3161906559:p1:o60 | Pendiente de cotejo |
| W7120487231 |  | W3161906559:p1:o61 | Pendiente de cotejo |
| W4401395332 | 10.33965/is2024_202401l010 | W3161906559:p1:o66 | Pendiente de cotejo |
| W4415421906 | 10.15439/2025f7149 | W3161906559:p1:o70 | Pendiente de cotejo |
| W7111630975 |  | W3161906559:p1:o72 | Pendiente de cotejo |
| W7125630934 | 10.65391/r3311 | W3161906559:p1:o74 | Pendiente de cotejo |
| W7163814251 | 10.1007/978-3-032-28274-3_19 | W3161906559:p1:o77 | Pendiente de cotejo |
| W7167409999 | 10.6018/analesdoc.677461 | W3161906559:p1:o78 | Pendiente de cotejo |
| W7222850024 | 10.1016/j.datak.2026.102657 | W3161906559:p1:o84 | Pendiente de cotejo |
| W4405931524 |  | W4206325157:p1:o6 | Pendiente de cotejo |
| W4405931523 |  | W4206325157:p1:o9 | Pendiente de cotejo |
| W4313485721 |  | W4206325157:p1:o10 | Pendiente de cotejo |

Control: 4 + 1 + 1 + 2 + 1 + 38 = 47 registros. El original W4390048845 y el expediente principal Fonseca W7135479442 están dentro de los 38; no se añaden al denominador. Esta conciliación no altera etiquetas históricas, no modifica `piloto.csv` y no acredita una ronda de parada.

## Adenda: homónimos, tipos de rol y evidencia

Actualización de cuatro expedientes de la matriz inicial, sin cambiar la etiqueta D de origen:

| ID | Evidencia | Decisión de trabajo |
| --- | --- | --- |
| W4400020954 | Guizzardi et al., [texto editorial, DOI 10.1016/j.datak.2024.102325](https://www.sciencedirect.com/science/article/pii/S0169023X24000491), §§3.3–3.4, figs. 3–5. | **P técnico.** Un mismo modelo UML admite interpretar el tratamiento como vínculo de compromisos o como evento ocurrido. El proveedor institucional no es semánticamente idéntico al agente que realizó el acto. La manifestación es un mapeo propuesto, no identidad ni prueba de que todas las relaciones tienen un evento. |
| W4390048845 | Barcelos et al., [PDF FOIS, DOI 10.3233/FAIA231122](https://journals.sagepub.com/doi/pdf/10.3233/FAIA231122), reglas R09, R11, R13, R15 y R22; §4, preparación del conjunto de prueba. | **P técnico, limitado al esquema.** Distingue tipos de rol, fases y sus mixins; valida categorías a partir de una clasificación inicial y generalizaciones. El conjunto transforma HistoricalRole y HistoricalRoleMixin a Role y RoleMixin: no prueba que distinga ejercicio actual de histórico en instancias. El resumen IJCAI W4401023541 no aporta confirmación independiente. |
| W4390048733 | Baratella et al., [PDF FOIS, DOI 10.3233/FAIA231115](https://journals.sagepub.com/doi/pdf/10.3233/FAIA231115), §2.3, fig. 1, pp. 20–22. | **P para control negativo.** La entidad depositaria de confianza no tiene que ser un agente cognitivo. La creencia de quien confía sobre la capacidad de esa entidad no acredita la capacidad misma ni su manifestación. No es un modelo de nombramiento, facultad o delegación. |
| W4385709040 | Sales et al., [texto editorial, DOI 10.1016/j.datak.2023.102210](https://www.sciencedirect.com/science/article/pii/S0169023X23000708), §§1, 4–5 y 8. | **Contextual.** El catálogo describe metamodelo, serialización y estadísticas de modelos, no asignaciones ni actos observados. La referencia [12] identifica al capítulo [ER 2022](https://link.springer.com/chapter/10.1007/978-3-031-17995-2_1), W4312367825, como antecedente que extiende. Distintos DOI, una línea de trabajo; no se transfiere al capítulo el dictamen sin leerlo. |

**Casos de traducción propuestos** (entradas y salidas esperadas; no se afirma ejecución de pruebas):

| Entrada | Salida esperada | Afirmación que se debe rechazar |
| --- | --- | --- |
| Reserva confirmada, sin evento de atención | Conservar la reserva como evidencia de programación | Afirmar que la persona recibió atención |
| Evento con la participación de la persona y del proveedor, sin enlace a una relación contractual | Registrar ambas participaciones en el evento | Inventar un compromiso o identificar el evento con un contrato |
| Compromiso y evento enlazados por evidencia explícita de cumplimiento | Vincularlos conservando sus identidades y fechas distintas | Hacer equivalentes los tipos por compartir nombre |
| Creencia de que alguien es capaz, sin evidencia de capacidad o actuación | Registrar la creencia como afirmación atribuida | Dar por demostrada la cualificación o el ejercicio |

Balance de los 47 IDs: 4 a cotejar en expediente anterior, 1 con lectura reusada, 1 alias, 1 resumen derivado, 5 P para contraste, 1 contextual y 34 todavía en la cola dirigida. No se agregaron semillas ni se tomó una decisión final de inclusión.

## Conciliación con selección formal de main tras #240 · 2026-12-21

Verifiqué `main` en `b5f3f048e0d9d897051d672a03a24b7db1b2d933`. La [traza reproducible](verificar_conciliacion_r4_main.py) fija SHA-256 de cuatro entradas, comprueba los localizadores contra `cribado-r4.csv`, normaliza DOI y cruza por ID OpenAlex/DOI contra `registro-investigacion/piloto.csv`. La salida contiene la cola completa: 110 IDs, 111 apariciones y todas sus procedencias. El archivo `cola-r4-cotejada` de este branch es subconjunto de 86 IDs; el verificador confirma que todos concuerdan con la cola completa. No actualiza el instrumento ni la clasificación histórica. Los negativos de omisión y duplicación deben fallar en memoria.

En la cola completa el cribado aditivo por título/resumen es P=40, D=47, E1=23. En `main` ya hay diez I reutilizables, con pasaje localizado en el instrumento (cinco filas que antes eran P aditivo y cinco D); esas I ya forman parte del total del piloto y aquí no suman otra inclusión. Hay 35 P sin decisión textual registrada y 41 D cuya duda no se resuelve por la etiqueta: necesitan lectura localizada suficiente o documentar el impedimento. Los 23 E1 mantienen el motivo de etapa 1 en la salida R4; no se convierten en I. W4417469616 sigue A: hace falta cotejar el pasaje de la edición editorial del capítulo, pp. 348–365; el preprint no sustituye esa manifestación.

Las diez I reutilizables y pasajes exactos se enlazan desde [el balance del mapa](mapa-de-dependencias-cierre-20261219.md#estado-reconciliado-tras-integrar-240-en-main--corte-b5f3f04) y las filas 28–38 del `piloto.csv` fijado en `main`. La ruta de citas sigue abierta: R4 no constituye una ronda completa de citas sobre la cohorte elegible. Se requiere resolver selección textual, revisar las salientes en su registro separado y continuar citas entrantes sobre obras elegibles hasta una ronda completa sin nuevas obras elegibles. No lancé consultas a índices ni alteré E-05.

## Cotejo de evidencia ya disponible para los 35 P pendientes · 2026-12-21

Leí las fichas y pasajes ya versionados en las tres tandas de cotejo; no repetí sus lecturas. El [registro por ID/DOI/procedencia](evaluacion-textual-r4-p-pendientes-20261221.csv) deja **9 controles/comparaciones** con sección/página, mecanismo y límite y **2 contextuales** que no aportan asignación, facultad ni ejercicio al núcleo. No hay entre ellos una I nueva justificada; no altero `piloto.csv`.

Los otros **24** mantienen P. El registro especifica su DOI cuando existe, título, arista R4 y evidencia anterior (título/resumen y recibo). Falta un texto completo o pasaje verificable de la manifestación exacta; en varios casos el resumen no resuelve el mecanismo. No se infiere exclusión temática de esa falta. La siguiente acción por caso es obtener/cotejar la versión primaria y registrar un pasaje o conservar el impedimento de acceso con evidencia. El verificador `dictaminar_p_r4_disponibles.py` fija SHA-256 de sus entradas, concilia exactamente el conjunto de 35 y prueba omisión/duplicación.

## Adenda: seis expedientes de plataformas, implementación y artefactos

Se cotejaron pasajes de seis textos de la cola ya fijada. Clasifico como P solo cuando el texto aporta una distinción técnica sobre identidad, asignación, facultad o ejercicio. El soporte metodológico, sin un mecanismo nuevo para el núcleo, se registra como contextual. Las etiquetas siguen siendo propuestas de etapa 2.

| ID | Dictamen de lectura | Evidencia y límite |
| --- | --- | --- |
| W7135479442 | Contextual | Fonseca et al., [CEUR FOMI 2021](https://ceur-ws.org/Vol-2969/paper29-FOMI.pdf), §§3–3.3, listado 2. La arquitectura serializa, edita y valida modelos. La relación persona–escuela es una demostración de la API, no una regla nueva sobre asignación o ejercicio. Cotejo una sola vez para los dos IDs Fonseca. |
| W4312367825 | Contextual | Barcelos et al., [copia institucional ER 2022](https://ris.utwente.nl/ws/files/300279417/A_FAIR_Model.pdf#page=2), DOI 10.1007/978-3-031-17995-2_1, sección final y descripción del catálogo. Preserva las decisiones de diseño de los modelos, incluso errores, para que se puedan estudiar. Ni el catálogo ni su extensión de 2023 acreditan actos. |
| W4387492937 | P técnico | Derave et al., [artículo editorial depositado en Twente](https://ris.utwente.nl/ws/portalfiles/portal/361778411/1-s2.0-S0306437923001291-main.pdf), DOI 10.1016/j.is.2023.102293, §5.1, figs. 5–6. Separa público objetivo, afiliación efectiva, rol asignado, acción permitida y acto de usuario, empleado o software. El permiso operativo no es evidencia del acto ni de representación. |
| W4311858218 | P técnico | [Artículo editorial Frontiers](https://www.frontiersin.org/journals/computer-science/articles/10.3389/fcomp.2022.1020168/full), DOI 10.3389/fcomp.2022.1020168, figs. 1–3 y ejemplo de flattening de Customer. Persona y organización conservan identidad mientras asumen tipos de Cliente distintos en un contrato. La traducción a tablas por clase o por tipo de identidad modifica cómo quedan representados esos vínculos; no asumir que un identificador en una tabla de rol es un identificador nuevo de party. |
| W4385073874 | P técnico | Guizzardi et al., [PDF editorial en Twente](https://ris.utwente.nl/ws/portalfiles/portal/344600403/s10270-023-01115-3.pdf), DOI 10.1007/s10270-023-01115-3, figs. 8–9. La delegación de autonomía agrupa posiciones normativas relativas a tipos de acción u omisión y distingue requisito, nivel concedido y eventual deliberación. Es un patrón transferible de alcance; no declara que el sistema sea persona jurídica ni que el permiso pruebe ejercicio. |
| W4390048758 | Contextual | Bonino da Silva Santos et al., [preprint de autores](https://arxiv.org/html/2302.11894), §§2–4; [edición FOIS por DOI](https://journals.sagepub.com/doi/10.3233/FAIA231131). Distingue objeto informacional, materialización e identificación persistente para recursos digitales. Sirve para no tratar el registro de una party como la party misma, pero no especifica asignación, facultad ni ejercicio de rol. No se cotejó el preprint página por página con la edición FOIS. |

**Criterio de traducción para #29:** en la plataforma, un destinatario que no celebró el acuerdo no es un usuario afiliado; una persona afiliada y con rol asignado puede tener permiso sin haber actuado. Si aparece un evento generado por software, no adjudicarlo a esa persona sin evidencia que enlace la ejecución. En la traducción relacional conservar por separado la identidad de la party y la pertenencia contextual al rol.

**Control de avance:** 4 expedientes previos + 1 lectura reusada + 1 alias + 1 resumen dependiente + 8 P técnicos + 4 contextuales + 28 pendientes dirigidos = 47 IDs. No se crean semillas nuevas ni se cambian el cribado histórico y la selección formal.

## Adenda: diez cotejos de transformación, abstracción y validación

No toda publicación de OntoUML responde a la pregunta sobre roles. Distingo las reglas que se pueden contrastar de las herramientas y estudios cuyo aporte es metodológico. Para los dos trabajos de biblioteca se acreditó un caso común, no dos resultados independientes.

| ID | Dictamen | Pasaje localizado y alcance |
| --- | --- | --- |
| W4415421906 | P técnico | [Texto de actas](https://annals-csis.org/Volume_45/drp/pdf/7149.pdf), DOI 10.15439/2025f7149, §II y fig. 1, comparación de restricciones entre motores. El rol depende de una relación mediadora y la fase intrínseca tiene reglas distintas. El mapeo debe comprobar después de transformar el esquema que las restricciones siguen vigentes; eso no prueba ningún acto ni reproduce aquí las pruebas de los autores. |
| W4400614535 | P para control negativo | [Texto editorial en Twente](https://ris.utwente.nl/ws/portalfiles/portal/466045961/1-s2.0-S0169023X24000661-main.pdf), DOI 10.1016/j.datak.2024.102342, §§3.2–3.3, figs. 3–4. La simplificación experimental introduce deliberadamente una inferencia falsa: ser bibliotecario implica ser cliente de la biblioteca. Es un caso negativo para detectar reglas inventadas al simplificar roles; no es un resultado real de ocupación. |
| W4377249609 | Contextual; mismo caso | [Copia de actas en Twente](https://research.utwente.nl/files/359274287/978-3-031-33080-3_4.pdf), DOI 10.1007/978-3-031-33080-3_4, tarea 2 de entrevistas y fig. 2. La alteración Persona/Organización como subtipos de Cliente reproduce el mismo control de biblioteca; no contarlo dos veces. El trabajo estudia la percepción de abstracciones, no aporta otra regla independiente. |
| W4285187782 | Contextual | [Copia en Twente](https://ris.utwente.nl/ws/portalfiles/portal/369047401/Abstracting_Ontology_Driven_Conceptual_M.pdf), DOI 10.1007/978-3-031-05760-1_22, §§2–3.3. Las reglas de reescritura reducen relaciones parte–todo en objetos, aspectos y eventos. Útil para vistas, no para crear asignaciones o inferir actos ausentes del modelo original. |
| W4388201860 | Contextual | [Copia en Twente](https://ris.utwente.nl/ws/files/357714455/roma-kutz-calv-guiz-OntoCom-2023.pdf), DOI 10.1007/978-3-031-47112-4_19, base ontológica y formalización de un paso de reescritura. La garantía se aplica a la regla formalizada, no a cualquier simplificación ni a la autenticidad de las instancias de rol. |
| W4396617375 | Contextual | [Copia del autor en UniBZ](https://www.inf.unibz.it/~calvanese/papers/roma-calv-guiz-RCIS-2024.pdf), DOI 10.1007/978-3-031-59468-7_3, tabla 1, operaciones de abstracción y colapso. El prototipo transforma vistas de un modelo; no toma decisiones de asignación ni certifica actos. |
| W3211870718 | Contextual | [Copia de actas en Twente](https://ris.utwente.nl/ws/portalfiles/portal/359284615/978-3-030-91279-6_5.pdf), DOI 10.1007/978-3-030-91279-6_5, §§4.1–4.2. Las 15 simulaciones y 17 ejemplos permiten proponer restricciones faltantes de vehículos. Aprovechable como técnica de pruebas; restricciones aprendidas en un escenario no son evidencia transferible de mandatos o de reglas de negocio. |
| W4405376833 | P técnico | [PDF FOIS](https://journals.sagepub.com/doi/pdf/10.3233/FAIA241308), DOI 10.3233/FAIA241308, base ontológica y fig. 1. La sintaxis distingue el rol dependiente de un contrato de empleo del rol histórico dependiente de un evento. Es una opción para representar el esquema, no evidencia de que una persona concreta ejerció el rol. |
| W4312659764 | Contextual | [Copia de actas en Twente](https://ris.utwente.nl/ws/portalfiles/portal/300281899/978_3_031_17995_2_4.pdf), DOI 10.1007/978-3-031-17995-2_4, requisitos R1–R3 y transformación a conjuntos. Cuenta coapariciones en modelos, no asignaciones observadas. Frecuencia de un patrón no es universalidad. |
| W4411292743 | Contextual | [Artículo editorial Springer](https://link.springer.com/article/10.1007/s10270-025-01295-0), DOI 10.1007/s10270-025-01295-0, §2.1 y módulo de OntoUML, fig. 4 y algoritmo 3. Detecta estructuras recurrentes; que un rol y un vínculo aparezcan juntos en modelos no prueba equivalencia de significado ni autoriza trasladar su cardinalidad. |

**Regla comprobable para la traducción:** con una persona que figura como bibliotecaria y sin relación de cliente acreditada, una vista abreviada no puede devolver `Cliente=true` por el solo tipo de identidad, por tener empleo en la biblioteca ni por omitir el vínculo de cliente. Si la vista eliminó la relación que permitía verificarlo, el resultado es desconocido, no falso ni confirmado. Este es un caso propuesto a partir de los textos, no una prueba ejecutada.

Control acumulado de 47 IDs: 4 expedientes previos, 1 lectura reusada, 1 alias, 1 resumen dependiente, 11 P técnicos o de control, 11 contextuales, 18 pendientes dirigidos. Conservé el corte R4 y no marqué inclusiones formales.

## Adenda: capacidad, papel adquirido y realización; seis expedientes

Cotejo del 20-12-2026 (Ciudad de México) sobre los identificadores ya capturados. Los dictámenes son propuestas de trabajo: no sustituyen el cribado histórico ni crean inclusiones. No repetí consultas a proveedores ni incorporé nuevas obras.

| ID | Texto primario y localizador | Dictamen propuesto |
| --- | --- | --- |
| W4405931524 | [Toyoshima et al., FOUST 2024, §§2 y 3.3–3.4](https://ceur-ws.org/Vol-3882/foust-2.pdf) | **P para contraste.** Distingue una disposición interna preexistente del papel adquirido por una circunstancia externa. El papel puede existir sin manifestación. La piedra elegida como pisapapeles es un control de alcance: tener un rol en BFO no hace al portador una party. |
| W4405931523 | [Toyoshima, Barton y Koslicki, FOUST 2024, §§2 y 3.1–3.2](https://www.utwente.nl/en/eemcs/fois2024/resources/papers/toyoshima-koslicki-artifactual-functions.pdf) | **Contextual.** Trabajo distinto, pero declara su dependencia del marco anterior. Separa la disposición de diseño del uso alternativo realizado; no tomar ambos artículos como confirmaciones independientes ni trasladar la función del artefacto a un mandato de una party. |
| W4313485721 | [Toyoshima, Barton y Ethier, FOUST 2022, §§5–6](https://ceur-ws.org/Vol-3249/paper5-FOUST.pdf) | **Contextual.** Contrasta función de uso ligada a intención y función de uso más amplia ligada al uso; la opcionalidad del rol se discute como hipótesis. Antecedente de la misma línea, no modelo independiente de asignación institucional. |
| W4390048787 | [Borges et al., DOI 10.3233/FAIA231132, §§5–6 y fig. 4](https://journals.sagepub.com/doi/pdf/10.3233/FAIA231132) | **Contextual.** Su modelo separa descriptor, versión y distribuciones de un conjunto de datos; permite documentar procedencia, pero su relación de caracterización no asigna un rol a una party. |
| W4284964619 | [Reginato et al., DOI 10.3233/AO-220269, §§4.1–4.2 y §6/fig. 6](https://nemo.inf.ufes.br/wp-content/papercite-data/pdf/a_goal_oriented_framework_for_ontology_reuse_2022.pdf) | **Contextual.** GO-FOR relaciona actores, metas y fragmentos ontológicos reutilizables. Sirve para escoger fragmentos según el propósito, no para acreditar quién recibió o ejerció un rol. |
| W7135899607 | [Calhau et al., ER Forum 2023, §§3–4 y figs. 2–3](https://ceur-ws.org/Vol-3618/forum_paper_20.pdf) | **Contextual.** Distingue capacidades de componentes y el evento en que se manifiestan. En su ejemplo, la capacidad de la cerradura no prueba que alguien la haya usado ni que tuviera autoridad para hacerlo; el objeto de estudio es comportamiento del sistema. |

**Caso de contraste derivado (no ejecutado):** con una misma persona capaz de inspeccionar, una designación activa en expediente A, ninguna en B y ninguna acta en ambos, el modelo conserva la capacidad, registra solo la asignación de A y no infiere inspección en ninguno. Separadamente, un objeto usado como instrumento no adquiere identidad de party por participar en el evento.

```mermaid
flowchart LR
    P["Misma party"] --> C["Capacidad acreditada"]
    P --> A["Asignación vigente en A"]
    C -. "no prueba" .-> E["Ejercicio documentado"]
    A -. "no prueba" .-> E
    B["Expediente B"] --> N["Sin asignación acreditada"]
```

Balance de 47 identificadores: 4 ya trazados, 1 reutilizado, 1 alias, 1 derivado, 12 P para contraste, 16 contextuales y **12 cotejos dirigidos pendientes**. No cambia la ronda de citas ni se afirma el cierre E-05.

## Adenda: alcance de vistas y límites documentales de R4

20-12-2026, Ciudad de México. Revisión dirigida de los doce IDs que quedaban en esta cola. Conservo el D de la relectura original como antecedente. La columna final no es el instrumento de inclusión, y los casos derivados no se ejecutaron.

| ID | Fuente examinada y localizador | Propuesta de segunda lectura |
| --- | --- | --- |
| W7120487231 | [Silva, UFPE, 2023](https://repositorio.ufpe.br/bitstream/123456789/50033/1/TESE%20Tim%C3%B3teo%20Gomes%20da%20Silva.pdf), §6.1.4.5/Quadro 19, pp. 138–139; Quadro 31, pp. 176–177 | **P para contraste.** Onto4CAAL distingue roles de personas y organizaciones; su restricción existencial de Stakeholder no identifica un requisito específico ni documenta el acto de definirlo. La equiparación de organización con fabricante del caso Onto4Elev no se exporta al modelo general. |
| W4411096111 | [Romanenko et al., 10.1007/978-3-031-94590-8_17](https://www.inf.unibz.it/~calvanese/papers/roma-calv-guiz-CAiSE-forum-2025.pdf), §§2–4, fig. 1, tabla 2 | **P para contraste.** Empleo docente y matrícula estudiantil tienen fundamentos distintos en la vista. El ejemplo omite eventos y situaciones: permite contestar por el vínculo, no acreditar que se impartió una clase. No es evidencia de ejercicio independiente de la línea ExpO. |
| W7222850024 | [Guimarães et al., 10.1016/j.datak.2026.102657](https://www.sciencedirect.com/science/article/pii/S0169023X26001047), §§4.2 y 4.4, fig. 3 | **Control metodológico, sin acreditar elegibilidad temporal.** Conservar una identidad de aeropuerto con vínculos distintos a origen y destino; no confundir una asociación opcional sin valor con la pérdida de la asociación en el esquema. No acredita que la infraestructura sea una party. El índice conserva 2026, la revista fecha el número en enero de 2027; no está confirmada una fecha de disponibilidad que satisfaga el corte del 12-12-2026. |
| W4416739650 | [Guimarães et al., 10.1007/978-3-032-12063-2_8](https://lirias.kuleuven.be/retrieve/fa7d27fd-b8c5-4372-b295-4de69336e10d#page=137), §§3.5, 4, 6–7, pp. 124–129 | **Contextual.** La revisión de dominio detecta una relación mal atribuida a WorkLine–Material en lugar de OrderOperation, aparte de la evaluación sintáctica. Sirve para revisar modelos inferidos, no aporta un mecanismo de asignación. Publicación distinta de W7222850024. |
| W4381163589 | [Carvalho et al., 10.1109/ACCESS.2023.3287796](https://www.researchgate.net/publication/371720524_ER_A_Conceptual_Model_for_Distributed_Multilayer_Systems), versión de autor, caso TPC-H y conclusión | **Contextual.** ER+ representa movimiento y transformación de datos entre ubicaciones; una ubicación en el flujo no acredita participación o ejercicio de una party. |
| W4321371992 | [Rodionov, 10.17587/it.29.72-83](https://journals.eco-vector.com/1684-6400/article/view/702701), §4 y conclusión, pp. 79–81, figs. 11–14 | **Contextual.** Las restricciones sobre vehículos, cargas y rutas se refieren a combinaciones permitidas en la organización del transporte. No documentan el transporte ocurrido ni asignan la función institucional de transportista. |
| W7167409999 | [Campos: ficha editorial](https://revistas.um.es/analesdoc/article/view/677461) y [PDF](https://revistas.um.es/analesdoc/article/download/677461/404891), §§1 y 4 | **Contextual.** Presenta perspectivas sobre elementos de metamodelo; su alcance deja fuera relaciones y atributos. La ficha y R4 dicen 10.6018/analesdoc.677461 y el encabezado del PDF 10.6018/analesdoc.667461. Retengo ambos datos como discrepancia editorial, sin contar otra obra. |
| W4412097889 | [Mylopoulos et al., 10.1016/j.datak.2025.102483](https://research.utwente.nl/en/publications/conceptual-modeling-foundations-a-historical-perspective-and-a-vi/), §4.1, refs. 75–76 | **Contextual.** Ejemplifica un patrón jurídico existente con el matrimonio, derechos, deberes y potestades. Es un puntero al patrón, no un modelo independiente de asignación o de ocurrencia. |
| W4401395332 | [Pokorný et al., IADIS, 10.33965/is2024_202401l010](https://mail.iadisportal.org/digital-library/instantiation-of-ontouml-models-in-multi-labeled-graph-databases), pp. 78–86 | **A.** Ficha y resumen confirmados. El enlace Full Contents no entregó texto en esta revisión. Falta cotejar cómo preserva las etiquetas heredadas del rol en instancias, no decidirlo por el resumen. |
| W7111630975 | [Registro exacto de R4](https://github.com/xiidigital/PartyRole-Spec/blob/72213fb0c0caa43dce04eb1720283ce02670b0f1/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r4-20261220/cribado-aditivo-resumen-r4.csv), Antunes, 2025 | **A.** No localicé el texto del título portugués de autor único; el [artículo en inglés](https://journals.sagepub.com/doi/abs/10.1177/15705838251383667) tiene otra autoría y no lo sustituye. |
| W7125630934 | [Hampton, Powley y Banham, SCSC 33(3)](https://scsc.uk/resources/citation_r3311.html), 10.65391/r3311 | **A.** Ficha del boletín confirmada; el [PDF de la pieza](https://scsc.uk/r3311.pdf) no entregó texto en esta revisión. Falta verificar si es solo divulgación del metamodelo o incluye una restricción aplicable. |
| W7163814251 | [Weigand et al., Tilburg](https://research.tilburguniversity.edu/en/publications/separation-of-concerns-in-ontology-driven-conceptual-modeling/), 10.1007/978-3-032-28274-3_19, pp. 296–311 | **A.** Metadatos y resumen confirman una vista conceptual y tres vistas de dependencias; falta el capítulo para evaluar qué distinciones preserva explícitamente. Prioridad de acceso de este tramo. |

```mermaid
flowchart LR
    V["Vista o esquema"] --> R["Vínculo o restricción"]
    R -. "no acredita" .-> A["Acto identificable"]
    E["Evidencia del evento"] --> A
```

**Balance trazable de los 47 IDs:** 4 ya cotejados en rondas anteriores, 1 reutilizado, 1 alias, 1 derivado, 14 P para contraste, 22 contextuales (incluido el control con reserva temporal), 4 A. Termina el recorrido dirigido de esta cola, no la selección formal ni la parada de citas de E-05. Los cuatro A no se cuentan como exclusiones y no sustituyen otros expedientes de acceso pendientes.

## Resultado de los cuatro expedientes remitidos a R2

20-12-2026, Ciudad de México. Cotejo aditivo de las cuatro rutas «reabrir expediente de citas previo». Emparejé por ID: R2 conserva aristas hacia Steimann 2000 y R4 hacia el artículo powerJava de 2007, W2133727307. Mantengo dos procedencias por obra; no incorporo cuatro obras nuevas ni heredo una decisión por aparecer en dos rondas.

| Obra y procedencia archivada | Lectura y decisión de trabajo | Comprobación documental |
| --- | --- | --- |
| W2272042402 · [R2 p2:49](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/citing_pairs.jsonl#L149), [R4 p1:16](https://github.com/xiidigital/PartyRole-Spec/blob/72f38b221c28100a1c2e505ed00e47cb38da9241/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r4-20261220/cribado-r4.csv#L17) | **P técnica acotada.** [Helena@Work, copia de autor en LMU](https://www.pst.ifi.lmu.de/Personen/team/klarl/helena/papers/isola14_final.pdf), §§3.1–3.2, defs. 1–3, figs. 2–3, distingue tipo de componente admisible, instancia de rol adoptada y estado del comportamiento. Obtener una referencia a una instancia existente tampoco equivale a crearla. La multiplicidad pertenece al ensamble y tipo de rol. La aptitud para ser ejecutor no prueba adopción o ejecución. | Ref. 17 Steimann; ref. 3 powerJava coincide por título, año y revista con JOT 2007, DOI `10.5381/jot.2007.6.2.a1`, pese a la cadena de autores defectuosa. Conservo esa cadena sin corregir el histórico. |
| W1702147533 · [R2 p3:72](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/citing_pairs.jsonl#L272), [R4 p1:33](https://github.com/xiidigital/PartyRole-Spec/blob/72f38b221c28100a1c2e505ed00e47cb38da9241/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r4-20261220/cribado-r4.csv#L34) | **Contextual con texto.** [I-Java, copia abierta](https://citeseerx.ist.psu.edu/document?doi=38b6610b05f916c39467d1a6e416f674bb78d58a&repid=rep1&type=pdf#page=1), §§2–4. Completar métodos de objetos por composición no es asignar una posición. §4 contrapone esta operación de bajo nivel con los roles de powerJava. No aporta nombramiento, representación ni evidencia de acto de negocio. | [Edición Springer](https://link.springer.com/chapter/10.1007/978-3-642-02655-3_4), refs. 32 Steimann y 4 powerJava 2007. |
| W15871500 · [R2 p4:91](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/citing_pairs.jsonl#L391), [R4 p1:48](https://github.com/xiidigital/PartyRole-Spec/blob/72f38b221c28100a1c2e505ed00e47cb38da9241/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r4-20261220/cribado-r4.csv#L49) | **Contextual provisional, solo resumen y bibliografía.** [Edición Springer](https://link.springer.com/chapter/10.1007/978-3-642-54092-9_7), pp. 94–109. Compara técnicas para reducir duplicación de código en JHotDraw. El resumen no acredita un mecanismo de parties y roles; no dictamino el cuerpo sin verificarlo. Retengo 2013 capturado y la cita de edición 2014 por separado. | Refs. 13 Steimann 2000 y 26 powerJava 2007. La ref. 29 corresponde a otro trabajo de Steimann. |
| W2740307432 · [R2 p5:14](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/citing_pairs.jsonl#L414), [R4 p1:53](https://github.com/xiidigital/PartyRole-Spec/blob/72f38b221c28100a1c2e505ed00e47cb38da9241/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r4-20261220/cribado-r4.csv#L54) | **P técnica acotada.** [Edición WOA pp. 28–36, depósito exacto](https://iris.unito.it/handle/2318/1646135), [PDF editorial](https://iris.unito.it/retrieve/e27ce42c-04ee-2581-e053-d805fe0acbaa/woa2008.pdf), §II.B–C, ejemplo 2; §III, def. 1 y ejemplo 4. Una operación compatible en forma aislada puede invalidar una precondición posterior. Separar plaza de servicio, vinculación y traza compatible derivada; esta última no acredita ejecución real ni autoridad. | El texto y bibliografía de esta edición no corroboran las dos aristas históricas. La [revisión EUMAS del mismo título](https://www.matteobaldoni.it/pubs/types/Baldoni--TIPO_W_bib.html) es otra edición; no atribuyo a ninguna el origen del par indexado. |

**Controles transferibles propuestos, no ejecutados:** conservar el identificador del componente si cambia de rol y no reconstruir la ejecución a partir de elegibilidad o adopción (Helena); en una sustitución, comparar precondiciones posteriores de la interacción, no solo la compatibilidad local del reemplazo (WOA). Balance de esta adenda: dos propuestas P acotadas, un contextual con texto y un contextual provisional. No altera la matriz de ruteo ni los recibos. Cero inclusiones, cero consultas nuevas y sin cierre de ronda E-05.

## Segunda etapa: qué incorporar al contraste y qué dejar como control

20-12-2026, Ciudad de México. Volví a los pasajes editoriales de tres casos ya marcados P en esta cola. El dictamen de trabajo distingue una contribución que puede poblar un eje de la matriz de un control que ayuda a no extraer una conclusión errónea. Las propuestas de incorporación están en este borrador; no son I formal en el instrumento ni motivo para ejecutar consultas nuevas.

| ID | Dictamen de segunda etapa | Transferencia concreta y límite |
| --- | --- | --- |
| W4387492937 | **Propongo incorporar al contraste de asignación y ejercicio.** Derave et al., [versión publicada alojada en Twente](https://ris.utwente.nl/ws/portalfiles/portal/361778411/1-s2.0-S0306437923001291-main.pdf#page=1), DOI `10.1016/j.is.2023.102293`, §5.1, figs. 5–7. | El acuerdo surge de la acción de afiliación; una acción específica puede cambiar la asignación del rol. Las acciones de interacción se representan aparte. Conservo afiliación, asignación, permiso y evento como relaciones distintas. Si la cuenta está afiliada pero no hay asignación de oferente o una oferta concreta, no se deducen ni esa asignación ni la acción. El permiso del sistema no acredita representación. Año de sede: 2024; publicación electrónica: 2023. |
| W4400020954 | **Propongo incorporar al contraste de vínculo y acto.** Guizzardi y Guarino, [versión publicada alojada en Twente](https://ris.utwente.nl/ws/portalfiles/portal/466045729/1-s2.0-S0169023X24000491-main.pdf), DOI `10.1016/j.datak.2024.102325`, §§3.3–3.4, figs. 3–5, especialmente p. 11. | Un mismo enunciado UML sobre tratamiento puede respaldarse mediante un vínculo de compromisos o mediante una ocurrencia. Antes de mapear, exigir de la fuente qué hecho pretende representar; compartir paciente y proveedor no vuelve equivalentes ambas lecturas. El caso clínico ilustra una distinción general, no fija una cardinalidad ni identifica a quien ejecutó un tratamiento real. |
| W4390048733 | **Conservar como control conceptual, no proponer como modelo de asignación.** Baratella et al., [PDF FOIS](https://journals.sagepub.com/doi/pdf/10.3233/FAIA231115), §2.3 y principios de §3, incluido el 7. | El destinatario de confianza puede no ser un agente cognitivo. La atribución desde quien confía no sustituye evidencia de capacidad o ejercicio. Útil para rechazar la inferencia automática «entidad de confianza → party facultada»; no añade un mecanismo de nombramiento o participación. |

No convertí una prueba conceptual en ejecución. En este intento, el acceso exacto a Pokorný sigue sin entregar el PDF (IADIS y verificación de ficha en CTU); tampoco entregaron texto los enlaces al artículo y al número completo de SCSC. Sigue pendiente el texto portugués de Antunes. Conservo esos expedientes como A y no vuelvo a repetir los mismos enlaces en el siguiente bloque. Estos pasajes disponibles permitieron avanzar sin esperar por ellos ni acudir a un índice.

## Segunda etapa: cinco dictámenes de autoridad, traducción y vigencia

20-12-2026, Ciudad de México. Continúo con cinco P ya recuperadas; no abro otra búsqueda bibliográfica ni agrego filas al instrumento de #240. Cotejé las fuentes y separé dos propuestas para el contraste central de tres controles especializados. El aporte central debe explicar una relación que el modelo de parties y roles necesite representar; un mecanismo de serialización, interfaz o persistencia puede ayudar sin añadir una relación general nueva.

| ID | Dictamen de etapa 2 en esta rama | Evidencia, transferencia y contraejemplo |
| --- | --- | --- |
| W4385073874 | **Propuesta para el contraste central: alcance de la delegación.** | [Versión editorial en Twente](https://ris.utwente.nl/ws/portalfiles/portal/344600403/s10270-023-01115-3.pdf), DOI `10.1007/s10270-023-01115-3`, figs. 8–9 y pasaje de posiciones referidas a tipos de acción u omisión. Distingue requerir cierto nivel, conceder posiciones concretas y deliberar o actuar. Si se delega elegir una ruta, no se infiere permiso sobre otra decisión ni que el recorrido tuvo lugar. La aplicación a sistemas artificiales no demuestra personalidad jurídica. |
| W4311858218 | **Propuesta para el contraste central: identidad y alcance al traducir esquemas.** | [Versión editorial, §3.1.1 y §4.3.2](https://www.frontiersin.org/journals/computer-science/articles/10.3389/fcomp.2022.1020168/full), DOI `10.3389/fcomp.2022.1020168`, MC1–MC2, fig. 4 y listado 2. Al desplegar Cliente en Cliente personal y corporativo, la cardinalidad del contrato se aplica a la unión, no a cada tabla por separado. En el ejemplo, un contrato con un cliente en cada rama viola la cota superior conjunta aunque cada rama individual la respete. No exporto esa cardinalidad como universal; preservo también el criterio de identidad de cada tipo de portador. |
| W4415421906 | **Control de implementación, no segundo modelo de rol.** | [Actas FedCSIS, §II y fig. 1; comparación final de motores](https://annals-csis.org/Volume_45/drp/pdf/7149.pdf), DOI `10.15439/2025f7149`. Rol mediado y fase intrínseca se distinguen en el esquema; el mecanismo ensayado por los autores es la realización de restricciones en bases relacionales. Una FK aislada no demuestra que la transformación preserve todas las restricciones ni que se haya asignado o ejercido el rol. Su evidencia se conserva para el contraste de implementación. |
| W4405376833 | **Control de expresividad, sin evidencia de ocurrencia.** | [Coutinho et al., PDF FOIS, fig. 1 y listado 1](https://journals.sagepub.com/doi/pdf/10.3233/FAIA241308), DOI `10.3233/FAIA241308`. El texto admite categorías de fase, rol e histórico. El listado 1 distingue persona, estudiante universitario, empleado y profesor a nivel de tipos; no contiene la traza de una persona ni un evento de clase. La disponibilidad de la etiqueta histórica no rellena un intervalo ni convierte el pasado en asignación vigente. |
| W4411096111 | **Control de vistas, contextual para el eje vínculo frente a acto.** | [Romanenko et al., copia de autor en UniBz](https://www.inf.unibz.it/~calvanese/papers/roma-calv-guiz-CAiSE-forum-2025.pdf), DOI `10.1007/978-3-031-94590-8_17`, §§2–4, fig. 1 y tabla 2. La vista muestra relaciones distintas para docencia y matrícula y permite que el mismo portador aparezca en roles diferentes. Omite por alcance eventos y situaciones. La pregunta «¿impartió la clase?» queda sin respuesta con esa vista, no se responde «no». No se cuenta como una validación independiente de eventos en la línea ExpO. |

**Saldo de las dos tandas de etapa 2 de esta adenda:** ocho expedientes con dictamen: cuatro propuestas para contraste central y cuatro controles, sin nuevas inclusiones formales. Quedan fuera de esta tanda los otros P y los expedientes A; los criterios E-05, los conteos de R4 y sus precedencias permanecen intactos. No ejecuté pruebas de bases de datos: los contraejemplos describen resultados esperados que se pueden reutilizar como casos de verificación.

## Segunda etapa: seis dictámenes para completar la tanda técnica de 14

20-12-2026, Ciudad de México. Termino la revisión de segunda etapa de los 14 P técnicos del balance de la cola de 47, separada de los cuatro expedientes remitidos a R2. «Propuesta» indica que el pasaje aporta un eje al modelo central; «control» preserva evidencia útil sin tratarla como otro modelo general ni otra confirmación independiente.

| ID | Dictamen | Evidencia y resultado transferible |
| --- | --- | --- |
| W4405376743 | **Propuesta central: cualificación frente a desempeño.** | Calhau et al., [Core-O, versión en Twente](https://ris.utwente.nl/ws/portalfiles/portal/480982690/FAIA-394-FAIA241289.pdf), DOI `10.3233/FAIA241289`, §§2, 4–5, figs. 2–3 y 5. Separo el tipo de competencia que exige una ocupación, la capacidad de una persona, la evidencia de esa capacidad y su manifestación en una tarea. Un certificado o producto de una tarea anterior no acredita nombramiento, autoridad ni ejecución de otra tarea. |
| W4417469616 | **Propuesta central con reserva de edición: participación frente a relación persistente.** | Hooshyar et al., [prepublicación de autores](https://arxiv.org/html/2512.14425), §§4–5, fig. 3 y ejemplo de compra; [ficha editorial CAiSE 2026](https://link.springer.com/chapter/10.1007/978-3-032-28117-3_20). Distingue objetos que conservan identidad de la parte del evento que depende de cada participante. Puedo registrar artículo, comprador y comerciante en el mismo evento sin tiparlos a todos como parties ni derivar un mandato del evento. No reclamo correspondencia página por página con la edición Springer. |
| W4390048845 | **Control de pérdida semántica.** | Barcelos et al., [PDF FOIS](https://journals.sagepub.com/doi/pdf/10.3233/FAIA231122), §4 y reglas de clasificación del esquema. La preparación del conjunto colapsa las categorías de rol histórico en las de rol. Un clasificador puede acertar en «rol» y aun así perder la diferencia entre vigente e histórico; su prueba no cubre esa distinción de instancias. El resumen IJCAI W4401023541 conserva su procedencia sin contar como prueba independiente. |
| W4400614535 | **Control negativo de abstracción.** | [Edición en Twente](https://ris.utwente.nl/ws/portalfiles/portal/466045961/1-s2.0-S0169023X24000661-main.pdf), DOI `10.1016/j.datak.2024.102342`, §§3.2–3.3, fig. 4. La simplificación experimental inventa que todo bibliotecario es cliente. Conservar un tipo común o simplificar el diagrama no autoriza asignarlo a nuevas personas. El ejemplo alterado se usa precisamente como error a detectar, no como regla. |
| W4405931524 | **Control de alcance del portador.** | [FOUST 2024](https://ceur-ws.org/Vol-3882/foust-2.pdf), §§2 y 3.3–3.4. Una disposición intrínseca y el papel que se adquiere en un contexto no son el mismo dato. El ejemplo del pisapapeles es un contraejemplo a «si puede cumplir un papel, entonces es una party». Conservo el límite conceptual; no suma una fuente independiente de autoridad institucional. |
| W7120487231 | **Control de inferencia de dominio.** | [Tesis UFPE](https://repositorio.ufpe.br/bitstream/123456789/50033/1/TESE%20Tim%C3%B3teo%20Gomes%20da%20Silva.pdf#page=196), Quadro 19, p. 139 y Quadro 31, pp. 176–177. La clase Stakeholder impone que exista un requisito definido; eso no proporciona un identificador de requisito, un acto observado ni un mandato. Distingo roles de persona frente a organización y dejo la identificación local de fabricante en el modelo Onto4Elev, sin generalizarla. |

**Cierre de esta tanda de lectura:** 14 de 14 con dictamen de trabajo (6 propuestas centrales y 8 controles), no 14 inclusiones. Entre las seis, una mantiene reserva de edición. Los cuatro A de la cola siguen abiertos y el histórico R4 no cambia. La siguiente integración debe registrar las decisiones definitivas en el instrumento por ID y sus órdenes de cita, sin duplicar los recibos recuperados. No se ejecutaron los controles conceptuales ni se declaró cerrada la fase.

## Conciliación reproducible de los 47 D frente a dictámenes existentes · 2026-12-22

El corte previo contra el instrumento de `main` contaba 41 D sin decisión formal reutilizable; eso no equivalía a 41 expedientes sin dictamen. Esta [matriz por ID, DOI y procedencia](evaluacion-disposiciones-r4-d-20261222.csv) conserva las etiquetas de origen y conecta cada fila con su rastro individual en este documento. La genera [reconciliar_d_r4.py](reconciliar_d_r4.py), que valida la cola fijada y sus negativos.

| Estado conciliado | Filas | Alcance |
| --- | ---: | --- |
| I formal reutilizable de `main` | 5 | Ya integradas en `piloto.csv`; no se añaden de nuevo. |
| Dictamen aditivo documentado | 36 | Evidencia textual/contextual ya registrada; propuestas y controles, no inclusiones oficiales. |
| Pendiente real | 6 | Falta de versión, texto o cuerpo suficiente para dictaminar. |
| **Total** | **47** | 47 IDs únicos; disjuntos de las 35 P pendientes. |

Pendientes reales: W4417469616 requiere cotejar el capítulo editorial Springer, pp. 348–365; W4401395332, texto completo IADIS; W7111630975, el texto portugués de autor único; W7125630934, el PDF de la pieza r3311; W7163814251, el capítulo pp. 296–311; W15871500, el cuerpo de la edición exacta, pues el expediente solo tiene resumen y bibliografía. Los cinco primeros tienen una brecha de acceso o cotejo identificada; el último carece de lectura del cuerpo. No se tratan como exclusiones.

El recuento **41** del cruce anterior permanece como cifra histórica de D que entonces no tenían I formal en `main`: 36 cuentan ahora con disposición de etapa 2 ya documentada y 5 siguen realmente pendientes. Junto con las cinco I preexistentes, la partición de 47 queda 5 + 36 + 6, ya que W4417469616 era A formal en `main` y permanece en pendiente por versión. No cambié el R4, `piloto.csv`, las etiquetas ni la selección oficial. Este corte no crea dictámenes nuevos: reconcilia disposiciones ya registradas. Los dos negativos (omisión y duplicación) fallan como se espera; no se han hecho búsquedas nuevas.
