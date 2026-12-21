# R4 · Tercera tanda: calificación, activación y ejercicio

Fecha: 2026-12-20, Ciudad de México. Últimos nueve registros de la primera pasada dirigida sobre los 19 P sin coincidencia previa de la [cola R4](cola-r4-cotejada-20261220.csv). Se usaron rutas directas y consultas de título exacto para localizar esas obras, sin búsquedas temáticas nuevas ni tráfico a OpenAlex, Crossref o Scopus. Los dictámenes siguientes no son inclusiones formales.

| Registro | Fuente primaria y localizador | Dictamen provisional |
| --- | --- | --- |
| W33605851 | Baldoni, Baroglio y Capuzzimati, [ficha del capítulo](https://link.springer.com/chapter/10.1007/978-3-319-14484-9_20), pp. 388–405; [copia institucional EMAS](https://iris.unito.it/retrieve/e27ce429-1d0a-2581-e053-d805fe0acbaa/2014_EMAS_4aperto.pdf#page=3), definiciones 2–3. La copia identifica la versión de taller; no se equipara página por página con Springer. | **P técnico.** El tipo del rol recoge compromisos posibles de las acciones y la compatibilidad exige que el agente pueda satisfacerlos. El chequeo se aplica al asumir el rol; compatibilidad no equivale a asignación ni acredita cumplimiento. |
| W2145906432 | Kamina y Tamai, [texto COP 2009](https://soft.vub.ac.be/cop09/papers/a4-kamina.pdf), §§2.3–2.4, 2.6. DOI 10.1145/1562112.1562116. | **P técnico.** NextEJ separa vínculo persistente, activación en un contexto y desvinculación. Fuera del ámbito la instancia puede conservar su estado sin habilitar invocaciones. El ámbito de ejecución no equivale a la vigencia de un mandato. |
| W2130311044 | Monpratarnchai y Tamai, [texto del autor ECTICON 2008](https://ttamai.sakura.ne.jp/pub/ECTICON08.pdf), §§II–III, fig. 1. DOI 10.1109/ECTICON.2008.4600367. | **P técnico.** EpsilonJ modela jugador, rol y contexto, y la vinculación habilita operaciones por despacho. Es antecedente de NextEJ según la comparación explícita de Kamina y Tamai §2.3; no son dos confirmaciones independientes del mecanismo de activación de NextEJ. |
| W2012264922 | Tamai y Monpratarnchai, [referencia del autor](https://ttamai.sakura.ne.jp/publications.html), APSEC 2014, pp. 110–117, DOI 10.1109/APSEC.2014.25. | **Pendiente de texto.** Referencia identificada; no se verificaron pasajes. No importar resultados de EpsilonJ a este trabajo. |
| W2117520906 | Monpratarnchai y Tamai, [referencia del autor](https://ttamai.sakura.ne.jp/epsilon-publications.html), EASe 2011, pp. 69–78, DOI 10.1109/EASE.2011.12. | **Pendiente de texto.** Referencia identificada; no se verificaron pasajes ni el resultado del caso. |
| W1967195989 | Boella, Cerisara y Grenna, [texto en actas WOA 2009](https://www.ailab.unipr.it/woa09/papers/Boella.pdf), fig. 6 y descripción de despacho y sesión. Registro DOI 10.1145/1562100.1562106; no se comprobó identidad de archivos con la edición ACM. | **P técnico.** En la aplicación derivada de powerJava, la identidad del usuario y su rol activo en una sesión son datos distintos; el rol activo gobierna el despacho y la instancia puede persistirse. No confundir autenticación, rol activo y registro del acto ejecutado. Es una aplicación de powerJava, no evidencia independiente de sus principios. |
| W2160536524 | Hu, Mao y Chen, [edición 2013](https://www.jsoftware.us/vol8/jsw0801-20.pdf), §IV, reglas de transición del agente. DOI 10.4304/jsw.8.1.151-159. | **P técnico.** OragentL mantiene roles asumidos con estado y colas de comportamientos activos e inactivos; asumir o activar el rol no constituye ejecución de cada comportamiento. |
| W2324096654 | Hu, Mao y Chen, [texto editorial depositado por Mao](https://www.researchgate.net/publication/259603929_jiyuzuzhidemianxiang_Agent_chengxushejijiqiyuyan_Oragent), 2012, pp. 2923–2936, §3.2.1. DOI 10.3724/SP.J.1001.2012.04298. | **P técnico.** El rol está ligado a un grupo; la semántica distingue asumir, dejar, activar y desactivar, con precondiciones del modelo. Comparte autores y familia técnica con OragentL; no contar como dos corroboraciones independientes ni afirmar identidad de versiones. |
| W2325923102 | Tang, Peng, Ren y Cui, [PDF de revista](https://files.sciengine.com/pdfs/1000-9825/273C408D7B16469FA8C56663660123D2.pdf), 2011, pp. 2020–2035, §§3.1.1–3.1.3. DOI 10.3724/SP.J.1001.2011.03846. | **P técnico.** DR separa objeto fuente y objeto rol durante creación y reenvío de mensajes. Su delegación es una operación de software, no mandato jurídico; este caso sirve para que el modelo no los confunda. |

```mermaid
flowchart LR
    T["Tipo de rol"] --> C["Cualificación comprobada"]
    C -. "No implica asignación" .-> V["Vínculo al contexto"]
    V --> A["Activación"]
    A -. "No implica que ocurrió" .-> E["Acto observado"]
```

**Balance de las tres tandas:** 19/19 registros atendidos en esta pasada: 12 P con texto para contraste, un contextual y seis pendientes de evidencia. Los recuentos son por registro revisado, no por mecanismo independiente; las familias con dependencias se conservan explícitas. Esto no resuelve los dudosos de R4, no modifica `piloto.csv` y no equivale a una ronda de citas sin nuevas obras elegibles.

## Dictamen de segunda etapa · 2026-12-20 (Ciudad de México)

Responsable: cuenta del repositorio. Alcance: los **19 P adicionales** de esta cola, distintos de los 14 derivados de la conciliación de dudosos. Se toman los pasajes y reservas de las [tandas 1](cotejo-texto-r4-tanda-01-20261220.md), [2](cotejo-texto-r4-tanda-02-20261220.md) y 3. La primera tanda se lee con su adenda de acceso. La siguiente tabla separa aptitud de inclusión: una propuesta al núcleo no es I asentada ni semilla de una ronda cerrada; usar una obra como control tampoco significa excluirla por tema.

| ID | Dictamen | Regla que aporta o límite que prueba |
| --- | --- | --- |
| W7140189198 | Propuesta al núcleo | gUFO §§4.2.3–4.3: representar vínculo con intervalo y participación en evento como hechos distintos. Un contrato vigente sin entrega es un caso negativo de inferencia del acto. |
| W4319881075 | Propuesta al núcleo | COFRIS §§5.2–5.3, figs. 5, 7–8: licencia o capacidad, rol transaccional, compromiso por aceptación y cumplimiento admiten evidencia diferente. Aceptar una oferta no prueba cobro ni poder de quien la presentó. Su capítulo previo no se cuenta como confirmación independiente. |
| W3199651620 | Propuesta al núcleo | §§4.6–4.7: la relación selecciona roles, pero el proveedor de identidad sigue siendo un tipo distinto. El alquiler incluye cliente y vehículo sin convertir a ambos en parties. Es un resultado de extracción del modelo, no evidencia de una asignación individual. Comparte familia conceptual con gUFO; cumple una función distinta y no se suma como réplica independiente. |
| W2145906432 | Propuesta al núcleo | NextEJ §§2.3–2.4 y 2.6: se puede conservar el estado del vínculo y cambiar su activación contextual. Un rol inactivo puede seguir asignado. Es semántica de software, no estado jurídico. |
| W2160536524 | Propuesta al núcleo | OragentL §IV: las transiciones sobre rol y colas separan asumir o activar de ejecutar un comportamiento. No se exige que un modelo de parties reproduzca las colas del lenguaje. |
| W4417539639 | Control de portador | Neuhaus §§2.1–2.3 y 4: conservar la distinción portador/realización; prueba la frontera de roles que no tienen una party por portadora. No generalizar una propuesta de BFO como si fuera la versión vigente. |
| W4317615175 | Control de puesto vacante, reserva de manifestación | §§4.1.1 y 4.1.4 de la copia de autor: puesto ≠ titular ≠ rol desempeñado; conservar el contraste sin convertir la paginación provisional en referencia editorial. |
| W33605851 | Control de calificación, reserva de manifestación | EMAS, defs. 2–3: que las capacidades permitan asumir un rol no prueba que se asignó ni que se cumplieron sus compromisos. No atribuir al capítulo paginación de la copia de taller. |
| W2130311044 | Control genealógico | EpsilonJ §§II–III: jugador/rol/contexto para despacho. Antecedente explícito de NextEJ; no duplicar peso ni atribuirle sus reglas de activación. |
| W1967195989 | Control de sesión | WOA fig. 6: distinguir identidad autenticada, rol activo y acto; aplicación de powerJava, no corroboración independiente. No trasladar la fig. 6 a otra manifestación sin cotejo. |
| W2324096654 | Control genealógico | Oragent §3.2.1: pertenencia, asunción y desactivación en la familia de OragentL; conservar ambos DOI y no contar dos corroboraciones independientes. |
| W2325923102 | Control de delegación técnica | DR §§3.1.1–3.1.3: reenviar un mensaje a un objeto rol no constituye representación legal ni certifica que ocurrió el acto de negocio. |
| W7214353445 | Contextual | Prepublicación §§1–2: metatipo y tipo no se confunden; no aporta regla de asignación, facultad ni ejercicio para el núcleo. |
| W3206217478 | A · acceso | Falta el capítulo de ER 2021, pp. 315–329; el artículo de 2023 resuelve la genealogía, no la lectura del capítulo. |
| W3102588535 | A · acceso | Falta el texto PoEM 2020, pp. 211–227; no heredar automáticamente los resultados del artículo de 2022. |
| W1515209525 | A · acceso | Falta el adjunto de ORBilu o texto exacto del DOI; el resumen no basta para determinar cuándo JADE habilita poderes. |
| W4390098418 | A · alcance documental | Solo se cotejó una página. Verificar si es el artefacto completo de la edición o si existe otro texto atribuible al mismo DOI antes de dictaminar; no se presume exclusión. |
| W2012264922 | A · acceso | Falta el capítulo APSEC 2014, pp. 110–117; no reproducir como suyo el mecanismo de EpsilonJ. |
| W2117520906 | A · acceso | Falta el texto EASe 2011, pp. 69–78; verificar el caso y su relación con el resto de la familia. |

**Balance:** 5 propuestas al núcleo + 7 controles técnicos = 12 P con texto; 1 contextual + 6 expedientes A = 19 ID. Para reproducir, cotejar cada ID exacto contra la cola y los DOI/manifestaciones de las tres tandas, aplicar la adenda de la tanda 1 y verificar que ningún ID se cuenta dos veces. Los casos negativos son de lectura, no pruebas de software ejecutadas. No se consultaron de nuevo índices, no se modificó `piloto.csv` y no se afirma una ronda de citas sin nuevos elegibles. Después de conciliar e integrar #240, verificar los cinco IDs contra el registro de selección y los recibos por semilla antes de añadir filas o repetir consultas.

### Adenda de acceso: tres expedientes resueltos

Esta adenda actualiza tres dictámenes A anteriores sin borrar el historial ni promover nuevas inclusiones.

| ID | Evidencia recuperada y cotejo | Estado actualizado |
| --- | --- | --- |
| W3102588535 | [Capítulo PoEM 2020 depositado en Ghent](https://backoffice.biblio.ugent.be/download/8698010/8698011#page=8), pp. 211–227, §§4.4–4.6 y ref. 4 (Baldoni et al., JOT 2007, powerJava). El [manuscrito del artículo posterior](https://www.inf.ufes.br/~gguizzardi/automated_conceptual_model_clustering_a_relator_centric_approach_2021.pdf#page=3) dice expresamente que extiende el trabajo de la ref. 30. | **Control genealógico.** El capítulo define vistas y contexto desde el relator; el artículo añade implementación y evaluación. Conservo ambos DOI y una sola genealogía, sin atribuir la evaluación al capítulo. |
| W1515209525 | [Manuscrito revisado de 18 páginas](https://www.di.unito.it/~argo/papers/2009_PostProc_ProMAS.pdf) vinculado al DOI por la [bibliografía del autor](https://www.matteobaldoni.it/pubs/types/Baldoni--TIPO_LN_bib.html), §§3.2–3.4, fig. 4; [edición Springer 2010, pp. 100–117](https://link.springer.com/chapter/10.1007/978-3-642-14843-9_7), resumen y refs. 5 (JOT 2007) y 12 (Boella y van der Torre, DALT 2006). | **Control técnico.** Separo requisito, alta, activación e invocación; un rol asumido puede no estar activo, y una facultad invocable no prueba su ejercicio. Los localizadores internos corresponden al manuscrito cotejado, no a las páginas editoriales. Los poderes de JADE no acreditan autoridad jurídica. |
| W4390098418 | [Ficha Twente](https://research.utwente.nl/en/publications/an-ontological-view-on-types/), pp. 634–634; [programa de MULTI 2023](https://jku-win-dke.github.io/MULTI2023/), keynote. [Artefacto publicado](https://research.utwente.nl/files/358924190/An_Ontological_View_on_Types.pdf), p. 634. | **Contextual.** La página única es la publicación registrada, no un capítulo truncado. Distingue tipos de individuos y tipos de tipos; no entrega una regla comparable de asignación o ejercicio. No se requiere otro archivo para este dictamen. |

**Balance actualizado de los mismos 19 ID:** cinco propuestas al núcleo, nueve controles, dos contextuales y tres A (W3206217478, W2012264922 y W2117520906). Las aristas documentales no sustituyen un recibo de búsqueda entrante por semilla. No se consultaron índices ni se modificó el registro de inclusión.
