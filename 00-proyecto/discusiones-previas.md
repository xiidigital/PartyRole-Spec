# Antecedentes de discusión

Este registro distingue la orientación metodológica vigente de las propuestas exploratorias anteriores. La reconstrucción histórica combina notas retrospectivas con cotejos acotados de marzo–mayo, julio y noviembre; por ello, las atribuciones y fechas se presentan con el grado de certeza que permiten esos registros.

## 2026-03 a 2026-05 — Búsqueda de un modelo general

La bitácora retrospectiva del 2026-12-12 sitúa en este periodo la exploración de un modelo Party para CRM, ERP y sistemas de gestión pública. Resume el interés por representar una misma entidad como cliente, proveedor, contratista, funcionario o ciudadano, sin atar el concepto a identificadores nacionales como RFC o CURP; también registra las propuestas de separar Party de User, Identity y Account y permitir varios roles simultáneos. No se conservaron en el repositorio las conversaciones originales ni sus marcas de fecha; estas formulaciones se atribuyen a la síntesis retrospectiva, no a transcripciones cotejadas.

La misma síntesis enumera OASIS Open-edi, UN/CEFACT CCTS y UBL, ISO 20022, OMG ARTS Operational Data Model y TM Forum SID como materiales discutidos; señala que recomendaciones diferentes entre conversaciones generaron confusión. Odoo y ERPNext aparecen como referentes considerados. No hay en el corpus actual análisis de fuentes primarias que permita validar esas propuestas ni establecer que alguna selección se consolidara. Ninguna recibe prioridad por haber aparecido en la exploración.

<a id="cotejo-marzo-mayo"></a>

### Cotejo de marzo a mayo de 2026

| Fecha del antecedente | Propuesta o pregunta corroborada | Alcance de la atribución |
|---|---|---|
| 11 de marzo | Ante la pregunta por una librería enchufable, se propuso una aplicación Django reutilizable que separara Party, Person, Organization, PartyRole, dirección y contacto. | Se documenta una opción de diseño. La madurez de los paquetes disponibles requiere una evaluación independiente. |
| 12 de marzo, Ciudad de México (13 de marzo, 03:57 UTC) | Se discutió cómo localizar Open-edi y su pertinencia para estudiar roles de participantes e intercambios entre organizaciones. | Quedan sin verificar la genealogía o equivalencia técnica con ebXML y la fecha de la arquitectura completa. |
| 23 de abril y 1 de mayo, Ciudad de México (24 de abril, 00:57 UTC y 2 de mayo, 03:30 UTC, respectivamente) | La propuesta genérica en Django distinguía identidad, tipo, rol y asignación. Preveía identificadores y contactos extensibles, direcciones desacopladas y roles simultáneos. ARTS ODM y modelos IBM figuraban como referentes candidatos. | Estas fechas respaldan la simultaneidad ya mencionada en la reconstrucción. Siguen sin corroborarse una conversación del 15 de abril y una decisión de independencia respecto de UBL en esa fecha. |
| 23 de mayo, 06:17 UTC | Para CRM, ERP y gobierno se recomendó TM Forum SID para el modelo interno y UBL únicamente para el intercambio documental. | La recomendación pertenece a ese escenario y fecha. El cotejo deja sin determinar cualquier decisión sobre IAM o Keycloak. |

**Cierre documental propuesto.** Para los pasajes disponibles se cumple el criterio de registrar fecha, propuesta y límite de atribución. La cronología puede darse por consolidada con ese alcance. En [PR-01 · #4](https://github.com/xiidigital/PartyRole-Spec/issues/4) queda pendiente localizar y cotejar las atribuciones restantes, entre ellas las de abril indicadas en la tabla, los detalles de julio y las hipótesis restantes de noviembre. El contraste técnico de estándares corresponde a investigación posterior con fuentes propias. [Procedencia](#seguimiento-pr-01).

## 2026-07 — Especificación preliminar de implementación

<a id="cotejo-julio"></a>

El cotejo de la especificación de implementación del **12 de julio de 2026** precisa la fecha y permite distinguir tres niveles de respaldo histórico.

| Punto de la síntesis publicada | Resultado del cotejo de julio |
|---|---|
| Diseño Django y separación entre la parte, sus roles, usuarios y tenants | Corroborado. La propuesta distinguía Party de PartyRole, User y Tenant. Su alcance era una implementación en Django. |
| Asignaciones de rol y simultaneidad | La síntesis de julio ya mencionaba las asignaciones. El cotejo precisa que eran contextuales, tenían vigencia temporal y admitían varios roles simultáneos. El [cotejo de abril y mayo](#cotejo-marzo-mayo) también respalda la simultaneidad en esas fechas. |
| Referentes mencionados en la reconstrucción previa | Para este diseño, TM Forum SID tenía prioridad. ARTS ODM servía de apoyo estructural, UN/CEFACT CCTS de apoyo semántico y Open-edi orientaba los escenarios de actor, rol y transacción. REA se reservaba para módulos futuros. Esta jerarquía corresponde a julio. |
| Relaciones, identificaciones, contactos, direcciones, procedencia y ejecución por fases | El [cotejo de las secciones 3.4–3.7 y 6.3](#detalle-julio) precisa el alcance de estas atribuciones. |

<a id="detalle-julio"></a>

**Detalle del diseño del 12 de julio (§§ 3.4–3.7 y 6.3).** Roles, relaciones, contactos, direcciones e identificaciones admitían periodos de vigencia. El inicio estaba incluido; el fin, cuando se especificaba, quedaba excluido. También se admitía dejar abierto el fin. El diseño proponía agrupar los datos repetibles en colecciones normalizadas. Distinguía el UUID interno estable de los identificadores externos, para los que preveía esquema y autoridad. Representaba la pertenencia jerárquica mediante relaciones y permitía registrar una organización sin un padre obligatorio.

La procedencia figuraba como objetivo. Estos apartados dejan sin determinar el mecanismo concreto para registrarla. La exclusión de varios módulos de la primera implementación delimita su alcance inicial; queda pendiente acreditar un cronograma completo. [Seguimiento de los pendientes en #4](https://github.com/xiidigital/PartyRole-Spec/issues/4).

El documento acredita qué se propuso en ese momento. La evaluación independiente de los estándares y la justificación de cualquier modelo corresponden al plan de investigación vigente. [Procedencia y seguimiento](#seguimiento-pr-01).

## 2026-11 — Replanteamiento conceptual

La bitácora retrospectiva ubica en noviembre el retorno a la definición conceptual antes de la implementación y la decisión de no construir una plataforma ni elegir tecnología antes de reconstruir el problema. Registra como candidatos de comparación Party, RoleType, RoleAssignment, Relationship y OrganizationalPost, además de preguntas sobre contexto, temporalidad, roles acreditados y declarados y la diferencia entre asignación de rol y relación entre partes. Los nombres de entidades son inventario de propuestas, no terminología adoptada.

En una discusión sobre Arches, según la misma reconstrucción, se planteó que sus capacidades para personas, organizaciones y relaciones podrían no cubrir todas las cuestiones de roles contextualizados, temporalidad histórica, delegación y validación. La idea de usar Arches como proyección semántica con un núcleo independiente fue una sugerencia previa. No se presenta aquí como evaluación verificada de Arches ni como requisito tecnológico: ambas cuestiones requieren fuentes y análisis propios.

<a id="cotejo-noviembre"></a>

### Cotejo del 11 y del 14 de noviembre de 2026

| Fecha y punto de la síntesis | Qué permite afirmar el cotejo |
|---|---|
| 11 de noviembre · Independencia tecnológica y categorías candidatas | La propuesta 0.5 planteaba independencia de Django. Distinguía asignación de rol, vínculo entre partes, membresía y puesto, que podía estar vacante. También distinguía concesión de facultades, delegación, identidad digital y autorización. Eran hipótesis de diseño. |
| 11 de noviembre · Alcance de la comparación | Se pidió incluir a OMG, IBM y Oracle en el contraste. La petición documenta qué referentes se quería examinar. Su evaluación y cualquier afirmación de conformidad requieren evidencia independiente. |
| 11 de noviembre · Asignaciones y relaciones | Quedaron abiertas dos preguntas: ¿debe toda asignación tener entidad propia? ¿Puede una relación participar en otra? La discusión dejó ambas sin solución adoptada. |
| 14 de noviembre · Papel de Arches | Se corroboró la posibilidad de usar Arches como plataforma semántica opcional manteniendo independiente el núcleo. Quedó abierta la capacidad de su modelo para resolver Party–Role. Las posibles limitaciones concretas enumeradas en la síntesis anterior siguen siendo hipótesis. |

El cotejo se limita a estas afirmaciones. Las demás atribuciones de noviembre, incluidas las relativas a roles acreditados y declarados, conservan su respaldo retrospectivo. [Procedencia](#seguimiento-pr-01) · [Seguimiento en #4](https://github.com/xiidigital/PartyRole-Spec/issues/4).

## 2026-12-12 — Del diseño preliminar a la investigación del estado del arte

La bitácora de la sesión fechada 2026-12-12 resume que la propuesta inicial de esta etapa contemplaba un modelo general para actores, identidades, roles, relaciones y participación, con una eventual biblioteca para Django. Registra la corrección de enfoque: no diseñar primero y buscar después justificación bibliográfica, sino examinar el estado del arte, sus fundamentos y la necesidad eventual de una contribución nueva. El archivo de bitácora es la fuente interna disponible; no equivale a una transcripción literal de esa conversación.

La bitácora registra también la posibilidad de un trabajo académico, sin anticipar originalidad, y el tratamiento de TM Forum SID y los patrones Party–Role como candidatos de estudio sin privilegio. La orientación vigente es determinar a partir de evidencia si se necesita una propuesta nueva.

## Preguntas abiertas conservadas

- ¿Qué compromisos ontológicos y semánticos distinguen las propuestas?
- ¿Qué sentidos adopta el concepto de rol y cómo se relacionan con su portador, el contexto y las relaciones?
- ¿Cómo se articulan identidad, identificación, representación, registro y credencial?
- ¿Qué formas de temporalidad, procedencia, incertidumbre y participación admiten los modelos?
- ¿Qué vacíos están respaldados por evidencia y cuáles reflejan únicamente necesidades iniciales del proyecto?

## Decisiones que rigen el trabajo actual

El estado documental vigente y las instrucciones del proyecto fijan estas decisiones de enfoque: (1) reconstruir el campo antes de proponer un modelo; (2) no asumir que Party, Role, PartyRole o PartyRelationship son conceptos fundamentales; (3) no privilegiar TM Forum SID ni otro estándar por familiaridad; (4) evaluar si una propuesta nueva está justificada, sin presuponerla; y (5) mantener Django fuera del alcance de investigación e implementación actual. Son decisiones sobre el proceso y el alcance, no conclusiones acerca de cuál ontología o modelo es correcto.

En cambio, las listas de clases, atributos, patrones, estándares y productos descritas en las secciones históricas son propuestas anteriores o candidatos de comparación. No se incorporan como decisiones vigentes. La selección y evaluación de cada uno dependen de las preguntas de investigación y de fuentes primarias.

<a id="seguimiento-pr-01"></a>

## Procedencia y límites de recuperación

[Incidencia PR-01 · #4](https://github.com/xiidigital/PartyRole-Spec/issues/4) · [Fila del índice](../incidencias/indice.md#pr-01) · [Estado](../STATUS.md#pr-01)

| Material | Procedencia disponible | Alcance probatorio | Vacío |
|---|---|---|---|
| Síntesis de conversaciones de marzo–mayo, julio y noviembre de 2026 | Bitácora de sesiones, entrada «Consolidación de antecedentes y criterio editorial», 2026-12-12; incorporada en el commit `d529d9b` | Fuente interna secundaria que documenta los antecedentes recuperados y resume propuestas | No están las transcripciones, fechas y participantes por intercambio ni enlaces a mensajes originales; los cotejos por periodo se delimitan a continuación |
| Propuestas de marzo–mayo | Antecedentes de diseño | [Cuatro pasajes cotejados](#cotejo-marzo-mayo) | Atribuciones restantes y evaluación independiente pendientes |
| Diseño del 2026-07-12 | Especificación de implementación | [Cotejo de julio](#cotejo-julio) sobre tecnología, roles y referentes del diseño | Los demás detalles y las conversaciones del periodo siguen pendientes |
| Discusiones del 11 y 14 de noviembre | Antecedentes de diseño | [Cotejo por fecha y afirmación](#cotejo-noviembre) | Otras atribuciones y evaluación externa pendientes |
| Replanteamiento del 2026-12-12 | Bitácora de sesiones, misma entrada; documentos vigentes `00-proyecto/antecedentes.md`, `00-proyecto/preguntas-investigacion.md` y `01-protocolo-investigacion/protocolo-investigacion.md` | La bitácora permite reconstruir la corrección de alcance; los documentos del repositorio registran las decisiones metodológicas actuales | Sin transcripción no es posible citar literalmente ni reconstruir todos los intercambios |
| Exploración conceptual de roles | Fuentes SRC-0001 a SRC-0003; metadatos y nivel de lectura en `02-bibliografia/registro-fuentes.md` | Bibliografía primaria localizada; no acredita por sí misma lo dicho en conversaciones | Leídas e incluidas con pasajes en la segunda etapa de PR-02 el 2026-12-13 ([pases](../02-bibliografia/pases-piloto.md)); no sostienen por sí solas conclusiones de síntesis |
| Estándares y sistemas mencionados en etapas tempranas | Lista retrospectiva en esta nota | Evidencia de que fueron registrados como temas a explorar, no de sus contenidos, versiones o pertinencia | Su evaluación documental avanza en PR-10 con fuentes oficiales propias; eso no acredita la atribución histórica de cada mención temprana |

El repositorio conserva una reconstrucción suficiente para delimitar la investigación y evitar tratar diseños preliminares como requisitos. No conserva material primario suficiente para una historia exhaustiva de las conversaciones. Si aparecen exportaciones o documentos originales, PR-01 deberá cotejar fechas, atribuciones, formulaciones y versiones, corregir esta síntesis y añadir referencias verificables. Fuera de los cotejos delimitados de marzo–mayo, julio y noviembre, la reconstrucción de marzo–noviembre conserva su carácter retrospectivo.

<a id="inventario-pendientes"></a>

## Inventario de atribuciones pendientes (2026-12-14)

El cotejo disponible cubre cuatro pasajes de marzo–mayo, la especificación del 12 de julio y dos discusiones de noviembre. Lo que sigue no es una discrepancia localizada entre la síntesis y un original, sino atribuciones que la síntesis registra y ningún original disponible respalda todavía. Se inventarían para que el cierre de PR-01 dependa de una decisión explícita y no del paso del tiempo.

| Atribución registrada | Estado | Original que la resolvería |
|---|---|---|
| Conversación del 15 de abril y decisión de independencia respecto de UBL en esa fecha | Sin corroborar; el cotejo de abril y mayo respalda la simultaneidad, no esa fecha ni esa decisión | Transcripción o exportación de abril |
| Genealogía o equivalencia técnica de Open-edi con ebXML, y fecha de la arquitectura completa | Sin verificar en el pasaje del 12 de marzo | El pasaje original para la atribución; la genealogía misma es investigable con fuentes primarias, sin depender de la transcripción |
| Decisión sobre IAM o Keycloak en la discusión de mayo | Sin determinar; el cotejo solo respalda la recomendación SID/UBL de ese escenario | Transcripción o exportación de mayo |
| Mecanismo concreto de procedencia en el diseño de julio | La procedencia consta como objetivo; las secciones cotejadas no determinan el mecanismo | Secciones restantes de la especificación del 2026-07-12 |
| Cronograma completo de la primera implementación de julio | Pendiente de acreditar; la exclusión de módulos delimita el alcance inicial, no el cronograma | Secciones restantes de la especificación del 2026-07-12 |
| Demás conversaciones del periodo de julio | Pendientes; solo se cotejó la especificación | Exportaciones de julio |
| Roles acreditados y declarados, y demás atribuciones de noviembre fuera del 11 y el 14 | Respaldo retrospectivo; el cotejo se limita a las afirmaciones de esas dos fechas | Transcripciones de noviembre |
| Demás atribuciones de marzo–mayo, incluidos los estándares enumerados y Odoo/ERPNext como referentes considerados | Respaldo retrospectivo; su evaluación técnica corresponde a PR-10 con fuentes propias y no acredita la mención histórica | Transcripciones de marzo–mayo |

### Resolución para consolidación

La salida de consolidación será mixta y no implicará cerrar PR-01 ni afirmar cotejos con originales que no están en el repositorio.

- **Cronología firme.** Sólo se consolidarán los cuatro pasajes de marzo–mayo, la especificación del 12 de julio y las discusiones del 11 y del 14 de noviembre. El alcance y los límites ya están registrados en sus tablas respectivas.
- **Fila 2 — Open-edi.** La atribución histórica de la genealogía o equivalencia con ebXML y la fecha de la arquitectura completa no bloqueará la consolidación. Permanecerá como atribución retrospectiva no acreditada; el contraste técnico podrá resolverse por separado con fuentes primarias.
- **Filas 4 y 5 — procedencia y cronograma de julio.** Las secciones restantes de la especificación del 2026-07-12 no forman parte del material cotejado disponible. Si aparecen en el repositorio o se entregan para cotejo, deberán verificarse antes de alterar la cronología. En caso contrario, la procedencia seguirá registrada como objetivo sin mecanismo acreditado y el cronograma como pendiente.
- **Filas 1, 3, 6, 7 y 8 — resto de atribuciones.** La conversación del 15 de abril, la decisión sobre IAM o Keycloak, las demás conversaciones de julio, los roles acreditados y declarados y las demás atribuciones de marzo–mayo se marcarán como retrospectivas no acreditadas donde se mencionen. No pasarán a la cronología firme ni sostendrán decisiones actuales.

**Inventario conservado.** La tabla anterior se mantiene como anexo de lo no recuperado. No sustituye al cotejo ni se interpreta como evidencia de cada atribución.

**Regla de reapertura.** Si aparece cualquier original —transcripción, exportación o sección adicional de la especificación— se cotejará la fila correspondiente. La discrepancia o corrección que resulte se registrará en este documento y podrá reabrir PR-01 o dar lugar a una incidencia enlazada. El cierre por consolidación no impediría esa revisión.
