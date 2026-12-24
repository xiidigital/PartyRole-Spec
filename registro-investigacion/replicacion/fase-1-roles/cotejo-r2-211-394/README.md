# R2 · Cotejo de los ordinales 211–394

[Seguimiento #131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [Fuente R2 · #184](https://github.com/xiidigital/PartyRole-Spec/pull/184) · [Tramo anterior · #199](https://github.com/xiidigital/PartyRole-Spec/pull/199).

Se registran observaciones por obra comparadas contra el tramo 211–394, fijado en el commit `465404299015010c2c24b6c63ab327fb311614a5`. Son **184 filas: 182 P y 2 E1 de origen (256 y 369)**. Se conserva cada ordinal y su estado previo. Se distinguen metadatos, ficha, resumen, pasaje y texto; se registran límites y casos pendientes. Esta tabla no modifica exportaciones históricas ni decide inclusiones. No prueba agotamiento o saturación y no cambia E-05.

```mermaid
flowchart LR
    A[CSV fijados por commit y blob] --> B[Ordinales 211 a 394]
    B --> C[Cotejo con nivel de evidencia]
    C --> D[Lectura completa pendiente donde corresponda]
```

| CSV de origen | Blob Git |
|---|---|
| [screening-batch-05.csv](https://github.com/xiidigital/PartyRole-Spec/blob/465404299015010c2c24b6c63ab327fb311614a5/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/screening-batch-05.csv) | `1bda246b89e0cc440745881443870afec27c5ff2` |
| [screening-batch-06.csv](https://github.com/xiidigital/PartyRole-Spec/blob/465404299015010c2c24b6c63ab327fb311614a5/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/screening-batch-06.csv) | `a07c2a66310d2dba6f81f5876febb99fd88b086f` |
| [screening-batch-07.csv](https://github.com/xiidigital/PartyRole-Spec/blob/465404299015010c2c24b6c63ab327fb311614a5/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/screening-batch-07.csv) | `00b156dc4e6f3da1db5985b7c821dd3349d483fa` |
| [screening-batch-08.csv](https://github.com/xiidigital/PartyRole-Spec/blob/465404299015010c2c24b6c63ab327fb311614a5/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/screening-batch-08.csv) | `1a533123f5d5527aac1fc26c2734630e96fab188` |

## Verificación

El [verificador](verificar.py) comprueba identidad de los CSV, rango, estados fuente y cobertura de la tabla. No automatiza el juicio bibliográfico. No requiere credenciales de los índices ni bibliotecas externas. Las huellas Git de los cuatro archivos no se equiparan con los formatos de hash de comprobaciones históricas.

Desde la raíz del checkout, el commit fuente de #184 debe estar disponible. Si no lo está, la referencia publicada del PR puede obtenerse desde GitHub; el script siempre exige el commit fijado y no sustituye una revisión por otra. Si la referencia del PR avanzó y el commit fijado no llega con su historial, detener el cotejo en vez de usar `FETCH_HEAD` como sustituto.

```sh
p=registro-investigacion/replicacion/fase-1-roles/cotejo-r2-211-394
fuente=465404299015010c2c24b6c63ab327fb311614a5
if ! git cat-file -e "${fuente}^{commit}" 2>/dev/null; then
    git fetch --no-tags origin refs/pull/184/head
fi
git cat-file -e "${fuente}^{commit}" || exit 1
python3 "$p/verificar.py" "$p/README.md" > /tmp/cotejo-r2-211-394.txt
cmp /tmp/cotejo-r2-211-394.txt "$p/traza-esperada.txt"
```

La [traza esperada](traza-esperada.txt) corresponde al control estructural de las entradas fijadas. Además de las comprobaciones en memoria, ejecuté Python 3.12.16 dos veces en un repositorio temporal en nube con el commit exacto de #184 y los tres archivos publicados de este paquete. Ambas salidas fueron idénticas y coincidieron con la traza (SHA-256 `1da4d03dfd39caa81b33f6a905086aab5e45295492973151da6da67cd5482732`). Al retirar la fila 278 de una copia del Markdown falló el control de cobertura. No se modificaron los artefactos del repositorio fuente ni se volvió a consultar un índice.

## Cruce de claves con B1 y R2 1–210

El cotejo entre las 240 claves previas (B1 y R2 1–210) y R2 211–394 está documentado en [#131, comentario 7858736465](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7858736465). Para reproducirlo sin copiar los CSV o JSONL, el nuevo [verificador de cruce](verificar_cruce_claves.py) lee los ocho blobs fijados en GitHub, valida primero sus SHA Git y rangos, y luego compara ID OpenAlex exacto y DOI normalizado. Su control negativo sustituye simultáneamente ambas claves en una copia en memoria; no escribe archivos.

Desde la raíz del checkout, con los commits fijados disponibles localmente:

```sh
p=registro-investigacion/replicacion/fase-1-roles/cotejo-r2-211-394
python3 "$p/verificar_cruce_claves.py"
```

Si falta alguno de los objetos Git fijados, puede traerse el historial de los PR fuente y después ejecutar el verificador:

```sh
git fetch --no-tags origin refs/pull/184/head
git fetch --no-tags origin refs/pull/199/head
python3 "$p/verificar_cruce_claves.py"
```

El script se detiene si falta un commit/blob, cambia un ordinal o las claves no coinciden con la fuente fijada. El JSONL histórico de #193 no lleva ordinales para esas 30 filas. Los ordinales 1–30 se verifican por correspondencia fila a fila de ID y DOI contra `screening-batch-02.csv` de #184. El cotejo no reasigna ordinales en los datos ni modifica decisiones, fuentes o trazas históricas.

Dos ejecuciones con Python 3.12.16 en una copia Git aislada produjeron salidas idénticas a la [traza del cruce](traza-cruce-claves.txt), SHA-256 `93631571bdf15b0371bb7fe4eee4c4c88fce9f92baaf86f9bf96ea369840a32b`. Se compararon 240 filas previas con las 184 del tramo: no hubo coincidencias por ID OpenAlex ni por DOI normalizado. El control de mutación detectó ambas colisiones esperadas. Esto no comprueba duplicados sin estas claves, ni cambia la selección.

## Continuación

Cotejar primero E-CARGO (278), SocialRbSC (383), los contextos y poderes de 374, así como políticas y delegación (392/394). Los registros de 216/241 y 187/362 no se consolidan sin cotejo de versiones. El contraste documental del manual de Monterrey se mantiene fuera de esta recuperación.

## Evidencia por ordinal

Las obras y los estados de origen se resuelven por ordinal en los CSV fijados en el README. “Ficha”, “localizador” y “metadatos” no implican lectura del resumen o del texto. Las anotaciones no cambian las decisiones fuente.

| Ordinal | Evidencia y límite |
|---:|---|
| 211 | Resumen editorial: actores, roles, tareas, responsabilidades y autoridades; modelo, no asignación observada. https://ris.uni-paderborn.de/record/57109 |
| 212 | Ficha en Liverpool/DBLP; resumen secundario no usado como evidencia primaria. |
| 213 | Ficha en Liverpool; resumen secundario, sin cotejo de texto primario. |
| 214 | Ficha; sin mecanismo formal comprobado. |
| 215 | Copia oficial AAAI localizada, pero identidad de la fila no conciliada con el handle; no se transfiere evidencia. https://cdn.aaai.org/Symposia/Fall/2005/FS-05-08/FS05-08-002.pdf |
| 216 | Resumen institucional: agentes, roles y poderes en JADE; evidencia de software. No se equipara con edición Dagstuhl del 241. https://orbilu.uni.lu/handle/10993/25052 |
| 217 | Resumen institucional: composición de objetos incompletos; no demuestra asignación a una parte. https://iris.unito.it/handle/2318/72037 |
| 218 | Resumen institucional: composición de lenguajes específicos; no demuestra mecanismo de parties y roles. https://d-nb.info/1104943069/34 |
| 219 | Ficha; resumen secundario sobre refactorización, no cuenta como cotejo primario. |
| 220 | Ficha de Knowledge Roles, sin resumen o texto primario comprobado. |
| 221 | Ficha; resumen secundario sobre transacciones de software embebido. |
| 222 | Ficha; resumen secundario sobre modularidad de software. |
| 223 | Metadatos; sin resumen o texto primario comprobado. |
| 224 | Ficha de tesis sobre comportamiento informativo de actores en construcción; sin texto comprobado. https://hdl.handle.net/2134/23173 |
| 225 | Volumen CEUR verificado; contribución no leída. https://ceur-ws.org/Vol-204/ |
| 226 | Metadatos sin mecanismo verificado. |
| 227 | Ficha; resumen secundario insuficiente. |
| 228 | Índice editorial; sin texto o resumen comprobado. |
| 229 | Ficha institucional; sin pasaje técnico comprobado. |
| 230 | Resumen y fragmentos editoriales: roles de emprendedor por etapas, sin asignación o ejercicio observado. https://businessperspectives.org/journals/problems-and-perspectives-in-management/issue-282/value-centered-entrepreneur-role-model-design |
| 231 | Ficha sin contenido primario cotejado. |
| 232 | Ficha y texto descriptivo: vocabulario para búsqueda de imágenes; sin roles de parties comprobados. https://www.scitepress.org/PublicationsDetail.aspx?ID=BhsXhL9kPuA%3D&t=1 |
| 233 | Título y datos de inventario; no se afirma que la ontología incluya roles. |
| 234 | Índice editorial; sin cotejo de texto. |
| 235 | Ficha editorial; no se atribuyen distinciones de portador y asignación al análisis formal de conceptos. |
| 236 | Resumen institucional: patrones de colaboración BPM representados por roles; no instancia observada. https://www.wi.uni-muenster.de/research/publications/87046 |
| 237 | Pasajes de la copia de autor, pp. 1–2: roles ligados a instancias de relación, asignación dinámica y coexistencia contextual en software. https://software-lab.org/publications/oopsla2008-ws-raool.pdf#page=2 |
| 238 | Ficha sobre requisitos ERP; no se confirma separación entre rol requerido, asignado y ejercido. |
| 239 | Identidad ambigua; otras obras de Haibin Zhu con identificadores distintos no acreditan esta fila. |
| 240 | Pasajes editoriales, pp. 205, 207 y 211: transformación parcialmente reversible Theme/UML–OOram; no equivale a ejercicio real. https://doiserbia.nb.rs/ft.aspx?id=1820-02141500065V#page=7 |
| 241 | Resumen de Dagstuhl: organizaciones, roles y poderes de agentes en JADE; no prueba ejercicio real. Identidad/versión separada de 216. https://drops.dagstuhl.de/entities/document/10.4230/DagSemProc.08361.4 |
| 242 | Ficha Qucosa/GI; composición de software, sin texto cotejado. |
| 243 | Ficha Qucosa de refactorización; sin resumen o texto cotejado. |
| 244 | Ficha HAL de comunicación MODELS 2013; solo metadatos. |
| 245 | Actas agregadas; el registro UAB devolvió acceso denegado, no se reintentó. https://ddd.uab.cat/record/140431 |
| 246 | Catálogo de Aalborg y ficha Springer; sin resumen o texto. |
| 247 | Registro Tor Vergata: actas agregadas, no artículo individual. http://hdl.handle.net/11572/74794 |
| 248 | Ficha Springer: capítulo, autoría y paginación; mecanismo no cotejado. |
| 249 | Resumen de TU Dresden: despacho de llamadas polimórficas en software orientado a roles, no asignación de una persona. |
| 250 | Ficha del editor y localizador HAL, sin cotejo de resumen o texto. |
| 251 | Ficha y resumen ScienceDirect: convivencia de humanos y robots; no acredita asignación a una parte. |
| 252 | Ficha editorial y resumen TU Dresden: cambio contextual y adaptación de redes de software. |
| 253 | Ficha de Umeå, sin resumen o texto. |
| 254 | Resumen ScienceDirect: roles/componentes dinámicos en software médico; no implica roles organizacionales. |
| 255 | Índice de actas ACM, sin texto cotejado. |
| 256 | E1 del registro histórico preservado; esta pasada no ratifica ni cambia la decisión. |
| 257 | Ficha Springer de Masolo y Artale; sin lectura del capítulo. https://link.springer.com/chapter/10.1007/978-3-319-03524-6_8 |
| 258 | Ficha institucional y fragmento indexado sobre categorías de rol; falta cotejar páginas y pertinencia. |
| 259 | Resumen ORBilu: tipos naturales y roles adquiridos por participantes de relaciones en software. https://orbilu.uni.lu/handle/10993/25077 |
| 260 | Texto de autor localizado, no leído sistemáticamente en este tramo. https://software-lab.org/publications/gi2008.pdf#page=1 |
| 261 | Ficha Qucosa, sin texto. |
| 262 | Resumen de tesis HAL: rol como mediador entre sistemas y modelos de simulación; no asignación empresarial. https://theses.hal.science/tel-01986294 |
| 263 | Localizador Memorial University, sin lectura del documento. |
| 264 | Ficha TU Berlin de trabajo de software, sin cotejo de texto. |
| 265 | Ficha Loughborough, sin contenido cotejado. |
| 266 | Documento CEUR localizado, no leído; el título biológico no decide pertinencia. https://ceur-ws.org/Vol-1301/ontocomodise2014_4.pdf |
| 267 | Resumen arXiv: modelado semántico basado en grafos; sin mecanismo directo de roles. https://arxiv.org/abs/1609.03346 |
| 268 | Resumen TU Dublin: identidad de sujetos de registros sanitarios, no asignación ni ejercicio de rol. https://arrow.tudublin.ie/engdoc/87/ |
| 269 | Resumen Greenwich: colectivos, membresía, roles y tiempo; no prueba asignación ni acto. https://gala.gre.ac.uk/id/eprint/16529/ |
| 270 | Bibliografía del autor: identifica la publicación de ESWC, sin mecanismo cotejado. |
| 271 | [Representing States in a Biology Textbook](http://ceur-ws.org/Vol-1301/ontocomodise2014_4.pdf): registro de actas CEUR; no cotejé el artículo. Mantener aparte de la obra distinta “Representing Roles in a Biology Textbook” de 2014. |
| 272 | [Registro de TU Dresden](https://cfaed.tu-dresden.de/publications?pubId=3344) confirma título, autores y edición COP 2022; el resumen consultado describe un lazo de control basado en roles para software de monitorización. Evidencia de resumen sobre roles funcionales en software, no sobre asignaciones de parties. |
| 273 | Springer confirma autores, KES 2005, pp. 228–235 y resumen: representación de conocimiento emocional restringida por contexto, roles y eventos. Resumen solamente; no demuestra roles organizacionales. |
| 274 | La ficha del DOI y el resumen indexado describen mecanismos de especificación de roles para sistemas colaborativos. No pude verificar el texto completo; el resumen no aclara qué identidad, asignación o ciclo de vida modela. |
| 275 | [Registro Zenodo](https://zenodo.org/record/6996470): metadatos de “Situated Models and Metadata for Learning Management 1”; no cotejé resumen o texto. |
| 276 | [Referencia a la copia en el sitio de FernUni Hagen](https://www.fernuni-hagen.de/ps/pubs/UML2004AOM.pdf): solo localizador de la fuente en esta pasada; no leí el archivo. |
| 277 | El registro del lote identifica una obra sobre federación de modelos para análisis de ciberseguridad. No encontré texto primario cotejable en esta pasada; no inferir un modelo de rol a partir de “punto de vista del atacante”. |
| 278 | Wiley ofrece resumen: el modelo formal E-CARGO incluye agentes, grupos y roles. El índice del libro separa capítulos sobre asignación de roles y transferencia. Es evidencia de capacidad de representación descrita por el libro; no de un acto real de asignación.  |
| 279 | [Registro Qucosa](https://tud.qucosa.de/id/qucosa%3A30453): confirma tesis y título sobre despacho de roles en contextos estructurados; no cotejé el resumen o el texto. |
| 280 | [ACL Anthology](https://aclanthology.org/R17-1021/) confirma la publicación y su versión de actas. El registro remite al PDF de RANLP; no revisé el texto. La aplicación es reconocimiento de entidades nombradas, no evidencia directa de asignación organizacional. |
| 281 | [Enlace CEUR del lote](http://ceur-ws.org/Vol-47/tamma.pdf): no leí el texto; solo consta la referencia a un modelo de conocimiento para gestionar inconsistencias. |
| 282 | [Registro institucional Qucosa](https://tud.qucosa.de/id/qucosa%3A31159): tesis de Martin Weißbach, publicada en 2018. El resumen dice que roles representan partes estáticas y dinámicas dependientes del contexto, y que las operaciones de adaptación coordinan cambios en sistemas distribuidos. Resumen, no lectura completa; se refiere a software.  |
| 283 | [Localizador de INPE](http://urlib.net/sid.inpe.br/mtc-m18/2014/08.06.12.02): metadatos de “Role-Based Geographic Information Integration”; no cotejé el texto ni un mecanismo de parties. |
| 284 | [Registro de EPFL](https://infoscience.epfl.ch/entities/publication/1d9a516c-5574-4938-8178-08815170aafa): resumen de Balabko y Wegmann (2002) define restricciones para sintetizar roles y contempla que un objeto juegue varios roles. Resumen institucional; no establece asignación individual de parties.  |
| 285 | [Tesis de University of South Florida](https://digitalcommons.usf.edu/etd/2264/): resumen de una disertación de 2007 sobre roles para coordinar equipos heterogéneos humano-robot/agentes y asignarlos a tareas. Evidencia de resumen; no prueba mandato o autoridad organizacional. |
| 286 | La ficha identifica una tesis sobre procesamiento de consultas de redes de información; no cotejé resumen ni texto y el título no basta para inferir parties/roles. |
| 287 | [Enlace de la fila](http://www.wseas.us/e-library/conferences/2009/prague/EVOLUTIONARY/EC10.pdf): solo referencia a un trabajo sobre permisos de seguridad en bases de datos; texto no cotejado. |
| 288 | Registro de repositorio con resumen de “Reusable roles, a test with patterns”: roles reutilizables e independientes de su jugador en JavaStage. Es programación de software; no equivale a asignación de personas. |
| 289 | Título y metadatos del lote sobre jerarquías dinámicas de agentes para prototipos; no revisé resumen o texto. El título no acredita mecanismo Party–Role. |
| 290 | [Handle ETH Zurich](http://hdl.handle.net/20.500.11850/95680): ficha de “Agile Software Development with Object Databases”; no cotejé resumen ni texto. |
| 291 | [Referencia de la fila](https://www.infosun.fim.uni-passau.de/cl/publications/docs/MDM2007_2.pdf): título sobre arquitecturas orientadas a características; no leí el documento. |
| 292 | [Enlace CEUR de la fila](http://ceur-ws.org/Vol-672/paper31.pdf): título indica despacho de métodos en modelos de software orientados a roles; no revisé el artículo. |
| 293 | Ficha del libro/capítulo sobre minería de protocolos de uso de API; no cotejé resumen. Las trazas de métodos no prueban por sí solas quién ejerció un rol. |
| 294 | [Registro de University of Groningen](https://research.rug.nl/en/publications/mapping-structural-and-process-models-in-agent-based-simulations-/): confirma el trabajo sobre vincular modelos estructurales y de proceso en simulaciones de organizaciones; no pude cotejar el texto. El vínculo entre modelos no demuestra por sí solo una asignación o acto real. |
| 295 | Ficha Springer correspondiente a “Representing Hierarchical Relationships in INM”; no revisé resumen o capítulo. |
| 296 | Localizador editorial para módulos de especificación reutilizables para análisis de tipos; no cotejé texto ni evidencia sobre parties/roles. |
| 297 | Ficha de capítulo de 2023 sobre consistencia de adaptación en aplicaciones distribuidas orientadas a roles. No cotejé resumen o texto; trata sistemas de software. |
| 298 | [Registro institucional de TU Dresden](https://cfaed.tu-dresden.de/publications?pubId=3567) confirma título y COP 2022; el texto público localizado describe optimización de despacho en un lenguaje de roles contextual. Evidencia técnica sobre ejecución de software, no sobre ejercicio por una persona. |
| 299 | Ficha de tesis sobre diseño dirigido por modelos de funcionalidad web volátil; no cotejé resumen o texto. |
| 300 | Registro del lote sobre agentes que desarrollan colaborativamente una ontología; no verifiqué resumen o texto ni un mecanismo de roles. |
| 301 | “Roles as Modular Units of Composition” · [DOI editorial](https://doi.org/10.5220/0003972600130022) · El título señala roles como unidades de composición; no determina portador ni identidad fuera de la composición. |
| 302 | “Ontology design and management for eCare services” · [Ghent University](http://hdl.handle.net/1854/LU-4133415) · Ontología aplicada a eCare; el título no indica roles o participantes formales. |
| 303 | “OntoKADS: une ontologie générale de la résolution de problèmes” · [HAL](https://inria.hal.science/hal-01026249) · Ontología de resolución de problemas; no identifica tipo de rol, asignación ni contexto. |
| 304 | “Semantic Network Analysis” · [IGI Global](https://doi.org/10.4018/978-1-5225-0052-0.les6) · El título solo anuncia análisis de redes; no establece qué nodos o relaciones modela. |
| 305 | “Tool Integration by Models, Not Only by Metamodels” · [DOI editorial](https://doi.org/10.5220/0005236604610469) · Integración de herramientas por modelos; la preservación de identidad o roles queda por verificar. |
| 306 | “Understanding Role-Oriented Enterprise Systems: From Vendors to Customers” · [EconStor](http://hdl.handle.net/10419/208825) · Roles y relaciones vendor/customer aparecen en el título; no se sabe si son asignaciones formales. |
| 307 | “Studying the Performance Impact of SOA Design Patterns via Coupled Model Transformations” · [Carleton University](https://doi.org/10.22215/etd/2015-10955) · Trata transformaciones de modelos; el título no acredita cambios de participantes o roles. |
| 308 | “A Combined Formal Model for Relational Context-Dependent Roles (Extended)” · [Qucosa](http://tud.qucosa.de/id/qucosa%3A27865) · El título explicita roles dependientes de contexto y un modelo formal; instancias y temporalidad requieren cotejo. |
| 309 | “Une approche multi-agents pour la composition de services Web…” · [theses.fr](https://doi.org/10.70675/437430ffz3baez4769z985bz1fbfa2cd2c7b) · Composición multiagente explícita; no está establecido si modela roles o solo selección de servicios. |
| 310 | “A Lightweight Architecture for RSS Polling…” · [CEUR](http://ceur-ws.org/Vol-204/P14.pdf) · El título describe sondeo RSS; la posible relación entre fuentes y suscriptores no está acreditada. |
| 311 | “Role-Based Collaboration” · [Wiley](https://doi.org/10.1002/9781119693123.ch3) · Colaboración basada en roles explícita; faltan detalles sobre portador, contexto y conducta. |
| 312 | “Situation-based modeling framework for enterprise architecture” · [EPFL](http://infoscience.epfl.ch/record/33720) · Situación y arquitectura empresarial explícitas; no se acredita asignación de rol a partes. |
| 313 | “A Prototype E-Society Portal…” · [DOI editorial](https://doi.org/10.1061/40754(183)24) · Comunidad como dominio; el título no confirma roles formales ni asignaciones. |
| 314 | “A Semantic Knowledge Management Environment for Product Life Cycle Costs” · [DOI editorial](https://doi.org/10.1061/40794(179)177) · Gestión semántica de costos; no anuncia parties ni roles. |
| 315 | “CreatingWorlds with Words…” · [Springer](https://doi.org/10.1007/978-3-319-67271-7_12) · Modelado conceptual en dominios institucionales; falta cotejar si formaliza roles y su identidad. |
| 316 | “Expanding SNOMED-CT through Spanish Drug Summaries…” · [DOI editorial](https://doi.org/10.1145/3148011.3148028) · Expansión terminológica biomédica; el título no indica un esquema de roles. |
| 317 | “Semantically consistent transformation of behavioral and structural models” · [DOI editorial](https://doi.org/10.1109/cbi58679.2023.10187590) · Transformación de modelos explícita; no se sabe si conserva entidades, funciones o eventos. |
| 318 | “Utilizing a professional role model…” · [DOI editorial](https://doi.org/10.21511/kpm.02(1).2018.04) · “Role model” podría ser profesional o pedagógico; el mecanismo no está cotejado. |
| 319 | “Transforming Truth Tables to Binary Decision Diagrams Using the Role-based Synchronization Approach” · [CEUR](http://ceur-ws.org/Vol-2550/paper6.pdf) · Sincronización basada en roles explícita; falta separar participantes/estados de asignación organizacional. |
| 320 | “OOPSLE 2020…” · [University of Twente](https://research.utwente.nl/en/publications/eed05ff3-2f9a-48d0-a94d-eabf9f26030c) · Actas de problemas en ingeniería de lenguajes; hace falta identificar la contribución individual. |
| 321 | “Towards Role-Based Context-Aware Monitoring Systems” · [Springer](https://doi.org/10.1007/978-3-031-16368-5_1) · Roles y contexto explícitos; no se conoce la diferencia entre asignación y acto monitorizado. |
| 322 | “Rollenbasierter Test objektorientierter Programme” · [RWTH](https://publications.rwth-aachen.de/record/61911) · Pruebas de programas OO basadas en roles; sujeto y contexto de ejecución pendientes. |
| 323 | “Using Roles as Units of Composition” · [Springer](https://doi.org/10.1007/978-3-642-45422-6_2) · Composición con roles explícita; identidad de unidad y relación con participantes pendientes. |
| 324 | “On the Use of a Role Ontology to Consistently Design Business Processes” · [Springer](https://doi.org/10.1007/978-3-642-27260-8_13) · Ontología de roles y procesos empresariales explícitos; asignación y actividad no cotejadas. |
| 325 | “Conceptual framework for the steering of Information Systems Evolution” · [UNIGE](https://archive-ouverte.unige.ch/unige:35408) · Marco para evolución de sistemas; título no determina si afecta identidades o estrategias. |
| 326 | “A Code Generation Process for Role Classes…” · [Springer](https://doi.org/10.1007/978-1-4615-0413-9_10) · Clases de rol y técnicas formales explícitas; portador y comportamiento generado pendientes. |
| 327 | “A Comparison of Design Patterns and Roles in the Context of Behavioural Evolution” · [Springer](https://doi.org/10.1007/3-540-38076-0_27) · Roles y evolución del comportamiento explícitos; falta determinar si describe tipo, colaboración o evento. |
| 328 | “Generic Roles: Reducing Code Replication” · [handle](https://hdl.handle.net/10216/68901) · Abstracción genérica de roles explícita; identidad, parametrización y portadores pendientes. |
| 329 | “Comparing Two Class Composition Approaches” · [Springer](https://doi.org/10.1007/978-3-642-54092-9_7) · El título no confirma que el contraste trate roles; requiere resumen. |
| 330 | “Situated Models and Metadata for Learning Management…” · [DBLP](https://dblp.uni-trier.de/db/conf/wm/wm2003.html#AllertRN03) · Contexto organizacional/personal explícito en el título; rol formal no establecido. |
| 331 | “Representing Wholes by Structure” · [DOI](https://doi.org/10.1007/11787181_32) · Estructura de todos y partes; no anuncia roles. |
| 332 | “Dynamically Evolvable Composition of Aspects Based on Relation Model” · [DBLP](https://dblp.uni-trier.de/db/conf/seke/seke2005.html#HanB05) · Composición dinámica; falta establecer qué unidades cambian y cómo conservan identidad. |
| 333 | “Architectural support for socio-technical systems” · [University of Leicester](http://hdl.handle.net/2381/7687) · El título no precisa formalización de parties y roles. |
| 334 | “Reflective composition: the declarative composition of roles…” · [DOI](https://doi.org/10.1145/1028664.1028761) · El título señala composición de roles y objetos; portador y cambio de composición requieren cotejo. |
| 335 | “Composition of Aspects Based on a Relation Model” · [DOI](https://doi.org/10.1142/s0218194006002847) · La conexión con roles no consta en el título; falta verificar qué relaciones conserva. |
| 336 | “Research on functional design of mechatronics product based on functional ontology” · [DOI](https://doi.org/10.1109/iccda.2010.5541429) · Función técnica explícita; no equivale por sí sola a rol asignado a una parte. |
| 337 | “A knowledge sharing model in civil infrastructure industry” · [DOI](https://doi.org/10.1109/icsmc.2007.4414148) · Intercambio de conocimiento; participantes y facultades no quedan determinados por el título. |
| 338 | “Integration of the dynamic, mutual evaluating and role-based iterated revision belief…” · [DOI](https://doi.org/10.1109/cts.2009.5067509) · Revisión colaborativa basada en roles; el título no resuelve si modela asignación o registra un acto. |
| 339 | “Decoupling Geographic from Conceptual Information…” · [DOI](https://doi.org/10.1109/dexa.2005.71) · Separación de capas informativas; no se anuncian roles. |
| 340 | “Dempster–Shafer Theory Based Consensus Building…” · [DOI](https://doi.org/10.1007/978-94-007-2105-0_16) · Consenso en modelado colaborativo; roles o asignaciones no constan en el título. |
| 341 | “Analyse, Entwurf und Generierung von Rollen- und Variantenmodellen” · [TUprints](https://tuprints.ulb.tu-darmstadt.de/381/1/diss-baumgart.pdf) · Modelos de roles y variantes explícitos; falta confirmar tipo documental, portadores y contexto. |
| 342 | “Refactoring to Static Roles” · [handle](http://hdl.handle.net/10400.11/2123) · Refactorización a roles estáticos; falta identificar qué entidad cambia y qué identidad conserva. |
| 343 | “Gleichheitsabhängigkeiten zwischen Objekten durch parametrisierte Zuweisungen” · [TU Dortmund](http://hdl.handle.net/2003/24767) · Igualdad y asignaciones parametrizadas; no se establece que sean asignaciones de rol. |
| 344 | “Geointerpret…” · [University of Pittsburgh](http://d-scholarship.pitt.edu/10353/) · Interpretación geoespacial; el título no indica roles de participantes. |
| 345 | “I fondamenti ontologici dei linguaggi… delle relazioni e dei ruoli” · [University of Turin](http://hdl.handle.net/2318/28739) · Relaciones y roles explícitos en lenguajes OO; definición y dependencia requieren cotejo. |
| 346 | “Flexibility in Data Management” · [Qucosa](https://tud.qucosa.de/id/qucosa%3A27720) · Flexibilidad de datos; el título no especifica identidad de roles o relaciones. |
| 347 | “Role-based Data Management” · [Qucosa](https://tud.qucosa.de/id/qucosa%3A30318) · Gestión basada en roles; no queda claro si distingue tipo, instancia, usuario y contexto. |
| 348 | “Conservative re-use ensuring matches for service selection” · [University of Turin](http://hdl.handle.net/2318/1646135) · Selección de servicios; no se sabe si relaciona parties con roles. |
| 349 | *Architectural design of open distributed systems…* · [University of Twente](https://research.utwente.nl/en/publications/architectural-design-of-open-distributed-systems(265bfc48-fb9a-4663-9eaf-7217a0be5dae).html) · El título corresponde a un volumen; se necesita identificar una contribución individual pertinente. |
| 350 | “How to improve the understanding of roles in modeling” · [DOI](https://doi.org/10.1145/3270112.3270131) · Roles en modelado explícitos; falta determinar qué definición o unidad analiza. |
| 351 | “Run-time Variability with First-class Contexts” · [University of Bern](https://boris.unibe.ch/104809/) · Contexto en ejecución explícito; no se sabe si se vincula con roles o participantes. |
| 352 | “Optimization of Simulations in OpenSIMPPLLE” · [University of Montana](https://scholarworks.umt.edu/etd/11513) · Optimización de simulaciones; no se anuncian parties ni roles. |
| 353 | “Decentralized Self-adaptation in Large-Scaled Systems of Systems” · [DOI](https://doi.org/10.1007/978-3-030-59155-7_3) · Auto-adaptación distribuida; roles y partes no constan en el título. |
| 354 | “Context Reasoning for Role-Based Models” · [Qucosa](https://tud.qucosa.de/id/qucosa%3A31926) · Roles y contexto explícitos; falta el alcance de las asignaciones y su duración. |
| 355 | “On-Demand Composition of Smart Service Systems…” · [Qucosa](http://tud.qucosa.de/id/qucosa%3A31097) · Composición de servicios explícita; participantes y responsabilidades requieren verificar. |
| 356 | “Goal-based Workflow Adaptation for Role-based Resources…” · [Qucosa](http://tud.qucosa.de/id/qucosa%3A31630) · Roles y workflow explícitos; falta separar recurso, parte, asignación y ejecución. |
| 357 | “Introducing a departmental branding model…” · [DOI](https://doi.org/10.20378/irb-51182) · Funciones organizativas plausibles, pero el título no muestra un mecanismo formal. |
| 358 | “A Knowledge-Based Method for Grammatical Knowledge Extraction Process” · [DBLP](https://dblp.uni-trier.de/db/conf/ike/ike2008.html#CardenosaG08) · Extracción de conocimiento gramatical; no se indican parties o roles organizacionales. |
| 359 | “Role Concepts” · [Wiley](https://doi.org/10.1002/9781119693123.ch2) · El tema es explícito, pero el título no decide si trata tipos, instancias o asignación. |
| 360 | “More to Investigate” · [Wiley](https://doi.org/10.1002/9781119693123.ch10) · El título no identifica la cuestión del capítulo; hace falta sumario o resumen. |
| 361 | “Decoupling Aspects in Board Game Modeling” · [IGI Global](https://doi.org/10.4018/978-1-4666-0029-4.ch007) · Metadatos: composición/aspectos; no se identifican parties y roles. |
| 362 | “Implications of perspective in teaching objects first and object design” · [ACM](https://doi.org/10.1145/1151954.1067474) · Metadatos: posible coincidencia de título con ordinal 187, pero DOI y venue difieren. Se mantienen separados; no hay prueba de versión o republicación. |
| 363 | “Role-based Approach as Support for Safety Analysis of Collaborative Systems” · [IEEE](https://doi.org/10.1109/dasc-picom-cbdcom-cyberscitech52372.2021.00028) · Metadatos: roles y sistemas colaborativos explícitos; falta separar modelado, autorización y acto. |
| 364 | “Generic Relationship Types” · [Springer](https://doi.org/10.1007/978-3-540-39390-0_7) · Metadatos: tipos de relación; parties, roles e identidad no están establecidos. |
| 365 | “Semantic Service Discovery Techniques for the composable web” · [DOI](https://doi.org/10.20868/upm.thesis.14682) · Metadatos: descubrimiento de servicios; no consta un modelo de roles. |
| 366 | “A Framework for Context-Sensitive Control-Loops with Roles” · [Springer](https://doi.org/10.1007/978-3-031-24963-1_2) · Metadatos: contexto y roles explícitos; asignación, intervalo y acto requieren cotejo. |
| 367 | “Towards Virtual Machine Support for Contextual Role-Oriented Programming Languages” · [ACM](https://doi.org/10.1145/3605154.3605851) · Metadatos: lenguaje técnico contextual de roles; falta precisar qué se asigna y ejecuta. |
| 368 | “Construction of Traditional Culture Ontology Based on Representation and Role” · [ACM](https://doi.org/10.1145/3622896.3622922) · Metadatos: “role” puede pertenecer al dominio cultural; no se presume equivalencia con rol de una party. |
| 369 | Tesis sobre una intervención didáctica de matemáticas · [Chula Digiverse](https://doi.org/10.58837/chula.the.2016.1230) · **E1 preservado**: título con foco educativo explícito. Es una exclusión provisional de etapa 1, no una afirmación de que el texto carezca de otros contenidos. |
| 370 | “Designing role-based view for object-relational databases” · [DORAS, Dublin City University](http://doras.dcu.ie/18267/) · Metadatos: vistas basadas en roles; no confundir rol de vista o usuario con asignación de party. |
| 371 | “Le modèle DOAN…” · [HAL](https://theses.hal.science/tel-00465962) · Metadatos: anotación documental; rol organizacional no indicado. |
| 372 | “Systematik zur Entwicklung von unternehmensspezifischen Rollenmodellen…” · [resolución NBN](https://nbn-resolving.org/urn:nbn:de:hbz:466:2-57540) · Metadatos: modelos de roles empresariales explícitos; pendiente comprobar si formaliza asignación a partes y vigencia. |
| 373 | “Visualization and the Use of Multimodality to Explain” · [Springer](https://doi.org/10.1007/978-981-96-5290-7_25) · Metadatos: visualización; el título no muestra un mecanismo de roles. |
| 374 | “Roles and Relationships” · [Springer, acceso abierto](https://link.springer.com/chapter/10.1007/978-981-96-5290-7_8) · **Capítulo consultado**: describe roles sociales, agentes cualificados, relaciones, contexto, responsabilidades y poderes. Es un contraste de interacción social; no demuestra por sí mismo asignación jurídica u organizacional. |
| 375 | “Adaptation non-anticipée de comportement…” · [theses.fr](https://doi.org/10.70675/9b6e987czc813z4c96za3b2ze2ee5a7b5616) · Metadatos: adaptación de comportamiento en ejecución; roles no figuran en el título. |
| 376 | “Perspectives to promote modularity, reusability, and consistency in multi-language systems” · [McGill](https://hdl.handle.net/20.500.14905/124426) · Metadatos: modularidad multilenguaje; mecanismo de identidad o asignación pendiente. |
| 377 | “Multi-Dimensional Context-Oriented Programming…” · [ACM](https://doi.org/10.1145/3806383.3815517) · Metadatos: contexto técnico explícito; no se establece si interactúa con roles o parties. |
| 378 | “Synergic modeling of coherent systems” · [Springer](https://doi.org/10.1007/s10270-026-01404-7) · Metadatos: modelado de sistemas; no define parties, roles o asignaciones en el título. |
| 379 | “Research of Automated Control Systems Development Based on ‘Publish-Subscribe’…” · [National University “Odessa Law Academy”](https://hdl.handle.net/11300/26294) · Metadatos: publicador/suscriptor podrían ser participantes, pero su estructura y transferencia no están demostradas. |
| 380 | Actas de la Blockchain Autumn School 2024 · [Qucosa](https://slub.qucosa.de/id/qucosa%3A103371) · Metadatos de volumen; falta identificar una contribución individual. |
| 381 | Actas DALT 2006 · [University of Turin](http://hdl.handle.net/2318/28778) · Metadatos de actas; no identificar el volumen entero con una obra sobre roles. |
| 382 | “Unveiling and Conceptual-Logical Modeling of Phase Sequences in Data Engineering” · [CEUR](https://ceur-ws.org/Vol-2930/paper6.pdf) · Metadatos: secuencias temporales; roles o agentes no indicados. |
| 383 | “SocialRbSC Language for Social Agents and Role Identity Development…” · [MDPI](https://www.mdpi.com/2674-113X/5/4/55) · **Artículo editorial consultado**: especifica agentes, roles, contextos y vínculos agente‑rol; su lectura no demuestra un acto organizacional real. |
| 384 | “Modeling Work, Authority, and Capability in Human-AI Organizations…” · [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7738878) · Metadatos del registro: tema explícito de autoridad y capacidad; no confirmé resumen ni texto en este cotejo. |
| 385 | “A Conceptual Modelling Approach to Software Variability” · [Aalto](https://aaltodoc.aalto.fi/handle/123456789/4505) · Metadatos: variabilidad de software; no equivale a asignación de rol. |
| 386 | “Reference Resolution and Views Working Note 25” · [nota del autor](https://www.cs.utexas.edu/~pclark/working_notes/025.pdf) · Metadatos: resolución de referencias; roles no indicados. |
| 387 | “An Empirical Study on Features and Aspects” · [registro bibliográfico](http://citeseerx.ist.psu.edu/viewdoc/summary?doi=10.1.1.142.6997) · Metadatos: features/aspects; no se infiere relación con roles. |
| 388 | “Integração de Conhecimento Temporal em Sistemas Inteligentes” · [UTAD](http://hdl.handle.net/10348/350) · Metadatos: temporalidad; no consta relación temporal de asignaciones. |
| 389 | “Conception de services télécoms…” · [HAL](https://hal.science/hal-00609518) · Metadatos: actores, sesiones y roles explícitos; falta cotejar qué unidad se asigna y qué acto se observa. |
| 390 | “Toward a Realizable-Centered Approach to Artifacts in Applied Ontology” · [SAGE](https://journals.sagepub.com/doi/10.1177/15705838261447740) · **Resumen editorial consultado; texto restringido**: vincula una propiedad realizable con procesos correlacionados y su portador. Es un contraste sobre realización, no una regla de asignación de rol. |
| 391 | “Affordances and their ontological core” · [DOI](https://doi.org/10.3233/ao-220267) · Metadatos: affordances; capacidad/disposición y rol necesitan distinguirse mediante resumen o texto. |
| 392 | “The Dual Nature of Organizational Policies” · [Springer](https://link.springer.com/chapter/10.1007/978-3-031-77908-4_17) · **Resumen editorial consultado**: políticas, poder organizacional, documentos y delegación; no establece una asignación concreta de rol. |
| 393 | “A Path to Loving” · [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5370895) · El CSV ya registra el resumen oficial consultado: caracteriza “loving” con BFO; el manuscrito sigue sin leerse y la pertinencia técnica no está resuelta. |
| 394 | “A core ontology of organizational policies” · [Springer](https://link.springer.com/article/10.1007/s10270-025-01356-4) · **Resumen editorial consultado**: patrones de coordinación, documentos de política, delegación y gobierno comunitario; no equivale a prueba de ejercicio de autoridad. |

## Conservación de los ordinales 374 y 383

La copia editorial sin modificaciones de **374** (Hulstijn) está en [SRC-0191 PDF](../../../../ref/pub/pdf/SRC-0191_hulstijn-2026-roles-and-relationships.pdf), con [atribución, CC BY 4.0 y huellas](../../../../02-bibliografia/SRC-0191.md). Sigue como candidata, no inclusión. Para **383** (Oruç y Aßmann, DOI 10.3390/software5040055), el [editor](https://www.mdpi.com/2674-113X/5/4/55) declara CC BY para el artículo y ofrece su PDF; el enlace del archivo devolvió HTTP 403 en el cotejo. Su aviso y créditos dentro del PDF no se verificaron y no se incorpora esa copia. No se modifican los 184 estados históricos ni se añade un texto a la selección.

## Conciliación de seguimiento (24-12-2026)

Se conserva el corte histórico: 184 ordinales, 182 P y 2 E1; no se adjudica ninguna inclusión. Revalidación independiente en memoria de los ocho blobs fijados: hashes Git coincidentes, 240 IDs/198 DOI previos y 184 IDs/112 DOI actuales, sin intersecciones; la mutación de ID/DOI detecta ambas colisiones; los 184 ordinales de tabla coinciden. La ficha Hulstijn se renumera SRC-0191 por colisión con SRC-0182 (Grossi) en main: el PDF CC BY ya registrado se conserva con el mismo blob. El ordinal 383 sigue sin custodia de la versión exacta que se leyó (PDF actualizado 403 previo); no se reintenta y queda abierto el P1 de conservación. El cotejo de E-CARGO remite a la rectificación de localizador de #213; no se cambian cardinalidad, etapa ni evidencia histórica.


### 24 dic. 2026 · recuperación acotada de custodia #200

Ordinal 374, SRC-0191: PDF CC BY exacto ya conservado y no descargado de nuevo. Ordinal 383: una consulta HTML al URL editorial previamente leído devolvió HTTP 200 y 729649 bytes; DOI/título y enlace a licencia se detectaron, pero la respuesta no identificó la actualización 14-12-2026. Se descartó sin guardar ni afirmar identidad de edición o huella; no reintentar y no sustituir por PDF previo. PDF previamente bloqueado 403 permanece sin reintento. P1 custodia sigue abierto. Véase [registro de conservación](custodia-recuperacion.json).
